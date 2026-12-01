"""Gera reels/index.html com o PDF "escolhidos e novos": as 5 variantes que a Stephanie escolheu no
cardápio (2.2 em minúsculo, 6.2, 7.1, 8.3 e 13.1, com os números de antes) e as demonstrações novas
do 7.1 com a frase curvada (7.4 a 7.9).

Pedido (2026-11-30): "O pdf que vai vir tem que estar com os modelos que escolhe e as novas".

Linha do tempo: 1 s por quadro, mesma estrutura do cardápio (P páginas -> 4P+1 quadros).
  0..32   cenas (11 páginas x 3 cenas)
  33      capa
  34..44  páginas (2.2, 6.2, 7.1, 8.3, 13.1, 7.4 ... 7.9)
Uso (de dentro de trabalho/):  python gerar-escolhidos.py
Depois, de dentro de trabalho/reels/:
  npx --yes hyperframes@0.10.2 snapshot --no-end --at 0.5,1.5,...,44.5 -o ../../_previa/escolhidos-quadros
e então:  python montar-pdf.py ../_previa/escolhidos-quadros ../_previa/cardapio-escolhidos-e-novos.pdf
"""
import importlib.util
from pathlib import Path

AQUI = Path(__file__).parent


def _carrega(nome, arq):
    spec = importlib.util.spec_from_file_location(nome, AQUI / arq)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


cv = _carrega("curvado", "gerar-curvado.py")
cp, m = cv.cp, cv.m
tela = m.tela


def do_cardapio(num):
    """(num, nome, desc, classe, cenas) de uma variante do cardápio, pelo número (ex.: '6.2')."""
    e, v = (int(x) for x in num.split("."))
    _, base, nome, variantes = cp.ESTILOS[e - 1]
    desc, extra, cenas = variantes[v - 1]
    return (num, nome, desc, (base + " " + extra).strip(), cenas)


_22 = cv.PAGINAS[-1]   # o 2.2 refeito em minúsculo
ESCOLHIDOS = [
    ("2.2", "Editorial em minúsculo", "Nas cores do mar, com todo o texto em minúsculo, como você pediu.", _22[3], _22[4]),
    do_cardapio("6.2"),
    do_cardapio("7.1"),
    do_cardapio("8.3"),
    do_cardapio("13.1"),
]
NOVOS = [(num, nome, desc, classe, cs) for num, nome, desc, classe, cs in cv.PAGINAS[:-1]]
PAGINAS = [(p, "escolhido") for p in ESCOLHIDOS] + [(p, "novo") for p in NOVOS]

CURTO = {"2.2": "Editorial em minúsculo", "6.2": "Rabisco à mão azul", "7.1": "Adesivos de verão",
         "8.3": "Serifa e letra à mão", "13.1": "Faixas azuis",
         "7.4": "Arco para cima", "7.5": "Arco para baixo", "7.6": "Onda leve",
         "7.7": "Só a de cima curvada", "7.8": "Arco-íris", "7.9": "Subindo em curva"}

CSS_ESC = """
.capa .grupos { position:absolute; left:70px; right:70px; top:400px; display:grid; grid-template-columns:1fr 1fr; gap:40px; }
.capa .grupo h2 { margin:0 0 18px; font:700 26px "Instrument Sans"; letter-spacing:.16em; text-transform:uppercase; color:#7A5A44; }
.capa .grupo h2 span { display:block; margin-top:6px; font:500 24px "Instrument Sans"; letter-spacing:0; text-transform:none; }
.capa .grupo div { font:500 34px/1.2 "Instrument Sans"; color:#5E3416; white-space:nowrap; margin-bottom:16px; }
.capa .grupo b { display:inline-block; min-width:96px; font:700 38px "Instrument Sans"; color:#3A1F0E; }
.capa .grupo.novo { padding-left:36px; border-left:3px solid #F2C14E; }
.capa .pe { top:930px; }
.p-selo { display:inline-block; margin-left:14px; padding:3px 14px; border-radius:20px; font:700 22px "Instrument Sans";
          letter-spacing:.12em; vertical-align:3px; }
.p-selo.escolhido { border:2px solid #7A5A44; color:#5E3416; }
.p-selo.novo { border:2px solid #F2C14E; color:#3A1F0E; background:#FDF1CC; }
"""


def capa():
    esc = "".join(f'<div><b>{p[0]}</b>{CURTO[p[0]]}</div>' for p in ESCOLHIDOS)
    nov = "".join(f'<div><b>{p[0]}</b>{CURTO[p[0]]}</div>' for p in NOVOS)
    return ('<div class="area capa"><h1>Seus escolhidos e os novos<small>Madame Solara · Reels</small></h1>'
            '<div class="como">Me diga os números de que gostou, por exemplo 7.5 e 7.8.</div>'
            '<div class="grupos">'
            f'<div class="grupo"><h2>Já escolhidos<span>os que você marcou no cardápio</span></h2>{esc}</div>'
            f'<div class="grupo novo"><h2>Novos<span>o 7.1 com a frase curvada</span></h2>{nov}</div>'
            '</div>'
            '<div class="pe">Os escolhidos mantêm o número do cardápio. Os novos continuam a numeração do 7. '
            'Cada página mostra 3 cenas de um mesmo Reels, com quadros reais do vídeo da embalagem.</div></div>')


def pagina(num, nome, desc, classe, cs, tipo):
    html = cp.pagina(num, nome, "G", desc, classe, cs)   # "G": rodapé comum (o 13.1 já foi escolhido)
    e, v = num.split(".")
    alvo = f'Estilo {e} · variante {v}</div>'
    selo = "Já escolhido" if tipo == "escolhido" else "Novo"
    assert html.count(alvo) == 1
    return html.replace(alvo, f'Estilo {e} · variante {v}<span class="p-selo {tipo}">{selo}</span></div>')


def main():
    clips, t = [], 0
    for (_, _, _, classe, cs), _ in PAGINAS:
        for foto, miolo in cs:
            clips.append(f'<div class="quadro clip" data-start="{t}" data-duration="1" data-track-index="{t}">{tela(classe, foto, miolo)}</div>')
            t += 1
    clips.append(f'<div class="quadro pagina clip" data-start="{t}" data-duration="1" data-track-index="{t}">{capa()}</div>')
    t += 1
    for (num, nome, desc, classe, cs), tipo in PAGINAS:
        clips.append(f'<div class="quadro pagina clip" data-start="{t}" data-duration="1" data-track-index="{t}">'
                     f'{pagina(num, nome, desc, classe, cs, tipo)}</div>')
        t += 1
    html = f"""<!doctype html>
<!-- Gerado por trabalho/gerar-escolhidos.py. Não edite à mão. -->
<html lang="pt-BR" data-resolution="portrait">
<head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script>
<style>{m.CSS}{cp.CSS_EXTRA}{cv.CSS_CURVA}{CSS_ESC}</style></head>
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
