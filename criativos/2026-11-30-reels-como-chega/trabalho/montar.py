"""Monta o index.html do Reels "Como chega pra você" (refação v3, estilo 7.4: frase em arco para cima).
Rodar da raiz do vault:  python criativos/2026-11-30-reels-como-chega/trabalho/montar.py
A base (assets/fotos/base.mp4) sai de trabalho/base.json com ferramentas/reels/montar-base.py.
Cortes da base: 0 a 2,9 s (ecobag), 2,9 a 6,7 s (saquinho), 6,7 a 10,0 s (a peça sai).
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "ferramentas" / "reels"))
import desenhos as d  # noqa: E402

DUR = 10.0


def curva(linhas, ident, tam=None):
    s = d.frase_curva(linhas, escura=True, ident=ident)
    if tam:
        s = s.replace('class="g-curva"', f'class="g-curva" style="font-size:{tam}px"')
    return s


# Cena 1: "você pediu / uma peça." em arco, letra cacau na parede clara
c1 = curva([("você pediu", d.arco(540, 402, 600, 62)), ("uma peça.", d.arco(540, 512, 560, 58))], "f1")
# Cena 2: "chegou:" fica; o item de baixo troca conforme aparece no vídeo
c2a = curva([("chegou:", d.arco(540, 384, 400, 48))], "f2a", 100)
itens = [("uma ecobag,", "i1", 560, 54, 96), ("um saquinho com zíper,", "i2", 880, 64, 88), ("e a sua peça.", "i3", 580, 54, 96)]
c2b = "".join(curva([(t, d.arco(540, 500, w, h))], i, tam) for t, i, w, h, tam in itens)

html = f"""<!doctype html>
<!-- Reels "Como chega pra você", refação v3 (2026-11-30). Estilo 7.4 do cardápio (frase em arco para cima).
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
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">

  <video id="base" class="clip" src="assets/fotos/base.mp4" data-start="0" data-duration="{DUR}" data-track-index="0"
         muted playsinline style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover"></video>

  <!-- CENA 1 (0 a 2,9 s): você pediu uma peça. -->
  <div id="c1" class="camada e7 clip" data-start="0" data-duration="2.9" data-track-index="1">
    {c1}
    {d.adesivo("concha", 96, 268, 82, -12, "c1-e1")}
    {d.adesivo("hibisco", 900, 300, 88, 10, "c1-e2")}
  </div>

  <!-- CENA 2 (2,9 a 10 s): chegou: uma ecobag, um saquinho com zíper, e a sua peça. -->
  <div id="c2" class="camada e7 clip" data-start="2.9" data-duration="{DUR - 2.9:.1f}" data-track-index="2">
    {c2a}
    {c2b}
    {d.adesivo("onda", 214, 286, 74, -8, "c2-e1")}
    {d.adesivo("brilho", 806, 276, 66, 12, "c2-e2")}
    {d.adesivo("coracao_branco", 930, 470, 62, 14, "c2-e3")}
  </div>
</div>

<script>
  const tl = gsap.timeline({{ paused: true }});
  const entra = {{ y: 26, opacity: 0, duration: .7, ease: "power3.out" }};
  const pulo = {{ scale: .6, opacity: 0, duration: .5, ease: "back.out(2)" }};
  // cena 1: a frase já está na tela no primeiro meio segundo
  tl.from("#f1", {{ ...entra, duration: .6 }}, 0)
    .from("#c1-e1", pulo, .5)
    .from("#c1-e2", pulo, .8);
  // cena 2: "chegou:" e o primeiro item; depois cada item troca quando aparece no vídeo
  tl.from("#f2a", entra, 2.9)
    .from("#i1", entra, 3.1)
    .from("#c2-e1", pulo, 3.4)
    .from("#c2-e2", pulo, 3.7)
    .to("#i1", {{ opacity: 0, y: -16, duration: .35, ease: "power2.in" }}, 4.75)
    .from("#i2", entra, 5.0)
    .to("#i2", {{ opacity: 0, y: -16, duration: .35, ease: "power2.in" }}, 8.0)
    .from("#i3", entra, 8.25)
    .from("#c2-e3", pulo, 8.6);
  window.__timelines["main"] = tl;
  tl.seek(0);
</script>
</body>
</html>
"""
saida = Path(__file__).resolve().parent / "reels" / "index.html"
saida.write_text(html, encoding="utf-8")
print("ok", saida)
