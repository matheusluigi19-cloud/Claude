// Ajudante da skill referencias-solara (Instagram, TikTok e YouTube). Só lê o que a página pública já mostra.
// Não clica em seguir, curtir, comentar nem se inscrever, e não chama nenhuma API interna.
//
// COMO CARREGAR (o localStorage é separado por site: faça o passo 1 uma vez em cada site):
// 1) Guarde o arquivo no navegador: no javascript_tool, rode
//      localStorage.setItem('__solara_js', String.raw`<cole aqui o texto deste arquivo, da linha "window.__solara" até o fim>`)
//    (o arquivo não tem crase nem "${", então cabe inteiro no String.raw; os comentários podem ficar de fora).
// 2) Em cada página nova, carregue:
//    - TikTok e YouTube:  eval(localStorage.getItem('__solara_js'))
//    - Instagram (bloqueia eval nas páginas de Reels, mas aceita script "blob:"):
//      await new Promise(r=>{const s=document.createElement('script');s.src=URL.createObjectURL(new Blob([localStorage.getItem('__solara_js')],{type:'text/javascript'}));s.onload=r;s.onerror=r;document.head.appendChild(s)})
//
// FUNÇÕES (window.__solara):
//   Instagram
//   await __solara.perfil()          na grade /<perfil>/reels/: seguidores + views de cada Reels,
//                                    mediana e quanto cada um rende em relação aos seguidores e à mediana
//   await __solara.legenda(id)       legenda, curtidas, comentários, data e dono de um Reels (og:description)
//   __solara.audio()                 nome e link do áudio (/reels/audio/<id>/)
//   TikTok (em qualquer página do tiktok.com)
//   __solara.linksTiktok()           na página /discover/<tema> (role antes): links dos vídeos
//   await __solara.tiktok(link)      views, curtidas, seguidores, × seguidores, duração, data, texto, áudio
//   __solara.tiktokLista(links)      o mesmo para uma lista; rode SEM await e leia window.__lista
//   YouTube (em qualquer página do youtube.com)
//   await __solara.youtubeBusca([termos])  ids de Shorts da busca com filtro "Shorts"
//   await __solara.youtube(id)       views, curtidas (% por view), inscritos, × inscritos, duração, data, título, canal
//   __solara.youtubeLista(ids)       o mesmo para uma lista; rode SEM await e leia window.__lista
//   await __solara.youtubeCanal('/@canal')  mediana de views dos Shorts recentes do canal
//   Nas três, na página do vídeo
//   __solara.cortes()                duração, momentos de corte, tamanho de cada tomada (rode SEM await)
//   await __solara.folha(tempos, colunas, largura)
//                                    desenha uma folha de quadros por cima da página (depois: screenshot).
//                                    Sem tempos: 12 quadros espalhados. Para ler a fonte: folha([t1, t2], 2, 400)
//                                    e use computer zoom na região do texto. Clicar na folha fecha.

