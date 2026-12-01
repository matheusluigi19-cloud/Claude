// Ajudante da skill referencias-solara. Só lê o que a página pública já mostra.
// Não clica em seguir, curtir nem comentar, e não chama nenhuma API interna do Instagram.
//
// COMO CARREGAR (o Instagram bloqueia eval nas páginas de Reels, mas aceita script "blob:"):
// 1) Uma vez por pesquisa, guarde o arquivo no navegador: no javascript_tool, rode
//      localStorage.setItem('__solara_js', String.raw`<cole aqui o texto deste arquivo, da linha "window.__solara" até o fim>`)
//    (o arquivo não tem crase nem "${", então cabe inteiro no String.raw).
// 2) Em cada página nova do instagram.com, carregue com:
//      await new Promise(r=>{const s=document.createElement('script');s.src=URL.createObjectURL(new Blob([localStorage.getItem('__solara_js')],{type:'text/javascript'}));s.onload=r;s.onerror=r;document.head.appendChild(s)})
//
// FUNÇÕES (window.__solara):
//   await __solara.perfil()          na grade /<perfil>/reels/: seguidores + views de cada Reels,
//                                    mediana e quanto cada um rende em relação aos seguidores e à mediana
//   await __solara.legenda(id)       legenda, curtidas, comentários, data e dono de um Reels (og:description)
//   __solara.cortes()                na página do Reels: duração, momentos de corte, tamanho de cada tomada
//   await __solara.folha(tempos, colunas, largura)
//                                    desenha uma folha de quadros por cima da página (depois: screenshot).
//                                    Sem tempos: 12 quadros espalhados. Para ler a fonte: folha([t1, t2], 2, 600)
//                                    e use computer zoom na região [0,0,800,600]. Clicar na folha fecha.
//   __solara.audio()                 nome e link do áudio (/reels/audio/<id>/)

