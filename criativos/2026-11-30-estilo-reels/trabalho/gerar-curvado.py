"""Gera reels/index.html com as demonstrações do estilo 7.1 com a frase curvada (e o 2.2 em minúsculo).

Pedido da Stephanie (2026-11-30), depois de escolher no PDF: "Agora o estilo 7.1 faça algumas
demonstrações dele curvado, como já te mostrei antes" (prints em referencias-stephanie/ref-1 e ref-2).

Linha do tempo: 1 s por quadro, mesma estrutura do cardápio (P páginas -> 4P+1 quadros).
  0..20   cenas (7 páginas x 3 cenas)
  21      capa
  22..28  páginas (7.4 ... 7.9 e 2.2 em minúsculo)
Uso (de dentro de trabalho/):  python gerar-curvado.py
Depois, de dentro de trabalho/reels/:
  npx --yes hyperframes@0.10.2 snapshot --no-end --at 0.5,1.5,...,28.5 -o ../../_previa/curvado-quadros
e então:  python montar-pdf.py ../_previa/curvado-quadros ../_previa/estilo-7-curvado.pdf
"""
import importlib.util
from pathlib import Path

AQUI = Path(__file__).parent


def _carrega(nome, arq):
    spec = importlib.util.spec_from_file_location(nome, AQUI / arq)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


cp = _carrega("cardapio", "gerar-cardapio.py")
m = cp.m
adesivo, tela = m.adesivo, m.tela

_n = [0]


def frase_curva(linhas, escura=False):
    """linhas: lista de (texto, d do caminho). A frase corre em cima do caminho, centralizada."""
    defs, textos = "", ""
    for texto, d in linhas:
        _n[0] += 1
        pid = f"cv{_n[0]}"
        defs += f'<path id="{pid}" d="{d}" fill="none"/>'
        textos += (f'<text class="g-curva"><textPath href="#{pid}" startOffset="50%" text-anchor="middle">'
                   f'{texto}</textPath></text>')
    cls = "g-svg escura" if escura else "g-svg"
    return (f'<svg class="{cls}" viewBox="0 0 1080 1920" width="1080" height="1920">'
            f'<defs>{defs}</defs>{textos}</svg>')


# caminhos (cx = centro, y = linha de base, w = largura, h = quanto curva)
def arco(cx, y, w, h):          # h > 0: arco para cima; h < 0: arco para baixo
    return f"M{cx - w / 2:.0f} {y} Q{cx} {y - 2 * h} {cx + w / 2:.0f} {y}"


def reta(cx, y, w):
    return f"M{cx - w / 2:.0f} {y} L{cx + w / 2:.0f} {y}"


def onda(cx, y, w, h):
    x0, x1 = cx - w / 2, cx + w / 2
    return f"M{x0:.0f} {y} C{x0 + w / 3:.0f} {y - 2 * h} {x0 + 2 * w / 3:.0f} {y + 2 * h} {x1:.0f} {y}"


def subindo(cx, y, w, h):      # sobe da esquerda para a direita, com barriga
    x0, x1 = cx - w / 2, cx + w / 2
    return f"M{x0:.0f} {y + h} Q{cx - w / 8:.0f} {y + h * 0.9} {x1:.0f} {y - h}"


L1A, L1B, L2A, L2B, L3 = "você pediu", "uma peça.", "tudo isso por", "uma peça só?", "sim, madame."


def cenas(c1, c2, c3, ad1, ad2, ad3):
    return [("cena1", frase_curva(c1, escura=True) + ad1),
            ("cena4", frase_curva(c2) + ad2),
            ("cena3", frase_curva(c3) + ad3)]


