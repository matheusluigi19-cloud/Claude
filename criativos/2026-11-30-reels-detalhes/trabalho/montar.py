"""Monta o index.html do Reels "Regras da madame" (refação v3, estilo 8.3: serifa pequena em cima, palavra grande à mão).
Rodar da raiz do vault:  python criativos/2026-11-30-reels-detalhes/trabalho/montar.py
A base (assets/fotos/base.mp4, em câmera lenta) sai de trabalho/base.json com ferramentas/reels/montar-base.py.
Cortes da base: 0 a 3,4 s (a mão abre a ecobag), 3,4 a 5,83 s (zíper do saquinho), 5,83 a 9,67 s (a peça sai, amarrações).
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "ferramentas" / "reels"))
import desenhos as d  # noqa: E402

DUR = 9.67
CORTE2 = 5.83

html = f"""<!doctype html>
<!-- Reels "Regras da madame", refação v3 (2026-11-30). Estilo 8.3 do cardápio (serifa pequena + palavra grande à mão).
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
  .e8-3 .h-serif {{ font-size:72px; }}
  .e8-3 .h-mao {{ display:inline-block; padding:0 14px; font-size:132px; line-height:.95; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">

  <video id="base" class="clip" src="assets/fotos/base.mp4" data-start="0" data-duration="{DUR}" data-track-index="0"
         muted playsinline style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover"></video>

  <!-- REGRA 1 (0 a 5,83 s): abrir devagar -->
  <div id="r1" class="camada e8-3 clip" data-start="0" data-duration="{CORTE2}" data-track-index="1">
    <div class="h-bloco" style="top:262px">
      <span class="h-serif">regra da madame nº 1: abrir</span>
      <span class="h-mao">devagar</span>
    </div>
    {d.adesivo("concha", 832, 392, 84, 12, "r1-e")}
  </div>

  <!-- REGRA 2 (5,83 a 9,67 s): reparar em cada laço -->
  <div id="r2" class="camada e8-3 clip" data-start="{CORTE2}" data-duration="{DUR - CORTE2:.2f}" data-track-index="2">
    <div class="h-bloco" style="top:262px">
      <span class="h-serif">nº 2: reparar em cada</span>
      <span class="h-mao">laço</span>
    </div>
    {d.adesivo("laco", 716, 380, 90, -10, "r2-e")}
  </div>
</div>

<script>
  const tl = gsap.timeline({{ paused: true }});
  const serif = {{ y: 22, opacity: 0, duration: .6, ease: "power3.out" }};
  const escreve = {{ clipPath: "inset(0 100% 0 0)", duration: .9, ease: "power2.out" }};
  const pulo = {{ scale: .6, opacity: 0, duration: .5, ease: "back.out(2)" }};
  tl.from("#r1 .h-serif", serif, .05)
    .from("#r1 .h-mao", {{ ...escreve, duration: 1.1 }}, .35)
    .from("#r1-e", pulo, 1.5);
  tl.from("#r2 .h-serif", serif, {CORTE2 + .05})
    .from("#r2 .h-mao", escreve, {CORTE2 + .35})
    .from("#r2-e", pulo, {CORTE2 + 1.2});
  window.__timelines["main"] = tl;
  tl.seek(0);
</script>
</body>
</html>
"""
saida = Path(__file__).resolve().parent / "reels" / "index.html"
saida.write_text(html, encoding="utf-8")
print("ok", saida)
