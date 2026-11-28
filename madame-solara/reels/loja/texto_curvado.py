"""Camada do "texto curvado" para o vídeo IMG_5110: o bloco de texto (texto-curvado.html) é
inchado no meio, como no modelo (colunas do centro esticadas na vertical, bordas encolhidas),
e vai para a parte de cima do quadro, junto com o logo embaixo.

Uso: python texto_curvado.py <cor> [fonte] [reto|ig]   (precisa de node/playwright para o bloco de texto)
Gera assets/camada-curvado-<cor>.png, ou -<fonte>-<cor>.png com fonte (1080x1920).
"""
import subprocess
import sys

import numpy as np
from PIL import Image

cor = sys.argv[1]
fonte = sys.argv[2] if len(sys.argv) > 2 else ""
modo = sys.argv[3] if len(sys.argv) > 3 else ""
reto = modo in ("reto", "ig")
nome = (f"{fonte}-{cor}" if fonte else cor) + (f"-{modo}" if modo else "")
bruto = f"/tmp/texto-curvado-{nome}.png"
js = f"""
const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const p = await b.newPage({{ viewport: {{ width: 1080, height: 1000 }}, deviceScaleFactor: 2 }});
  await p.goto('file://' + {repr(__file__.rsplit('/', 1)[0] + '/texto-curvado.html')} + '?cor={cor}&fonte={fonte}&estilo={modo}');
  await p.waitForSelector('body[data-pronto="1"]');
  await p.screenshot({{ path: '{bruto}', omitBackground: true }});
  await b.close();
}})();
"""
subprocess.run(["node", "-e", js], check=True)

im = np.asarray(Image.open(bruto).convert("RGBA")).astype(np.float32)
H, W = im.shape[:2]
cx, cy = W / 2, H / 2
K = 0.0 if reto else 0.42                                   # quanto o centro estica em relação às bordas
ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
dx = np.clip((xs - cx) / (0.5 * 800 * 2 * 1.06), -1, 1)
s = 1 + K * (1 - dx ** 2)                  # escala vertical de cada coluna
src_y = cy + (ys - cy) / s
y0 = np.clip(np.floor(src_y).astype(int), 0, H - 2); t = (src_y - y0)[..., None]
x0 = xs.astype(int)
out = im[y0, x0] * (1 - t) + im[y0 + 1, x0] * t
out[(src_y < 0) | (src_y > H - 1)] = 0
curvo = Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA").resize((1080, 1000), Image.LANCZOS)

camada = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
caixa = curvo.getbbox()
alvo_centro = 520                          # centro do texto no alto do quadro (área segura do Reels)
camada.alpha_composite(curvo, (0, alvo_centro - (caixa[1] + caixa[3]) // 2))
camada.alpha_composite(Image.open("assets/camada-logo.png").convert("RGBA"))
camada.save(f"assets/camada-curvado-{nome}.png")
print(nome, "texto de", alvo_centro - (caixa[3] - caixa[1]) // 2, "a", alvo_centro + (caixa[3] - caixa[1]) // 2)