# 7.4 arco para cima
V4 = cenas(
    [(L1A, arco(540, 420, 760, 58)), (L1B, arco(540, 536, 700, 58))],
    [(L2A, arco(540, 1110, 860, 58)), (L2B, arco(540, 1226, 820, 58))],
    [(L3, arco(540, 1420, 860, 60))],
    adesivo("hibisco", 120, 300, 88, -12) + adesivo("laco", 850, 470, 80, 10) + adesivo("onda", 200, 560, 62, -6),
    adesivo("concha", 120, 1000, 84, -10) + adesivo("brilho", 880, 975, 64, 0) + adesivo("coracao_branco", 880, 1290, 68, 12),
    adesivo("sol", 110, 1260, 80, -8) + adesivo("hibisco", 880, 1470, 76, 10),
)
# 7.5 arco para baixo (sorriso)
V5 = cenas(
    [(L1A, arco(540, 380, 760, -58)), (L1B, arco(540, 496, 700, -58))],
    [(L2A, arco(540, 1080, 860, -58)), (L2B, arco(540, 1196, 820, -58))],
    [(L3, arco(540, 1380, 860, -60))],
    adesivo("hibisco", 110, 270, 86, -12) + adesivo("laco", 870, 280, 78, 10) + adesivo("onda", 470, 560, 62, -6),
    adesivo("concha", 120, 960, 84, -10) + adesivo("brilho", 880, 950, 64, 0) + adesivo("coracao_branco", 500, 1270, 64, 12),
    adesivo("sol", 120, 1250, 80, -8) + adesivo("hibisco", 880, 1260, 76, 10),
)
# 7.6 onda leve
V6 = cenas(
    [(L1A, onda(540, 400, 800, 34)), (L1B, onda(540, 516, 740, 34))],
    [(L2A, onda(540, 1100, 900, 34)), (L2B, onda(540, 1216, 860, 34))],
    [(L3, onda(540, 1400, 900, 36))],
    adesivo("hibisco", 110, 290, 86, -12) + adesivo("laco", 860, 455, 78, 10) + adesivo("onda", 180, 560, 62, -6),
    adesivo("concha", 110, 985, 84, -10) + adesivo("brilho", 890, 985, 64, 0) + adesivo("coracao_branco", 885, 1300, 68, 12),
    adesivo("sol", 100, 1260, 80, -8) + adesivo("hibisco", 890, 1480, 76, 10),
)
# 7.7 só a linha de cima curvada
V7 = cenas(
    [(L1A, arco(540, 420, 760, 64)), (L1B, reta(540, 536, 700))],
    [(L2A, arco(540, 1110, 860, 64)), (L2B, reta(540, 1226, 820))],
    [(L3, arco(540, 1420, 860, 64))],
    adesivo("hibisco", 120, 300, 88, -12) + adesivo("laco", 840, 470, 80, 10) + adesivo("onda", 190, 560, 62, -6),
    adesivo("concha", 120, 1000, 84, -10) + adesivo("brilho", 880, 975, 64, 0) + adesivo("coracao_branco", 880, 1290, 68, 12),
    adesivo("sol", 110, 1260, 80, -8) + adesivo("hibisco", 880, 1470, 76, 10),
)
# 7.8 arco-íris: duas linhas em arcos mais fortes, uma dentro da outra
V8 = cenas(
    [(L1A, arco(540, 460, 820, 115)), (L1B, arco(540, 570, 640, 95))],
    [(L2A, arco(540, 1150, 940, 115)), (L2B, arco(540, 1262, 760, 95))],
    [(L3, arco(540, 1450, 900, 115))],
    adesivo("hibisco", 70, 400, 84, -12) + adesivo("laco", 925, 400, 76, 10) + adesivo("onda", 500, 600, 60, -6),
    adesivo("concha", 50, 1080, 80, -10) + adesivo("brilho", 965, 950, 62, 0) + adesivo("coracao_branco", 505, 1290, 62, 12),
    adesivo("sol", 60, 1380, 78, -8) + adesivo("hibisco", 940, 1380, 74, 10),
)
# 7.9 subindo em curva
V9 = cenas(
    [(L1A, subindo(540, 400, 780, 62)), (L1B, subindo(560, 520, 720, 62))],
    [(L2A, subindo(540, 1100, 880, 62)), (L2B, subindo(560, 1220, 840, 62))],
    [(L3, subindo(540, 1400, 880, 66))],
    adesivo("hibisco", 120, 300, 84, -12) + adesivo("laco", 880, 380, 78, 10) + adesivo("onda", 140, 560, 62, -6),
    adesivo("concha", 120, 1010, 84, -10) + adesivo("brilho", 890, 990, 64, 0) + adesivo("coracao_branco", 900, 1330, 68, 12),
    adesivo("sol", 110, 1280, 80, -8) + adesivo("hibisco", 890, 1330, 76, 10),
)

