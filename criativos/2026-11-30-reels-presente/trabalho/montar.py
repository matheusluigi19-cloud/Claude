"""Monta o index.html do Reels "Recado de Natal" (refação v3, estilo 6.2: rabisco à mão em azul do mar).
Rodar da raiz do vault:  python criativos/2026-11-30-reels-presente/trabalho/montar.py
A base (assets/fotos/base.mp4) sai de trabalho/base.json com ferramentas/reels/montar-base.py.
Base: 0 a 4,83 s ecobag, a mão pega a alça (lenta); fusão de 4,43 a 4,83 s; a peça sai do saquinho até 7,83 s.
O espaço livre na parede vai de 262 px até ~515 px (onde começam as alças da ecobag): por isso a lista
troca um item por vez no mesmo lugar, cada um riscado à mão antes de sair.
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "ferramentas" / "reels"))
import desenhos as d  # noqa: E402

DUR = 7.83
CORTE2 = 4.43
AZUL = "#2F5D74"


def riscado(texto, ident, extra=""):
    """Item da lista com um risco à mão por cima (o risco se ajusta à largura da palavra)."""
    risco = (f'<svg class="risco" viewBox="0 0 100 20" preserveAspectRatio="none">'
             f'<path d="M0 15 L18 12 L36 13.5 L54 10 L72 9.5 L100 5" stroke="{AZUL}" stroke-width="8" fill="none" '
             f'stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke"/></svg>')
    return f'<div id="{ident}" class="f-mao item"><span class="palavra">{texto}{risco}</span>{extra}</div>'


emoji_suor = '<img class="emo" src="assets/emoji/grinning-face-with-sweat_1f605.png" alt="">'

html = f"""<!doctype html>
<!-- Reels "Recado de Natal", refação v3 (2026-11-30). Estilo 6.2 do cardápio (rabisco à mão em azul do mar).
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
  .e6-2 .titulo {{ font-size:78px; line-height:.98; }}
  .e6-2 .item {{ font-size:90px; }}
  .e6-2 .palavra {{ position:relative; display:inline-block; }}
  .e6-2 .risco {{ position:absolute; left:-5%; width:110%; top:44%; height:22px; overflow:visible; }}
  .e6-2 .emo {{ width:76px; height:76px; vertical-align:-8px; margin-left:14px; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">

  <video id="base" class="clip" src="assets/fotos/base.mp4" data-start="0" data-duration="{DUR}" data-track-index="0"
         muted playsinline style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover"></video>

  <!-- CENA 1 (0 a 4,4 s): o recado e a lista do que ela não quer, um item por vez, riscado -->
  <div id="c1" class="camada e6-2 clip" data-start="0" data-duration="{CORTE2}" data-track-index="1">
    <div id="t1" class="f-mao titulo" style="top:262px">recado para quem vai<br>me dar presente de natal:</div>
    <div style="position:absolute;left:0;right:0;top:424px">
      {riscado("meia", "i1")}
      {riscado("kit de sabonete", "i2")}
      {riscado("panetone, de novo", "i3", emoji_suor)}
    </div>
  </div>

  <!-- CENA 2 (4,4 a 7,8 s): este ano, só aceito madame solara, no meu tamanho -->
  <div id="c2" class="camada e6-2 clip" data-start="{CORTE2}" data-duration="{DUR - CORTE2:.1f}" data-track-index="2">
    <div id="a1" class="f-mao" style="top:268px;font-size:86px">este ano, só aceito</div>
    <div id="a2" class="f-mao" style="top:370px;font-size:122px">madame solara</div>
    {d.rabisco_circulo(540, 436, 480, 66, AZUL, ident="a2-c")}
    {d.brilhos([(70, 330, 28), (1010, 372, 22), (1000, 318, 13)], AZUL, ident="a2-b")}
    <div id="a3" class="f-mao" style="top:300px;font-size:88px">no meu tamanho,<br>por favor.</div>
  </div>
</div>

<script>
  const tl = gsap.timeline({{ paused: true }});
  const entra = {{ y: 20, opacity: 0, duration: .55, ease: "power3.out" }};
  const risca = {{ clipPath: "inset(0 100% 0 0)", duration: .45, ease: "power2.inOut" }};
  const sai = {{ opacity: 0, y: -14, duration: .3, ease: "power2.in" }};
  // cena 1: o recado já está na tela no primeiro meio segundo
  tl.from("#t1", {{ ...entra, duration: .5 }}, 0)
    .from("#i1", entra, .55).from("#i1 .risco", risca, 1.15).to("#i1", sai, 1.75)
    .from("#i2", entra, 1.95).from("#i2 .risco", risca, 2.65).to("#i2", sai, 3.2)
    .from("#i3", entra, 3.3).from("#i3 .risco", risca, 3.9);
  // cena 2: a frase, o nome circulado à mão com brilhos, e o pedido final
  tl.from("#a1", entra, {CORTE2})
    .from("#a2", entra, {CORTE2 + .45})
    .fromTo("#a2-c .traco", {{ strokeDashoffset: 1 }}, {{ strokeDashoffset: 0, duration: .7, ease: "power2.inOut" }}, {CORTE2 + .9})
    .from("#a2-b .brilho", {{ scale: 0, opacity: 0, transformOrigin: "50% 50%", duration: .4, stagger: .1, ease: "back.out(2)" }}, {CORTE2 + 1.5})
    .to(["#a1", "#a2", "#a2-c", "#a2-b"], sai, {CORTE2 + 2.1})
    .from("#a3", entra, {CORTE2 + 2.3});
  window.__timelines["main"] = tl;
  tl.seek(0);
</script>
</body>
</html>
"""
saida = Path(__file__).resolve().parent / "reels" / "index.html"
saida.write_text(html, encoding="utf-8")
print("ok", saida)
