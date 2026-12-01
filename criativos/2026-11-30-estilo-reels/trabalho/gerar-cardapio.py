"""Gera reels/index.html com o cardápio numerado de estilos dos Reels (para o PDF).

Usa as cenas e o CSS de gerar-amostras.py e acrescenta as variantes de cada estilo.
Linha do tempo: 1 s por quadro.
  0..116   cenas (13 estilos x 3 variantes x 3 cenas, em ordem)
  117      capa (como responder + lista dos estilos)
  118..156 páginas das variantes (1.1, 1.2, ... 13.3)
Uso (de dentro de trabalho/):  python gerar-cardapio.py
Depois, de dentro de trabalho/reels/:
  npx --yes hyperframes@0.10.2 snapshot --no-end --at 0.5,1.5,...,156.5 -o ../../_previa/cardapio-quadros
e então:  python montar-pdf.py
As páginas usam só os 1080 px de cima do quadro (página quadrada 1080 x 1080).
"""
import importlib.util
from pathlib import Path

AQUI = Path(__file__).parent
spec = importlib.util.spec_from_file_location("amostras", AQUI / "gerar-amostras.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

EMO, adesivo, tela = m.EMO, m.adesivo, m.tela
sol_traco, rabisco_circulo, raios_elipse, sublinhado, estrelas = m.sol_traco, m.rabisco_circulo, m.raios_elipse, m.sublinhado, m.estrelas
OURO = "#A57D2C"

# ---------- cenas novas das variantes ----------
A2 = [
    ("cena1", f'<p class="a-frase escura" style="top:262px">Você pediu<br>uma peça. {EMO["concha"]}</p>'),
    ("cena2", f'<p class="a-frase escura" style="top:262px">Tudo isso por<br>uma peça só? {EMO["onda"]}</p>'),
    ("cena3", f'<p class="a-frase escura" style="top:262px">Sim, madame. {EMO["sol"]}</p>'),
]

B3 = [
    ("cena1", '<h2 class="b-titulo" style="top:262px">Você pediu<br><em>uma peça.</em></h2>' + sol_traco(190, 440, 30, OURO)),
    ("cena2", '<h2 class="b-titulo" style="top:262px">Tudo isso por<br><em>uma peça só?</em></h2>' + sol_traco(112, 440, 26, OURO)),
    ("cena3", '<h2 class="b-titulo" style="top:262px">Sim,<br><em>madame.</em></h2>' + sol_traco(215, 440, 30, OURO, sombra=True)),
]

C3 = [(foto, miolo.replace(EMO["brilho"], EMO["concha"]).replace(EMO["coracao"], EMO["onda"])) for foto, miolo in m.C]

D3 = [
    ("cena1", '<p class="d-leg" style="top:262px">você pediu<br>uma <span class="aceso">peça.</span></p>'),
    ("cena2", '<p class="d-leg" style="top:262px">tudo <span class="aceso">isso</span> por<br>uma peça só?</p>'),
    ("cena3", '<p class="d-leg" style="top:262px">sim, <span class="aceso">madame.</span></p>'),
]

F3 = [
    ("cena1", '<p class="f-mao" style="top:262px">você pediu uma peça...</p>'
              + sublinhado(330, 760, 372, "#3A1F0E") + sol_traco(850, 520, 30, "#3A1F0E")),
    ("cena2", '<p class="f-mao" style="top:262px">tudo isso por uma peça só?</p>'
              + rabisco_circulo(730, 1290, 235, 190, "#FCFDF5", sombra=True) + raios_elipse(730, 1290, 235, 190, "#FCFDF5", sombra=True)),
    ("cena3", rabisco_circulo(305, 965, 195, 265, "#FCFDF5", sombra=True) + raios_elipse(305, 965, 195, 265, "#FCFDF5", sombra=True)
              + '<p class="f-mao claro" style="top:1340px">sim, madame ♡</p>'),
]

G3 = [
    ("cena1", '<p class="g-frase escura esq" style="top:285px">você pediu<br>uma peça.</p>'
              + adesivo("brilho", 560, 268, 60, 0) + adesivo("laco", 470, 395, 80, 10)),
    ("cena4", '<p class="g-frase esq" style="top:1010px">tudo isso por<br>uma peça só?</p>'
              + adesivo("brilho", 650, 960, 56, 0) + adesivo("coracao_branco", 700, 1110, 72, 12)),
    ("cena3", '<p class="g-frase esq" style="top:1300px">sim, madame.</p>'
              + adesivo("laco", 680, 1290, 76, 10) + adesivo("coracao_branco", 170, 1420, 64, -8)),
]

H3 = [
    ("cena1", '<div class="h-bloco" style="top:262px"><span class="h-serif peq">você pediu</span><span class="h-mao gde">uma peça.</span></div>'
              + adesivo("hibisco", 890, 330, 72, 10)),
    ("cena4", '<div class="h-bloco claro" style="top:950px"><span class="h-serif peq">tudo isso por</span><span class="h-mao gde">uma peça só?</span></div>'
              + adesivo("peixe", 150, 880, 76, -10)),
    ("cena3", '<div class="h-bloco" style="top:262px"><span class="h-serif peq">sim,</span><span class="h-mao gde">madame.</span></div>'
              + adesivo("concha", 790, 290, 74, 12)),
]

I3 = [
    ("cena1", '<p class="i-frase" style="top:1110px">Você pediu<br>uma peça.</p>' + adesivo("concha", 100, 1060, 84, -10) + adesivo("brilho", 885, 1270, 64, 0)),
    ("cena4", '<p class="i-frase" style="top:1000px">Tudo isso por<br>uma peça só?</p>' + adesivo("concha", 90, 945, 84, -10) + adesivo("brilho", 890, 1195, 64, 0)),
    ("cena3", '<p class="i-frase" style="top:1320px">Sim, madame.</p>' + adesivo("concha", 95, 1265, 78, -10) + adesivo("brilho", 885, 1420, 60, 0)),
]

# ---------- K, L, M: da análise da Costa Mar e da Lindimais (só inspiração) ----------
# K. Escrito dentro: uma palavra por linha, letra redonda e grossa, numa parte lisa do quadro;
#    depois do corte, a resposta em creme sobre a peça.
K = [
    ("cena1", '<p class="k-col" style="top:300px;left:800px">Você<br>pediu<br>uma<br>peça.</p>'),
    ("cena4", '<p class="k-col claro" style="top:760px;left:640px">Tudo<br>isso<br>por<br>uma<br>peça<br>só?</p>'),
    ("cena3", '<p class="k-col claro" style="top:1330px;left:560px">Sim,<br>madame.</p>'),
]
K3 = [
    ("cena1", '<p class="k-col" style="top:300px;left:800px">você<br>pediu<br>uma<br><span class="k-ult">peça.</span></p>'
              + adesivo("concha", 860, 640, 70, -10)),
    ("cena4", '<p class="k-col claro" style="top:760px;left:640px">tudo<br>isso<br>por<br>uma<br>peça<br><span class="k-ult">só?</span></p>'
              + adesivo("brilho", 860, 1200, 62, 0)),
    ("cena3", '<p class="k-col claro" style="top:1330px;left:560px">sim,<br><span class="k-ult">madame.</span></p>'
              + adesivo("concha", 900, 1290, 66, 10)),
]

# L. Palavra dourada: uma palavra cursiva fixa por várias tomadas, ligadas por um clarão de luz de sol.
CLARAO = '<div class="l-clarao"></div>'
L = [
    ("cena4", '<div class="l-bloco" style="top:1270px"><p class="l-palavra">madame</p><p class="l-linha">Você pediu uma peça.</p></div>'),
    ("cena4", CLARAO + '<div class="l-bloco" style="top:1270px"><p class="l-palavra">madame</p><p class="l-linha">Tudo isso por uma peça só?</p></div>'),
    ("cena3", '<div class="l-bloco" style="top:1270px"><p class="l-palavra">madame</p><p class="l-linha">Você é o seu padrão!</p></div>'),
]
L3 = [
    ("cena1", '<div class="l-bloco alto" style="top:262px"><p class="l-palavra">madame</p><p class="l-linha">Você pediu uma peça.</p></div>'),
    ("cena1", CLARAO + '<div class="l-bloco alto" style="top:262px"><p class="l-palavra">madame</p><p class="l-linha">Tudo isso por uma peça só?</p></div>'),
    ("cena2", '<div class="l-bloco alto" style="top:262px"><p class="l-palavra">madame</p><p class="l-linha">Você é o seu padrão!</p></div>'),
]


# M. Faixas de maré: uma palavra por linha, cada uma numa faixa justa de cor, desalinhadas como ondas.
def faixas(palavras, top, cx, fim=""):
    ondas = [-22, 16, -10, 24, -16, 8]
    spans = "".join(f'<span style="--dx:{ondas[i % len(ondas)]}px">{p}</span>' for i, p in enumerate(palavras))
    return f'<div class="m-faixas" style="top:{top}px;left:{cx - 400}px">{spans}</div>{fim}'


M = [
    ("cena1", faixas(["Você", "pediu", "uma", "peça."], 1060, 640)),
    ("cena4", faixas(["Tudo", "isso", "por", "uma", "peça", "só?"], 760, 760)),
    ("cena3", faixas(["Sim,", "madame."], 1340, 740, estrelas([(990, 1325, 40), (1025, 1430, 24), (455, 1480, 30)], "#FCFDF5"))),
]

AVISO_M = "Atenção: aqui cada palavra tem cor atrás. Você recusou fundo atrás da frase; fica só como opção."

# ---------- o cardápio: estilo -> variantes (descrição, classe extra, cenas) ----------
ESTILOS = [
    ("A", "pa", "Legenda nativa", [
        ("Frase embaixo, letra do próprio Instagram, emoji no fim.", "", m.A),
        ("Frase no alto, sobre a parede clara, com emoji de concha, onda e sol.", "", A2),
        ("A mesma legenda em letra itálica com serifa, mais delicada.", "v-italico", m.A),
    ]),
    ("B", "pb", "Editorial quente", [
        ("Título no alto, palavra em itálico e nota à mão com seta em onda.", "", m.B),
        ("O mesmo, nas cores do mar: azul-marinho e azul.", "v-mar", m.B),
        ("Sem nota e sem seta: um solzinho dourado desenhado ao lado do título.", "", B3),
    ]),
    ("C", "pc", "Etiquetas", [
        ("Etiqueta azul com um solzinho, como a etiqueta da Solara.", "", m.C),
        ("Etiqueta nas cores do pôr do sol: terracota e amarelo.", "v-poente", m.C),
        ("Etiqueta pendurada por um cordão dourado, com concha e onda.", "v-cordao", C3),
    ]),
    ("D", "pd", "Legenda que acende", [
        ("Caixa alta com contorno; a palavra da vez acende em amarelo.", "", m.D),
        ("Contorno azul-marinho e a palavra da vez em azul do mar.", "v-mar-d", m.D),
        ("Em letra minúscula, no alto da tela.", "", D3),
    ]),
    ("E", "pe", "Gigante", [
        ("Uma palavra enorme só no contorno e a frase pequena embaixo.", "", m.E),
        ("A palavra enorme cheia de amarelo-sol.", "v-cheia", m.E),
        ("A palavra enorme em serifa clássica, terracota no claro e amarela no escuro.", "v-serifa", m.E),
    ]),
    ("F", "pf", "Rabisco à mão", [
        ("Escrito à mão, com sublinhado em onda, brilhos de luz e círculo na etiqueta.", "", m.F),
        ("O mesmo rabisco em azul do mar.", "v-azul", m.F),
        ("O círculo ganha raios e vira um sol desenhado em volta da etiqueta.", "", F3),
    ]),
    ("G", "pg", "Adesivos de verão", [
        ("Letra alta e estreita no meio, com emojis de praia soltos em volta.", "", m.G),
        ("A mesma letra em amarelo-sol sobre o tecido.", "v-solg", m.G),
        ("Frase alinhada à esquerda, com brilho, coração e laço.", "", G3),
    ]),
    ("H", "ph", "Bilhete e serifa", [
        ("Linha à mão pequena em cima e a palavra grande em serifa terracota.", "", m.H),
        ("Nas cores do mar: serifa azul-marinho no claro e creme no escuro.", "v-marh", m.H),
        ("Invertido: serifa pequena em cima e a palavra grande escrita à mão.", "", H3),
    ]),
    ("I", "pi", "Amarelo no tecido", [
        ("Frase amarela com contorno fino e estrelas-do-mar azuis.", "", m.I),
        ("Letra creme e estrelas-do-mar amarelas.", "v-creme", m.I),
        ("Frase amarela com concha e brilho do iPhone no lugar das estrelas-do-mar.", "", I3),
    ]),
    ("J", "pj", "Balãozinho de mensagem", [
        ("Como uma conversa de DM: a loja à direita, a cliente à esquerda, reação de hibisco.", "", m.J),
        ("Balão de fala amarelo-sol, com a pontinha apontando a peça.", "", m.J2),
        ("A conversa de DM nas cores do pôr do sol.", "v-poente", m.J),
    ]),
    ("K", "pk", "Escrito dentro", [
        ("Uma palavra por linha, letra grossa; a resposta vem em creme sobre a peça.", "", K),
        ("O mesmo, com a pergunta em azul do mar e a resposta em amarelo-sol.", "v-mark", K),
        ("Em letra minúscula, a última palavra em terracota, com concha e brilho.", "", K3),
    ]),
    ("L", "pl", "Palavra dourada", [
        ("Uma palavra à mão fica parada enquanto as tomadas trocam, com clarão de sol (cena 2).", "", L),
        ("A palavra em amarelo-sol, com um fio dourado embaixo.", "v-ouro", L),
        ("No alto da tela, em marrom, sobre a parede clara.", "v-cacau", L3),
    ]),
    ("M", "pm", "Faixas de maré", [
        ("Uma palavra por linha em faixas azuis, desalinhadas como ondas, com brilhos no fim.", "", M),
        ("As faixas em amarelo-sol, com letra marrom.", "v-solm", M),
        ("As faixas alternam azul do mar e amarelo-sol.", "v-alterna", M),
    ]),
]

CSS_EXTRA = """
@font-face { font-family:"Nunito"; src:url("assets/fontes/Nunito-VF.ttf"); font-weight:200 1000; }
@font-face { font-family:"Yellowtail"; src:url("assets/fontes/Yellowtail-Regular.ttf"); }
@font-face { font-family:"Courier Prime"; src:url("assets/fontes/CourierPrime-Bold.ttf"); font-weight:700; }

/* K: escrito dentro */
.k-col { position:absolute; margin:0; font:800 78px/1.02 "Nunito"; letter-spacing:-.01em; color:#3A1F0E; text-align:left; }
.k-col.claro { color:#FCFDF5; text-shadow:0 2px 10px rgba(0,0,0,.5), 0 0 2px rgba(0,0,0,.3); }
.k-ult { color:#B4532A; } .k-col.claro .k-ult { color:#F2C14E; }
.v-mark .k-col { color:#2F5D74; } .v-mark .k-col.claro { color:#F2C14E; }

/* L: palavra dourada */
.l-bloco { position:absolute; left:0; right:0; text-align:center; }
.l-palavra { margin:0; font:400 200px/1 "Yellowtail"; color:#FCFDF5; text-shadow:0 4px 16px rgba(0,0,0,.45), 0 0 3px rgba(0,0,0,.25); }
.l-linha { margin:14px 0 0; font:600 40px "Instrument Sans"; letter-spacing:.18em; text-transform:uppercase; color:#FCFDF5;
           text-shadow:0 2px 8px rgba(0,0,0,.55); }
.l-clarao { position:absolute; inset:0; mix-blend-mode:screen;
            background:radial-gradient(circle at 82% 14%, rgba(255,244,214,.97) 0, rgba(255,226,160,.7) 20%, rgba(255,214,140,.25) 42%, rgba(255,214,140,0) 62%); }
.v-ouro .l-palavra { color:#F2C14E; text-shadow:0 3px 10px rgba(58,31,14,.55); }
.v-ouro .l-palavra::after { content:""; display:block; width:300px; height:4px; margin:6px auto 0; border-radius:2px;
                            background:linear-gradient(90deg, #C9A132, #7A4E1C); }
.v-cacau .l-palavra { color:#3A1F0E; text-shadow:0 0 18px rgba(252,253,245,.6); }
.v-cacau .l-linha { color:#3A1F0E; text-shadow:0 0 12px rgba(252,253,245,.7); }

/* M: faixas de maré */
.m-faixas { position:absolute; width:800px; display:flex; flex-direction:column; align-items:center; gap:6px; }
.m-faixas span { display:block; padding:2px 20px 8px; font:700 74px/1 "Courier Prime"; background:#64A6C9; color:#17323F;
                 transform:translateX(var(--dx)); }
.v-solm .m-faixas span { background:#F2C14E; color:#3A1F0E; }
.v-alterna .m-faixas span:nth-child(even) { background:#F2C14E; color:#3A1F0E; }

/* variantes */
.v-italico .a-frase { font:italic 600 76px/1.1 "Fraunces"; font-variation-settings:"SOFT" 100, "WONK" 0; letter-spacing:-.01em; }
.v-mar .b-titulo { color:#17323F; } .v-mar .b-titulo em { color:#2F5D74; } .v-mar .b-nota.escura { color:#17323F; }
.v-mar svg path[stroke="#3A1F0E"] { stroke:#17323F; }
.v-poente .tag { background:#B4532A; color:#FCFDF5; } .v-poente .tag2 { background:#F2C14E; color:#3A1F0E; }
.v-cordao .c-grupo::before { content:""; position:absolute; left:50%; top:-150px; width:7px; height:170px; margin-left:-3px;
       border-radius:3px; background:linear-gradient(#C9A132, #7A4E1C); }
.v-mar-d .d-leg { -webkit-text-stroke-color:#17323F; } .v-mar-d .aceso { color:#64A6C9; }
.v-cheia .e-giga, .v-cheia .e-giga.claro { color:#F2C14E; -webkit-text-stroke:9px #3A1F0E; paint-order:stroke fill; filter:none; }
.v-serifa .e-giga { font:400 230px/1.05 "DM Serif Display"; letter-spacing:-.01em; color:#B4532A; -webkit-text-stroke:0; word-spacing:0; }
.v-serifa .e-giga.claro { color:#F2C14E; filter:drop-shadow(0 3px 10px rgba(0,0,0,.4)); }
.v-azul .f-mao:not(.claro) { color:#2F5D74; }
.v-azul svg [stroke="#3A1F0E"] { stroke:#2F5D74; } .v-azul svg [fill="#3A1F0E"] { fill:#2F5D74; }
.v-solg .g-frase:not(.escura) { color:#F2C14E; }
.g-frase.esq { text-align:left; left:110px; }
.v-marh .h-mao { color:#B4532A; } .v-marh .h-serif { color:#17323F; }
.v-marh .h-bloco.claro .h-mao { color:#F2C14E; } .v-marh .h-bloco.claro .h-serif { color:#FCFDF5; }
.h-serif.peq { font-size:84px; line-height:1.08; } .h-mao.gde { font-size:150px; line-height:1.02; }
.v-creme .i-frase { color:#FCFDF5; }
.v-creme svg polygon[fill="#64A6C9"] { fill:#F2C14E; } .v-creme svg polygon[stroke="#64A6C9"] { stroke:#F2C14E; }
.v-poente .j-dm { background:#B4532A; color:#FCFDF5; } .v-poente .j-dm.esq { background:#F2C14E; color:#3A1F0E; }

/* páginas do cardápio (1080 x 1080, no alto do quadro) */
.pagina { background:#FCFDF5; color:#3A1F0E; font-family:"Instrument Sans"; }
.pagina .area { position:absolute; left:0; top:0; width:1080px; height:1080px; background:#FCFDF5; }
.p-topo { position:absolute; left:40px; right:40px; top:40px; height:190px; display:flex; align-items:center; gap:34px; }
.p-num { font:700 156px/1 "Instrument Sans"; letter-spacing:-.04em; color:#3A1F0E; min-width:300px; }
.p-estilo { font:600 28px "Instrument Sans"; letter-spacing:.16em; text-transform:uppercase; color:#7A5A44; }
.p-nome { font:700 52px/1.05 "Instrument Sans"; letter-spacing:-.02em; margin:6px 0 10px; }
.p-desc { font:500 30px/1.25 "Instrument Sans"; color:#5E3416; }
.p-minis { position:absolute; left:15px; top:250px; display:flex; gap:15px; }
.p-mini { position:relative; width:340px; height:604px; border-radius:20px; overflow:hidden; box-shadow:0 8px 22px rgba(58,31,14,.18); }
.p-mini .tela { transform:scale(.314815); transform-origin:0 0; }
.p-mini .num { width:48px; height:48px; font-size:28px; line-height:48px; }
.p-rodape { position:absolute; left:40px; right:40px; top:900px; height:140px; border-top:2px solid rgba(58,31,14,.2);
            display:flex; align-items:center; justify-content:space-between; gap:30px; font:500 30px/1.3 "Instrument Sans"; color:#5E3416; }
.p-rodape .txt { max-width:700px; } .p-rodape .txt.aviso { color:#B4532A; font-weight:600; font-size:28px; }
.p-rodape .gostou { white-space:nowrap; font:600 32px "Instrument Sans"; }
.p-rodape b { font:700 60px "Instrument Sans"; color:#3A1F0E; letter-spacing:-.02em; margin-left:10px; }
.capa h1 { position:absolute; left:70px; right:70px; top:64px; font:700 70px/1.05 "Instrument Sans"; letter-spacing:-.03em; }
.capa h1 small { display:block; margin-top:12px; font:600 28px "Instrument Sans"; letter-spacing:.2em; text-transform:uppercase; color:#7A5A44; }
.capa .como { position:absolute; left:70px; right:70px; top:250px; font:600 42px/1.25 "Instrument Sans"; color:#3A1F0E;
              border-left:8px solid #A57D2C; padding-left:30px; }
.capa .lista { position:absolute; left:70px; right:70px; top:410px; display:grid; grid-template-columns:1fr 1fr; gap:22px 40px; }
.capa .lista div { font:500 36px/1.2 "Instrument Sans"; color:#5E3416; white-space:nowrap; }
.capa .lista b { display:inline-block; min-width:70px; font:700 40px "Instrument Sans"; color:#3A1F0E; }
.capa .pe { position:absolute; left:70px; right:70px; top:900px; font:400 27px/1.35 "Instrument Sans"; color:#7A5A44; }
"""


def pagina(num, nome, letra, desc, classe, cenas):
    minis = "".join(f'<div class="p-mini"><b class="num">{i+1}</b>{tela(classe, foto, miolo)}</div>'
                    for i, (foto, miolo) in enumerate(cenas))
    rodape = (f'<span class="txt aviso">{AVISO_M}</span>' if letra == "M"
              else '<span class="txt">Cenas 1, 2 e 3 de um mesmo Reels, com quadros reais do vídeo da embalagem.</span>')
    return (f'<div class="area"><div class="p-topo"><div class="p-num">{num}</div>'
            f'<div><div class="p-estilo">Estilo {num.split(".")[0]} · variante {num.split(".")[1]}</div>'
            f'<div class="p-nome">{nome}</div><div class="p-desc">{desc}</div></div></div>'
            f'<div class="p-minis">{minis}</div>'
            f'<div class="p-rodape">{rodape}<span class="gostou">Gostou? <b>{num}</b></span></div></div>')


def capa():
    itens = "".join(f'<div><b>{n}</b>{nome}</div>'
                    for n, (_, _, nome, _) in enumerate(ESTILOS, 1))
    return ('<div class="area capa"><h1>Cardápio de estilos dos Reels<small>Madame Solara</small></h1>'
            '<div class="como">Me diga os números de que gostou, por exemplo 2.1 e 5.3.</div>'
            f'<div class="lista">{itens}</div>'
            '<div class="pe">Cada estilo tem 3 variantes (por exemplo 3.1, 3.2 e 3.3). Cada página mostra 3 cenas de um mesmo Reels, com quadros reais do vídeo da embalagem.</div></div>')


def main():
    clips, t = [], 0
    for _, base, _, variantes in ESTILOS:
        for _, extra, cenas in variantes:
            for foto, miolo in cenas:
                clips.append(f'<div class="quadro clip" data-start="{t}" data-duration="1" data-track-index="{t}">{tela((base + " " + extra).strip(), foto, miolo)}</div>')
                t += 1
    clips.append(f'<div class="quadro pagina clip" data-start="{t}" data-duration="1" data-track-index="{t}">{capa()}</div>')
    t += 1
    for n, (letra, base, nome, variantes) in enumerate(ESTILOS, 1):
        for v, (desc, extra, cenas) in enumerate(variantes, 1):
            clips.append(f'<div class="quadro pagina clip" data-start="{t}" data-duration="1" data-track-index="{t}">'
                         f'{pagina(f"{n}.{v}", nome, letra, desc, (base + " " + extra).strip(), cenas)}</div>')
            t += 1
    html = f"""<!doctype html>
<!-- Gerado por trabalho/gerar-cardapio.py. Não edite à mão. -->
<html lang="pt-BR" data-resolution="portrait">
<head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script>
<style>{m.CSS}{CSS_EXTRA}</style></head>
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
