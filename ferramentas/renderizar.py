"""Transforma peças em HTML da Madame Solara em PNG, no tamanho exato do Instagram.

Uso:
  python ferramentas/renderizar.py PECA.html [PECA2.html ...] [opções]

Opções:
  --formato story|feed|quadrado|todos   tamanho (padrão: story). "todos" gera os três (anúncio).
  --saida PASTA                         onde salvar (padrão: a pasta acima de trabalho/, ou a do HTML).
  --nome NOME                           nome base dos arquivos (padrão: nome do HTML).
  --guias                               desenha as áreas que o Instagram cobre (só para conferir).
  --previa                              além dos PNGs, monta previa.jpg com tudo lado a lado (para mostrar opções).
  --so-previa                           gera só a prévia, na pasta _previa/ da peça (não suja a pasta final).

Carrossel: o número de slides é detectado pelos elementos com class="slide".
Saída: NOME.png (1 slide, 1 formato), NOME-01.png... (slides), NOME-story.png / -feed / -quadrado (todos).
"""
import argparse, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path
from urllib.parse import quote

FORMATOS = {"story": (1080, 1920), "feed": (1080, 1350), "quadrado": (1080, 1080)}
NAVEGADORES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]


def navegador():
    for c in NAVEGADORES:
        if os.path.exists(c):
            return c
    for nome in ("chrome", "google-chrome", "chromium", "msedge"):
        if shutil.which(nome):
            return shutil.which(nome)
    sys.exit("Nao achei o Chrome nem o Edge neste computador.")


def contar_slides(html: Path) -> int:
    txt = re.sub(r"<!--.*?-->", "", html.read_text(encoding="utf-8"), flags=re.S)
    return max(1, len(re.findall(r'class="[^"]*\bslide\b', txt)))


def fotografar(nav, html: Path, destino: Path, w, h, query):
    destino = destino.resolve()
    url = "file:///" + quote(str(html.resolve()).replace("\\", "/")) + "?" + query
    perfil = tempfile.mkdtemp(prefix="solara-chrome-")
    try:
        # A janela headless às vezes reserva alguns pixels; fotografamos maior e cortamos.
        cmd = [nav, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--mute-audio",
               "--no-first-run", "--no-default-browser-check", f"--user-data-dir={perfil}",
               "--force-device-scale-factor=1", "--allow-file-access-from-files",
               f"--window-size={w},{h}", "--virtual-time-budget=6000",
               "--default-background-color=00000000", f"--screenshot={destino}", url]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if not destino.exists():
            sys.exit(f"Falhou ao gerar {destino.name}:\n{r.stderr[-800:]}")
    finally:
        shutil.rmtree(perfil, ignore_errors=True)
    from PIL import Image
    im = Image.open(destino)
    if im.size != (w, h):
        fundo = Image.new("RGB", (w, h), "white")
        fundo.paste(im.crop((0, 0, min(w, im.width), min(h, im.height))), (0, 0))
        im = fundo
    im.convert("RGB").save(destino)


def montar_previa(arquivos, destino: Path):
    from PIL import Image, ImageDraw, ImageFont
    alt = 640
    miniaturas = []
    for a in arquivos:
        im = Image.open(a).convert("RGB")
        im.thumbnail((10_000, alt))
        miniaturas.append((a.stem, im))
    por_linha = min(5, len(miniaturas))
    larg = max(im.width for _, im in miniaturas)
    gap, rot = 24, 40
    linhas = (len(miniaturas) + por_linha - 1) // por_linha
    folha = Image.new("RGB", (por_linha * (larg + gap) + gap, linhas * (alt + rot + gap) + gap), "#E9E4D8")
    d = ImageDraw.Draw(folha)
    try:
        fonte = ImageFont.truetype(str(Path(__file__).parent.parent / "madame-solara/site/fonts/WorkSans-Regular.ttf"), 22)
    except Exception:
        fonte = ImageFont.load_default()
    for i, (nome, im) in enumerate(miniaturas):
        x = gap + (i % por_linha) * (larg + gap)
        y = gap + (i // por_linha) * (alt + rot + gap)
        d.text((x, y + 6), nome, fill="#5E3416", font=fonte)
        folha.paste(im, (x, y + rot))
    folha.save(destino, quality=88)
    return destino


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("htmls", nargs="+")
    ap.add_argument("--formato", default="story", choices=list(FORMATOS) + ["todos"])
    ap.add_argument("--saida")
    ap.add_argument("--nome")
    ap.add_argument("--guias", action="store_true")
    ap.add_argument("--previa", action="store_true")
    ap.add_argument("--so-previa", action="store_true")
    a = ap.parse_args()

    nav = navegador()
    formatos = list(FORMATOS) if a.formato == "todos" else [a.formato]
    gerados = []
    for h in a.htmls:
        html = Path(h)
        if not html.exists():
            sys.exit(f"Nao achei {html}")
        pasta_peca = html.parent.parent if html.parent.name == "trabalho" else html.parent
        if a.so_previa:
            saida = pasta_peca / "_previa"
        elif a.saida:
            saida = Path(a.saida)
        else:
            saida = pasta_peca
        saida.mkdir(parents=True, exist_ok=True)
        base = a.nome if (a.nome and len(a.htmls) == 1) else html.stem
        n = contar_slides(html)
        for f in formatos:
            w, hgt = FORMATOS[f]
            for s in range(1, n + 1):
                nome = base
                if len(formatos) > 1:
                    nome += f"-{f}"
                if n > 1:
                    nome += f"-{s:02d}"
                q = f"s={s}&f={f}" + ("&guias=1" if a.guias else "")
                dest = saida / f"{nome}.png"
                fotografar(nav, html, dest, w, hgt, q)
                gerados.append(dest)
                from PIL import Image
                with Image.open(dest) as im:
                    print(f"{dest}  ({im.width}x{im.height})")
    if a.previa or a.so_previa:
        p = montar_previa(gerados, gerados[0].parent / "previa.jpg")
        print("PREVIA:", p)


if __name__ == "__main__":
    main()
