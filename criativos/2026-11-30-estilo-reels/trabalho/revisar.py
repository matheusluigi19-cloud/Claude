"""Junta as 9 cenas com as linhas das áreas seguras (250 px em cima, 340 px embaixo) para conferir."""
import sys
from PIL import Image, ImageDraw
from pathlib import Path
A = Path(__file__).parent.parent / "_previa" / "amostras"
out = sys.argv[1]
ini = int(sys.argv[2]) if len(sys.argv) > 2 else 0  # primeira cena (0 = A, 9 = D)
W, H = 480, 853
im = Image.new("RGB", (W * 3, H * 3), "white")
for i in range(9):
    f = Image.open(A / f"frame-{i+ini:02d}-at-{i+ini}.5s.png").convert("RGB")
    d = ImageDraw.Draw(f)
    d.line([(0, 250), (1080, 250)], fill=(255, 0, 0), width=4)
    d.line([(0, 1580), (1080, 1580)], fill=(255, 0, 0), width=4)
    im.paste(f.resize((W, H)), ((i % 3) * W, (i // 3) * H))
im.save(out, quality=88)
