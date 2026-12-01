"""Cria o projeto de um Reels novo a partir do modelo da Madame Solara.

Uso:
  python ferramentas/reels/novo-reels.py criativos/AAAA-MM-DD-nome

Copia ferramentas/reels/modelo/ para criativos/AAAA-MM-DD-nome/trabalho/reels/
(fontes, estilos.css, emojis do iPhone, GSAP e logos já dentro de assets/). Antes, leia
ferramentas/reels/estilos.md (acabamento fixo, cardápio aprovado e rodízio). Depois edite trabalho/reels/index.html.

Para renderizar (de dentro de trabalho/reels/):
  npx --yes hyperframes@0.10.2 snapshot --at 1,3,5     quadros para conferir
  npx --yes hyperframes@0.10.2 render -o ../../reels.mp4   vídeo final na pasta da peça
"""
import shutil, sys
from pathlib import Path

if len(sys.argv) != 2:
    sys.exit(__doc__)
peca = Path(sys.argv[1])
destino = peca / "trabalho" / "reels"
if destino.exists():
    sys.exit(f"Ja existe: {destino}")
modelo = Path(__file__).parent / "modelo"
shutil.copytree(modelo, destino)
(destino / "assets" / "fotos").mkdir(exist_ok=True)
print(destino)
