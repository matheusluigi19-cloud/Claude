"""Monta o index.html do Reels "Você pediu uma peça... Sim, madame." (refação v3, estilo 7.4: frase em arco para cima).
Roteiro mantido da v2 (aprovado por ela): "você pediu uma peça." / "chegou:" com a lista que cresce /
"tudo isso por uma peça só?" / "sim, madame." / fecho (o fecho entra depois da aprovação das primeiras cenas).
Rodar da raiz do vault:  python criativos/2026-11-30-reels-como-chega/trabalho/montar.py
A base (assets/fotos/base.mp4) sai de trabalho/base.json com ferramentas/reels/montar-base.py.
Base: 0 a 2,9 s ecobag; fusão 2,5 a 2,9 s; saquinho e zíper até 6,3 s; fusão 5,9 a 6,3 s; a peça sai (um pouco lenta) até 10,63 s.
A parede livre vai de 262 px até ~555 px (onde começam as alças da ecobag).
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "ferramentas" / "reels"))
import desenhos as d  # noqa: E402

DUR = 10.63


def curva(linhas, ident, tam=None):
    s = d.frase_curva(linhas, escura=True, ident=ident)
    if tam:
        s = s.replace('class="g-curva"', f'class="g-curva" style="font-size:{tam}px"')
    return s


# Cena 1: "você pediu / uma peça."
c1 = curva([("você pediu", d.arco(540, 402, 600, 62)), ("uma peça.", d.arco(540, 512, 560, 58))], "f1")
# Cena 2: "chegou:" e a lista que cresce, um item por linha, cada um no seu arco
c2a = curva([("chegou:", d.arco(540, 330, 300, 20))], "f2a", 66)
itens = [("uma ecobag,", "i1", 402, 380, 24, 68), ("saquinho com zíper,", "i2", 474, 620, 26, 68),
         ("e a sua peça.", "i3", 548, 500, 26, 76)]
c2b = "".join(curva([(t, d.arco(540, y, w, h))], i, tam) for t, i, y, w, h, tam in itens)
# Cena 3: "tudo isso / por uma peça só?" e depois "sim, madame."
c3a = curva([("tudo isso", d.arco(540, 402, 520, 58)), ("por uma peça só?", d.arco(540, 512, 760, 58))], "f3a", 96)
c3b = curva([("sim, madame.", d.arco(540, 470, 820, 64))], "f3b", 128)

html = f"""<!doctype html>
<!-- Reels "Você pediu uma peça... Sim, madame.", refação v3 (2026-11-30). Estilo 7.4 do cardápio (frase em arco para cima).
     Gerado por trabalho/montar.py: edite lá, não aqui. Regras: ferramentas/reels/estilos.md. -->
<html lang="pt-BR" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
<link rel="stylesheet" href="assets/estilos.css" />
<style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  html, body {{ width:1080px; height:1920px; overflow:hidden; background:#FCFDF5; }}
  #root {{ position:relative; width:100%; height:100%; }}
  .camada {{ position:absolute; inset:0; }}
  /* letra mais cheia: ela achou a fonte da v2 fina e engessada */
  .e7 .g-curva {{ font-weight:600; font-feature-settings:"ccmp" 0; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">

  <video id="base" class="clip" src="assets/fotos/base.mp4" data-start="0" data-duration="{DUR}" data-track-index="0"
         muted playsinline style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover"></video>

  <!-- CENA 1 (0 a 2,75 s): você pediu uma peça. -->
  <div id="c1" class="camada e7 clip" data-start="0" data-duration="2.75" data-track-index="1">
    {c1}
    {d.adesivo("concha", 96, 268, 82, -12, "c1-e1")}
    {d.adesivo("hibisco", 900, 300, 88, 10, "c1-e2")}
  </div>

  <!-- CENA 2 (2,6 a 7,75 s): chegou: uma ecobag, saquinho com zíper, e a sua peça. -->
  <div id="c2" class="camada e7 clip" data-start="2.6" data-duration="5.15" data-track-index="2">
    {c2a}
    {c2b}
    {d.adesivo("onda", 236, 262, 70, -8, "c2-e1")}
    {d.adesivo("brilho", 900, 470, 66, 12, "c2-e2")}
  </div>

  <!-- CENA 3 (7,6 a 10,63 s): tudo isso por uma peça só? sim, madame. -->
  <div id="c3" class="camada e7 clip" data-start="7.6" data-duration="{DUR - 7.6:.2f}" data-track-index="3">
    {c3a}
    {c3b}
    {d.adesivo("coracao_branco", 930, 300, 70, 14, "c3-e")}
  </div>
</div>

<script>
  const tl = gsap.timeline({{ paused: true }});
  const entra = {{ y: 26, opacity: 0, duration: .7, ease: "power3.out" }};
  const pulo = {{ scale: .6, opacity: 0, duration: .5, ease: "back.out(2)" }};
  const sai = {{ opacity: 0, duration: .3, ease: "power2.in" }};
  // cena 1: a frase já está na tela no primeiro meio segundo; sai junto com a fusão para o saquinho
  tl.from("#f1", {{ ...entra, duration: .6 }}, 0)
    .from("#c1-e1", pulo, .5)
    .from("#c1-e2", pulo, .8)
    .to("#c1 > *", sai, 2.45);
  // cena 2: a lista cresce no ritmo do vídeo
  tl.from("#f2a", entra, 2.75)
    .from("#i1", entra, 2.95)
    .from("#c2-e1", pulo, 3.3)
    .from("#i2", entra, 4.4)
    .from("#i3", entra, 6.3)
    .from("#c2-e2", pulo, 6.7)
    .to("#c2 > *", sai, 7.45);
  // cena 3: a pergunta e a resposta
  tl.from("#f3a", entra, 7.75)
    .to("#f3a", sai, 9.1)
    .from("#f3b", {{ ...entra, y: 34 }}, 9.3)
    .from("#c3-e", pulo, 9.7);
  window.__timelines["main"] = tl;
  tl.seek(0);
</script>
</body>
</html>
"""
saida = Path(__file__).resolve().parent / "reels" / "index.html"
saida.write_text(html, encoding="utf-8")
print("ok", saida)
