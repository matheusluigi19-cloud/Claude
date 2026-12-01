"""Monta o PDF do cardápio de estilos dos Reels.

Pega a capa e as páginas (os últimos 3n+1 quadros de `_previa/cardapio-quadros`,
com n estilos: 9n cenas + capa + 3n páginas = 12n+1 quadros),
corta o pedaço de cima (1080 x 1080) de cada um e salva
`_previa/cardapio-estilos-reels.pdf`, uma página por quadro.
Rode de dentro de `trabalho/`, depois do snapshot (ver `estilo-reels.md`, seção 6).
"""
from pathlib import Path
from PIL import Image

AQUI = Path(__file__).resolve().parent
QUADROS = AQUI.parent / "_previa" / "cardapio-quadros"
SAIDA = AQUI.parent / "_previa" / "cardapio-estilos-reels.pdf"


def main():
    total = len(list(QUADROS.glob("frame-*.png")))
    n = (total - 1) // 12
    assert total == 12 * n + 1, f"{total} quadros não fecham com 12n+1"
    paginas = []
    for i in range(9 * n, total):
        q = next(QUADROS.glob(f"frame-*-at-{i}.5s.png"))
        im = Image.open(q).convert("RGB").crop((0, 0, 1080, 1080))
        paginas.append(im)
    paginas[0].save(SAIDA, save_all=True, append_images=paginas[1:], resolution=150)
    print(f"{SAIDA} ({len(paginas)} páginas)")


if __name__ == "__main__":
    main()