window.__solara = {
  esperar(ms) { return new Promise(r => setTimeout(r, ms)); },

  numero(txt) {
    // "1.234" / "1,2 mil" / "12,5 mi" / "1.2M" / "12.3K" -> número
    if (!txt) return null;
    let t = String(txt).trim().toLowerCase().replace(/\s/g, '');
    let mult = 1;
    if (/(mi|m)$/.test(t) && !/mil$/.test(t)) { mult = 1e6; t = t.replace(/(mi|m)$/, ''); }
    else if (/(mil|k)$/.test(t)) { mult = 1e3; t = t.replace(/(mil|k)$/, ''); }
    if (mult > 1) t = t.replace(',', '.');
    else t = t.replace(/[.,]/g, '');
    const n = parseFloat(t);
    return isNaN(n) ? null : Math.round(n * mult);
  },

  async perfil(rolagens = 4) {
    // a grade demora a aparecer: espera até 15 s pelos primeiros Reels antes de rolar
    for (let i = 0; i < 15 && !document.querySelector('a[href*="/reel/"]'); i++) await this.esperar(1000);
    for (let i = 0; i < rolagens; i++) { window.scrollTo(0, document.body.scrollHeight); await this.esperar(1500); }
    const meta = document.querySelector('meta[property="og:description"]')?.content
      || document.querySelector('meta[name="description"]')?.content || '';
    const mSeg = meta.match(/^([\d.,]+\s*(?:mil|mi|K|M)?)\s*(?:seguidores|Followers)/i);
    const seguidores = mSeg ? this.numero(mSeg[1]) : null;
    const vistos = new Set();
    const reels = [...document.querySelectorAll('a[href*="/reel/"]')].map(a => {
      const href = a.getAttribute('href');
      const id = (href.match(/\/reel\/([^/]+)/) || [])[1];
      const linhas = a.innerText.split('\n').map(s => s.trim()).filter(Boolean);
      const views = this.numero(linhas[linhas.length - 1]);
      return { id, views };
    }).filter(r => r.id && !vistos.has(r.id) && vistos.add(r.id));
    const ord = reels.map(r => r.views).filter(v => v != null).sort((a, b) => a - b);
    const mediana = ord.length ? ord[Math.floor(ord.length / 2)] : null;
    reels.forEach(r => {
      r.xSeguidores = seguidores && r.views ? +(r.views / seguidores).toFixed(1) : null;
      r.xMediana = mediana && r.views ? +(r.views / mediana).toFixed(1) : null;
    });
    reels.sort((a, b) => (b.views || 0) - (a.views || 0));
    return { meta: meta.slice(0, 120), seguidores, total: reels.length, mediana, top: reels.slice(0, 6), fundo: reels.slice(-3) };
  },

  async legenda(id) {
    const h = await (await fetch('/reel/' + id + '/')).text();
    const pega = p => { const m = h.match(new RegExp('<meta property="' + p + '" content="([^"]*)"')); return m ? m[1] : null; };
    const limpa = s => s && new DOMParser().parseFromString(s, 'text/html').documentElement.textContent;
    return { descricao: limpa(pega('og:description')), titulo: limpa(pega('og:title')) };
  },

  video() {
    const v = [...document.querySelectorAll('video')].sort((a, b) => b.clientHeight - a.clientHeight)[0];
    if (!v) throw new Error('Nenhum vídeo na página. Abra a página do Reels (/reel/<id>/) e espere carregar.');
    v.pause(); v.muted = true; return v;
  },

  seek(v, t) {
    return new Promise(r => {
      const f = () => { v.removeEventListener('seeked', f); r(); };
      v.addEventListener('seeked', f);
      v.currentTime = Math.max(0, Math.min(t, v.duration - 0.05));
    });
  },

  async cortes(passo) {
    // passo padrão: 0,1 s até 20 s de vídeo; 0,2 s até 60 s; 0,5 s acima disso.
    // Leva uns 0,25 s por quadro: vídeo de 20 s ~ 50 s. Rode SEM await (ver SKILL.md) para não estourar o limite de 45 s.
    // Compara quadros pequenos (36x64) a cada 0,1 s. Corte = salto de imagem bem maior que o
    // movimento normal ao redor. Mudanças que duram vários quadros seguidos são fusão ou câmera mexendo.
    const v = this.video();
    if (!passo) passo = v.duration > 60 ? 0.5 : v.duration > 20 ? 0.2 : 0.1;
    const c = document.createElement('canvas'); c.width = 36; c.height = 64;
    const x = c.getContext('2d', { willReadFrequently: true });
    let prev = null; const difs = [];
    for (let t = 0; t < v.duration; t += passo) {
      await this.seek(v, t); x.drawImage(v, 0, 0, 36, 64);
      const d = x.getImageData(0, 0, 36, 64).data;
      if (prev) {
        let s = 0; for (let i = 0; i < d.length; i += 4) s += Math.abs(d[i] - prev[i]) + Math.abs(d[i + 1] - prev[i + 1]) + Math.abs(d[i + 2] - prev[i + 2]);
        difs.push([+t.toFixed(2), s / (36 * 64 * 3)]);
      }
      prev = d;
    }
    const cortes = [];
    difs.forEach(([t, s], i) => {
      const viz = difs.slice(Math.max(0, i - 6), i).concat(difs.slice(i + 1, i + 7)).map(d => d[1]).sort((a, b) => a - b);
      const base = viz.length ? viz[Math.floor(viz.length / 2)] : 0;
      if (s >= 20 && s >= base * 3 && (!cortes.length || t - cortes[cortes.length - 1] > Math.max(0.3, passo * 2))) cortes.push(t);
    });
    const dur = v.duration;
    const tomadas = [0, ...cortes, dur].map((t, i, a) => i ? +(t - a[i - 1]).toFixed(1) : null).filter(x => x != null);
    return { duracao: +dur.toFixed(1), resolucao: v.videoWidth + 'x' + v.videoHeight, nCortes: cortes.length, cortes, tomadas, cortesPorSegundo: +(cortes.length / dur).toFixed(2) };
  },

  async folha(tempos, colunas = 6, larg = 200) {
    const v = this.video();
    if (!tempos) { const n = 12; tempos = [...Array(n)].map((_, i) => +(0.1 + i * (v.duration - 0.3) / (n - 1)).toFixed(1)); }
    const alt = Math.round(larg * v.videoHeight / v.videoWidth);
    const linhas = Math.ceil(tempos.length / colunas);
    const c = document.createElement('canvas'); c.width = colunas * larg; c.height = linhas * (alt + 18);
    const x = c.getContext('2d'); x.fillStyle = '#111'; x.fillRect(0, 0, c.width, c.height);
    for (let i = 0; i < tempos.length; i++) {
      await this.seek(v, tempos[i]);
      const cx = (i % colunas) * larg, cy = Math.floor(i / colunas) * (alt + 18);
      x.drawImage(v, cx, cy + 18, larg, alt);
      x.fillStyle = '#fff'; x.font = '12px sans-serif'; x.fillText(tempos[i].toFixed(1) + 's', cx + 4, cy + 13);
    }
    document.getElementById('__folha')?.remove();
    const d = document.createElement('div'); d.id = '__folha';
    d.style.cssText = 'position:fixed;inset:0;z-index:999999;background:#111;display:flex;align-items:flex-start;justify-content:center;overflow:auto';
    c.style.cssText = 'max-width:100vw;max-height:100vh;object-fit:contain';
    d.appendChild(c); document.body.appendChild(d); d.onclick = () => d.remove();
    return { tempos, largura: c.width, altura: c.height };
  },

  audio() {
    return [...document.querySelectorAll('a[href*="/audio/"], a[href*="/reels/audio/"]')].map(a => ({ nome: a.innerText.trim(), link: a.getAttribute('href') }));
  }
};
'ajudante pronto: __solara.perfil(), .legenda(id), .cortes(), .folha(), .audio()';