window.__solara = {
  esperar(ms) { return new Promise(r => setTimeout(r, ms)); },

  numero(txt) {
    // "1.234" / "1,2 mil" / "12,5 mi" / "6,36 milhões de inscritos" / "1.2M" / "12.3K views" -> número
    // (pega o primeiro número do texto e a unidade logo depois; o resto da frase é ignorado)
    if (txt == null) return null;
    const m = String(txt).toLowerCase().replace(/ /g, ' ').match(/(\d[\d.,]*)\s*(milh[õo]es|milh[ãa]o|mil|mi|bi|k|m)?(?![a-z])/);
    if (!m) return null;
    const u = m[2] || '';
    const mult = /^(milh|mi$|m$)/.test(u) ? 1e6 : /^(mil|k)$/.test(u) ? 1e3 : u === 'bi' ? 1e9 : 1;
    const t = mult > 1 ? m[1].replace(',', '.') : m[1].replace(/[.,]/g, '');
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

  async tiktok(href) {
    // TikTok: na página pública do vídeo (/@perfil/video/<n>) vêm views, curtidas, seguidores do perfil, duração e áudio.
    const h = await (await fetch(href)).text();
    const m = h.match(/<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>([\s\S]*?)<\/script>/);
    if (!m) return { href, erro: 'página sem dados (bloqueio ou login): abra o vídeo no navegador e leia na tela' };
    const vd = JSON.parse(m[1]).__DEFAULT_SCOPE__['webapp.video-detail'];
    const it = vd && vd.itemInfo && vd.itemInfo.itemStruct;
    if (!it) return { href, erro: 'vídeo removido ou privado' };
    const seg = it.authorStats && it.authorStats.followerCount, v = +it.stats.playCount;
    return { href, autor: it.author.uniqueId, views: v, curtidas: +it.stats.diggCount,
      curtidasPct: v ? +(100 * it.stats.diggCount / v).toFixed(1) : null, seguidores: seg,
      xSeguidores: seg ? +(v / seg).toFixed(1) : null, duracao: it.video.duration,
      data: new Date(it.createTime * 1000).toISOString().slice(0, 10), texto: (it.desc || '').slice(0, 120),
      audio: it.music && (it.music.title + ' / ' + it.music.authorName),
      // link de produto da loja do TikTok (âncora tipo 35) = vídeo de afiliado ou "achadinho": descartar
      linkDeProduto: (it.anchors || []).some(a => a.type === 35), anuncio: !!it.isAd,
      bio: (it.author.signature || '').slice(0, 100) };
  },

  async tiktokLista(hrefs, pausa = 300) {
    // mede uma lista de vídeos do TikTok (links juntados de /discover/<tema>). Rode SEM await e leia window.__lista depois.
    window.__lista = []; window.__listaPronta = false;
    for (const h of hrefs) { try { window.__lista.push(await this.tiktok(h)); } catch (e) { window.__lista.push({ href: h, erro: String(e).slice(0, 60) }); } await this.esperar(pausa); }
    window.__listaPronta = true; return window.__lista;
  },

  async youtube(id) {
    // YouTube: a página pública /watch?v=<id> traz views, duração, canal, data e inscritos.
    const h = await (await fetch('/watch?v=' + id)).text();
    const pr = h.match(/ytInitialPlayerResponse\s*=\s*(\{.+?\});(?:var|<\/script)/s);
    const vd = pr ? JSON.parse(pr[1]).videoDetails : null;
    if (!vd) return { id, erro: 'página sem dados: abra o Short no navegador e leia na tela' };
    const ins = (h.match(/"subscriberCountText":\{"accessibility":\{"accessibilityData":\{"label":"([^"]+)"/) || h.match(/"subscriberCountText":\{"simpleText":"([^"]+)"/) || [])[1];
    const nIns = ins ? this.numero(ins) : null;
    const v = +vd.viewCount;
    // menos de 1% de curtidas por view = provável anúncio pago (o YouTube conta a view do anúncio)
    const curt = +((h.match(/"likeCount":"(\d+)"/) || [])[1] || 0) || null;
    return { id, link: 'https://www.youtube.com/shorts/' + id, canal: vd.author,
      perfil: (h.match(/"canonicalBaseUrl":"(\/@[^"]+)"/) || [])[1], views: v, curtidas: curt,
      curtidasPct: curt && v ? +(100 * curt / v).toFixed(1) : null, inscritos: nIns,
      xInscritos: nIns ? +(v / nIns).toFixed(1) : null, duracao: +vd.lengthSeconds,
      data: (h.match(/"publishDate":"([^"]+)"/) || [])[1], titulo: vd.title.slice(0, 120) };
  },

  async youtubeCanal(perfil) {
    // mediana de views dos Shorts mais recentes do canal (/@canal/shorts, uns 48): para ver se o viral é fora da curva
    const h = await (await fetch(perfil + '/shorts')).text();
    const ns = (h.match(/"secondaryText":\{"content":"([^"]+)"/g) || []).map(x => this.numero(x.match(/"content":"([^"]+)"/)[1])).filter(n => n != null).sort((a, b) => a - b);
    return { perfil, n: ns.length, mediana: ns.length ? ns[Math.floor(ns.length / 2)] : null, maiores: ns.slice(-3) };
  },

  async youtubeLista(ids, pausa = 200) {
    // mede uma lista de Shorts. Rode SEM await e leia window.__lista depois.
    window.__lista = []; window.__listaPronta = false;
    for (const id of ids) { try { window.__lista.push(await this.youtube(id)); } catch (e) { window.__lista.push({ id, erro: String(e).slice(0, 60) }); } await this.esperar(pausa); }
    window.__listaPronta = true; return window.__lista;
  },

  async youtubeBusca(termos) {
    // ids de Shorts das buscas públicas do YouTube (filtro "Shorts"), uma por termo
    const ids = new Set();
    for (const q of termos) {
      const h = await (await fetch('/results?search_query=' + encodeURIComponent(q) + '&sp=EgIYAQ%253D%253D')).text();
      (h.match(/"\/shorts\/([\w-]{11})"/g) || []).forEach(x => ids.add(x.slice(9, 20)));
    }
    return [...ids];
  },

  linksTiktok() {
    // na página /discover/<tema> do TikTok (role antes): links dos vídeos que aparecem
    return [...new Set([...document.querySelectorAll('a[href*="/video/"]')].map(a => a.getAttribute('href').replace(/^https:\/\/www\.tiktok\.com/, '').split('?')[0]))];
  },

  video() {
    // o vídeo mais visível na tela (TikTok e YouTube deixam o próximo vídeo já carregado embaixo)
    const vis = el => { const r = el.getBoundingClientRect(); return Math.max(0, Math.min(r.bottom, innerHeight) - Math.max(r.top, 0)) * Math.max(0, Math.min(r.right, innerWidth) - Math.max(r.left, 0)); };
    const v = [...document.querySelectorAll('video')].filter(el => el.duration).sort((a, b) => vis(b) - vis(a))[0];
    if (!v) throw new Error('Nenhum vídeo na página. Abra a página do vídeo (Reels, TikTok ou Short) e espere carregar.');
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
'ajudante pronto: Instagram perfil() legenda() audio(); TikTok linksTiktok() tiktok() tiktokLista(); YouTube youtubeBusca() youtube() youtubeLista() youtubeCanal(); todos cortes() folha()';
