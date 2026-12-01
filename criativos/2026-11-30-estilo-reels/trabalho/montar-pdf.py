"""Monta um PDF de páginas a partir dos quadros fotografados.

Serve para o cardápio e para as demonstrações (mesma estrutura): com P páginas,
os quadros são 3P cenas + 1 capa + P páginas = 4P+1. O programa pega a capa e as
páginas (do quadro 3P em diante), corta o pedaço de cima (1080 x 1080) de cada um
e salva um PDF, uma página por quadro.

Uso (de dentro de `trabalho/`, depois do snapshot; ver `estilo-reels.md`, seção 6):
  python montar-pdf.py                       -> cardápio (_previa/cardapio-quadros -> cardapio-estilos-reels.pdf)
  python montar-pdf.py <pasta-quadros> <saida.pdf>
"""
import sys
from pathlib import Path
from PIL import Image

AQUI = Path(__file__).resolve().parent
QUADROS = AQUI.parent / "_previa" / "cardapio-quadros"
SAIDA = AQUI.parent / "_previa" / "cardapio-estilos-reels.pdf"


def main(quadros=QUADROS, saida=SAIDA):
    quadros, saida = Path(quadros), Path(saida)
    total = len(list(quadros.glob("frame-*.png")))
    p = (total - 1) // 4
    assert total == 4 * p + 1, f"{total} quadros não fecham com 4P+1"
    paginas = []
    for i in range(3 * p, total):
        q = next(quadros.glob(f"frame-*-at-{i}.5s.png"))
        paginas.append(Image.open(q).convert("RGB").crop((0, 0, 1080, 1080)))
    paginas[0].save(saida, save_all=True, append_images=paginas[1:], resolution=150)
    print(f"{saida} ({len(paginas)} páginas)")


if __name__ == "__main__":
    main(*sys.argv[1:3])