NOME7 = "Adesivos de verão, curvado"
PAGINAS = [
    ("7.4", NOME7, "Arco para cima: as duas linhas sobem no meio, como nos vídeos que você mandou.", "pg", V4),
    ("7.5", NOME7, "Arco para baixo: as linhas fazem um sorriso.", "pg", V5),
    ("7.6", NOME7, "Onda leve: a frase sobe e desce de leve, como o mar.", "pg", V6),
    ("7.7", NOME7, "Só a linha de cima curvada; a de baixo fica reta.", "pg", V7),
    ("7.8", NOME7, "Arco-íris: curvas mais fortes, uma linha dentro da outra.", "pg", V8),
    ("7.9", NOME7, "Subindo em curva: a frase sobe da esquerda para a direita.", "pg", V9),
    ("2.2", "Editorial em minúsculo", "O 2.2 que você escolheu, todo em minúsculo.", "pb v-mar v-min", m.B),
]

CSS_CURVA = """
.g-svg { position:absolute; left:0; top:0; width:1080px; height:1920px; overflow:visible;
         filter:drop-shadow(0 2px 7px rgba(0,0,0,.45)) drop-shadow(0 1px 2px rgba(0,0,0,.35)); }
.g-svg.escura { filter:none; }
.g-curva { font:500 116px "Libre Caslon Condensed"; fill:#FCFDF5; }
.g-svg.escura .g-curva { fill:#3A1F0E; }
.v-min .b-titulo, .v-min .b-nota { text-transform:lowercase; }
.capa .lista.uma { grid-template-columns:1fr; gap:16px; }
.capa .lista.uma b { min-width:100px; }
"""


def capa():
    itens = "".join(f'<div><b>{num}</b>{desc.split(":")[0].rstrip(".")}</div>' for num, _, desc, _, _ in PAGINAS[:-1])
    itens += '<div><b>2.2</b>Editorial quente em minúsculo</div>'
    return ('<div class="area capa"><h1>Estilo 7 com a frase curvada<small>Madame Solara</small></h1>'
            '<div class="como">Me diga os números de que gostou, por exemplo 7.5 e 7.8.</div>'
            f'<div class="lista uma">{itens}</div>'
            '<div class="pe">De 7.4 a 7.9: o 7.1 que você escolheu, com a frase curvada como nos vídeos que você mandou. '
            'A última página é o 2.2 com todo o texto em minúsculo.</div></div>')


def main():
    clips, t = [], 0
    for _, _, _, classe, cs in PAGINAS:
        for foto, miolo in cs:
            clips.append(f'<div class="quadro clip" data-start="{t}" data-duration="1" data-track-index="{t}">{tela(classe, foto, miolo)}</div>')
            t += 1
    clips.append(f'<div class="quadro pagina clip" data-start="{t}" data-duration="1" data-track-index="{t}">{capa()}</div>')
    t += 1
    for num, nome, desc, classe, cs in PAGINAS:
        clips.append(f'<div class="quadro pagina clip" data-start="{t}" data-duration="1" data-track-index="{t}">'
                     f'{cp.pagina(num, nome, "G", desc, classe, cs)}</div>')
        t += 1
    html = f"""<!doctype html>
<!-- Gerado por trabalho/gerar-curvado.py. Não edite à mão. -->
<html lang="pt-BR" data-resolution="portrait">
<head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script>
<style>{m.CSS}{cp.CSS_EXTRA}{CSS_CURVA}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{t}" data-width="1080" data-height="1920">
{chr(10).join(clips)}
</div>
<script>
  const tl = gsap.timeline({{ paused: true }});
  tl.set({{}}, {{}}, {t});
  window.__timelines["main"] = tl;
  tl.seek(0);
</script>
</body></html>"""
    (AQUI / "reels" / "index.html").write_text(html, encoding="utf-8")
    print("ok", t, "s")


if __name__ == "__main__":
    main()
