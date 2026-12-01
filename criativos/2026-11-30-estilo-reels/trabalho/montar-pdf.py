"""Monta o PDF do cardápio de estilos dos Reels.

Pega os quadros 90 (capa) a 120 (página 10.3) de `_previa/cardapio-quadros`,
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
    paginas = []
    for i in range(90, 121):
        q = QUADROS / f"frame-{i:02d}-at-{i}.5s.png"
        if not q.exists():
            q = QUADROS / f"frame-{i:03d}-at-{i}.5s.png"
        im = Image.open(q).convert("RGB").crop((0, 0, 1080, 1080))
        paginas.append(im)
    paginas[0].save(SAIDA, save_all=True, append_images=paginas[1:], resolution=150)
    print(f"{SAIDA} ({len(paginas)} páginas)")


if __name__ == "__main__":
    main()
