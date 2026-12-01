"""Monta o vídeo de base de um Reels a partir de um vídeo gravado, já com o acabamento fixo da Madame Solara.

O que ele faz (regras em ferramentas/reels/estilos.md, seção 1):
  - câmera parada: segue o fundo (parede e objetos parados) e trava o quadro, tirando o balanço da mão;
  - mesmo enquadramento e mesma escala em todos os cortes (todas as tomadas são presas ao mesmo quadro de referência);
  - fusão curta entre as tomadas ("fusao", padrão 0,4 s; 0 = corte seco), sem escurecer: ela pediu cortes suaves;
  - borrão suave por cima do que não pode aparecer (o telefone impresso na ecobag, por exemplo);
  - câmera lenta opcional por tomada (vídeo de 60 fps tocado a 30 fps = metade da velocidade, sem perder quadro);
  - cor do iPhone (HDR HLG) convertida para tela comum, como nos testes de 2026-11-30.

Uso (da raiz do vault):
    python ferramentas/reels/montar-base.py criativos/AAAA-MM-DD-nome/trabalho/base.json

Formato do base.json (coordenadas em pixels do vídeo original reduzido para 1080 x 1920; tempos em segundos do original):
{
  "origem": "Material para criação/IMG_7553.MOV",
  "saida": "criativos/.../trabalho/reels/assets/fotos/base.mp4",
  "zoom": 1.15,                  # 1.0 = quadro inteiro; acima disso, aproxima (precisa de folga para travar a câmera)
  "centro_x": 490,               # ponto do original que fica no meio da tela, na horizontal
  "topo": 40,                    # linha do original que fica no alto da tela (deixe 30 a 50 de folga para travar)
  "referencia": 1.0,             # instante do original usado como quadro fixo
  "fusao": 0.4,                  # segundos de fusão entre uma tomada e a seguinte, sem escurecer (0 = corte seco)
  "faixa_fundo": [80, 900],      # faixa (y de cima, y de baixo) do original com fundo parado, para seguir a câmera
  "tomadas": [{"de": 0.0, "ate": 2.9, "velocidade": 1.0, "nome": "ecobag"}],
  "borroes": [{"de": 0.0, "ate": 1.9, "caixa": [870, 1120, 970, 1370]}]   # caixa = x0, y0, x1, y1
}
Saída: o MP4 (1080 x 1920, 30 fps, sem som) e, ao lado, <saida>.tomadas.txt com o início de cada tomada na base.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

COR = ("eq=contrast=1.08:brightness=-0.02:saturation=1.14")
FPS = 30
MIN_PICO = 0.1     # abaixo disso a medida da câmera não é confiável (mão na frente): usa a vizinha
SUAVE = 9          # média móvel da posição da câmera, em quadros


def ler_quadros(src, de, dura, fps_in, W, H):
    vf = (f"fps={fps_in},scale={W}:{H}:in_color_matrix=bt2020:out_color_matrix=bt709:flags=lanczos,{COR},"
          f"scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{de:.3f}", "-t", f"{dura:.3f}", "-i", src,
                          "-vf", vf, "-an", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    n = W * H * 3
    try:
        while True:
            b = p.stdout.read(n)
            if len(b) < n:
                break
            yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    finally:
        if p.poll() is None:
            p.kill()
        p.wait()


def cinza_reduzido(fr):
    return fr[::4, ::4].mean(axis=2).astype(np.float32)


class Rastreador:
    """Mede quanto o quadro andou em relação à referência (correlação de fase na faixa de fundo)."""

    def __init__(self, ref_cinza, y0, y1):
        self.y0, self.y1 = y0, y1
        h, w = y1 - y0, ref_cinza.shape[1]
        self.janela = np.outer(np.hanning(h), np.hanning(w)).astype(np.float32)
        self.R = np.conj(np.fft.fft2(self._prep(ref_cinza)))

    def _prep(self, g):
        a = g[self.y0:self.y1]
        return (a - a.mean()) * self.janela

    def medir(self, g):
        F = np.fft.fft2(self._prep(g)) * self.R
        c = np.fft.ifft2(F / (np.abs(F) + 1e-6)).real
        ky, kx = np.unravel_index(np.argmax(c), c.shape)
        pico = c[ky, kx]

        def fino(k, eixo):  # ajuste de parábola para meio pixel
            n = c.shape[eixo]
            a = c[(ky - 1) % n, kx] if eixo == 0 else c[ky, (kx - 1) % n]
            b = c[(ky + 1) % n, kx] if eixo == 0 else c[ky, (kx + 1) % n]
            den = a - 2 * pico + b
            d = 0.5 * (a - b) / den if abs(den) > 1e-9 else 0
            v = k + d
            return v - n if v > n / 2 else v

        return fino(kx, 1) * 4, fino(ky, 0) * 4, pico


def suavizar(v, ok):
    v = np.array(v, float)
    ok = np.array(ok, bool)
    if not ok.any():
        return np.zeros_like(v)
    idx = np.arange(len(v))
    v = np.interp(idx, idx[ok], v[ok])
    k = min(SUAVE, len(v))
    pad = np.pad(v, (k // 2, k - 1 - k // 2), mode="edge")
    return np.convolve(pad, np.ones(k) / k, mode="valid")


def borrar(fr, caixas, z):
    if not caixas:
        return fr
    im = Image.fromarray(fr)
    for x0, y0, x1, y1 in caixas:
        x0, y0, x1, y1 = [int(round(v * z)) for v in (x0, y0, x1, y1)]
        m = int(24 * z)
        bx0, by0 = max(0, x0 - m), max(0, y0 - m)
        bx1, by1 = min(im.width, x1 + m), min(im.height, y1 + m)
        if bx1 <= bx0 or by1 <= by0:
            continue
        pedaco = im.crop((bx0, by0, bx1, by1))
        borrado = pedaco.filter(ImageFilter.GaussianBlur(14 * z))
        mascara = Image.new("L", pedaco.size, 0)
        ImageDraw.Draw(mascara).ellipse((x0 - bx0, y0 - by0, x1 - bx0, y1 - by0), fill=255)
        mascara = mascara.filter(ImageFilter.GaussianBlur(10 * z))
        im.paste(borrado, (bx0, by0), mascara)
    return np.asarray(im)


def main(cfg_path):
    raiz = Path(__file__).resolve().parents[2]
    cfg = json.loads(Path(cfg_path).read_text(encoding="utf-8"))
    src = str(raiz / cfg["origem"])
    saida = raiz / cfg["saida"]
    saida.parent.mkdir(parents=True, exist_ok=True)
    z = float(cfg.get("zoom", 1.15))
    W, H = int(round(1080 * z / 4)) * 4, int(round(1920 * z / 4)) * 4
    cx, topo = float(cfg.get("centro_x", 540)), float(cfg.get("topo", 40))
    base_x, base_y = cx * z - 540, topo * z
    fy0, fy1 = cfg.get("faixa_fundo", [80, 900])
    gy0, gy1 = int(fy0 * z / 4), int(fy1 * z / 4)

    ref = next(ler_quadros(src, float(cfg.get("referencia", 1.0)), 0.2, FPS, W, H))
    rast = Rastreador(cinza_reduzido(ref), gy0, gy1)

    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920",
                            "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:in_range=pc:out_range=tv",
                            "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-g", "30", "-pix_fmt", "yuv420p",
                            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                            "-movflags", "+faststart", str(saida)], stdin=subprocess.PIPE)
    fus = int(round(float(cfg.get("fusao", 0.4)) * FPS))   # quadros de fusão entre uma tomada e a seguinte
    folha, t_base, presos, cauda = [], 0.0, 0, []
    tomadas = cfg["tomadas"]
    for k, tom in enumerate(tomadas):
        de, ate, vel = float(tom["de"]), float(tom["ate"]), float(tom.get("velocidade", 1.0))
        fps_in = FPS / vel
        quadros, dxs, dys, oks = [], [], [], []
        for fr in ler_quadros(src, de, ate - de, fps_in, W, H):
            dx, dy, pico = rast.medir(cinza_reduzido(fr))
            quadros.append(fr); dxs.append(dx); dys.append(dy); oks.append(pico >= MIN_PICO)
        sx, sy = suavizar(dxs, oks), suavizar(dys, oks)
        saida_tom = []
        for i, fr in enumerate(quadros):
            t = de + i / fps_in
            caixas = [b["caixa"] for b in cfg.get("borroes", []) if b["de"] <= t < b["ate"]]
            fr = borrar(fr, caixas, z)
            x0, y0 = base_x + sx[i], base_y + sy[i]
            xc, yc = int(round(min(max(x0, 0), W - 1080))), int(round(min(max(y0, 0), H - 1920)))
            presos += (xc != int(round(x0))) or (yc != int(round(y0)))
            saida_tom.append(np.ascontiguousarray(fr[yc:yc + 1920, xc:xc + 1080]))
        quadros.clear()
        # fusão sem escurecer: o fim da tomada anterior se mistura ao começo desta
        n = min(len(cauda), len(saida_tom))
        for j in range(n):
            a = (j + 1) / (n + 1)
            mix = cauda[j].astype(np.float32) * (1 - a) + saida_tom[j].astype(np.float32) * a
            enc.stdin.write(np.clip(mix + 0.5, 0, 255).astype(np.uint8).tobytes())
        ultima = k == len(tomadas) - 1
        guarda = 0 if ultima else min(fus, max(0, len(saida_tom) - n) // 2)
        for fr in saida_tom[n:len(saida_tom) - guarda]:
            enc.stdin.write(fr.tobytes())
        cauda = saida_tom[len(saida_tom) - guarda:] if guarda else []
        dura = (len(saida_tom) - guarda) / FPS   # a parte desta tomada que conta na linha do tempo
        fusao_txt = f"\tfusão com a anterior {t_base:.2f}-{t_base + n / FPS:.2f} s" if n else ""
        folha.append(f"{tom.get('nome', '')}\toriginal {de:.2f}-{ate:.2f} s\tvelocidade {vel:g}\t"
                     f"base {t_base:.2f}-{t_base + dura:.2f} s{fusao_txt}\tcâmera: dx {min(sx):+.0f}..{max(sx):+.0f} "
                     f"dy {min(sy):+.0f}..{max(sy):+.0f} px\tmedidas fracas {oks.count(False)}/{len(oks)}")
        t_base += dura
    enc.stdin.close()
    enc.wait()
    Path(str(saida) + ".tomadas.txt").write_text("\n".join(folha) + f"\ntotal {t_base:.2f} s\n", encoding="utf-8")
    print("\n".join(folha))
    print(f"total {t_base:.2f} s -> {saida}")
    if presos:
        print(f"AVISO: {presos} quadros bateram na borda (aumente o zoom ou a folga do topo)")


if __name__ == "__main__":
    main(sys.argv[1])
