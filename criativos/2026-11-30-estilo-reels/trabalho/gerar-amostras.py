"""Gera reels/index.html com as amostras dos 3 caminhos de estilo dos Reels.

Cada caminho tem 3 cenas (quadros reais do vídeo da embalagem) e uma folha 1080x1920
que junta as 3 cenas com as fontes, as cores e os elementos.
Linha do tempo: 1 s por quadro, sem animação (é só para tirar as fotos).
  0..2  cenas do caminho A   3..5  cenas do B   6..8  cenas do C
  9     folha A              10    folha B      11    folha C
Uso (de dentro de trabalho/):  python gerar-amostras.py
Depois, de dentro de trabalho/reels/:
  npx --yes hyperframes@0.10.2 snapshot --at 0.5,1.5,...,11.5 -o ../../_previa/amostras
"""
from pathlib import Path

AQUI = Path(__file__).parent

EMO = {
    "brilho": '<img class="emo" src="assets/emoji/sparkles_2728.png" alt="">',
    "coracao": '<img class="emo" src="assets/emoji/brown-heart_1f90e.png" alt="">',
    "laco": '<img class="emo" src="assets/emoji/ribbon_1f380.png" alt="">',
    "hibisco": '<img class="emo" src="assets/emoji/hibiscus_1f33a.png" alt="">',
    "concha": '<img class="emo" src="assets/emoji/spiral-shell_1f41a.png" alt="">',
    "estrela": '<img class="emo" src="assets/emoji/star_2b50.png" alt="">',
    "coracao_branco": '<img class="emo" src="assets/emoji/white-heart_1f90d.png" alt="">',
    "sol": '<img class="emo" src="assets/emoji/sun_2600-fe0f.png" alt="">',
    "peixe": '<img class="emo" src="assets/emoji/tropical-fish_1f420.png" alt="">',
}

ARQ_EMO = {
    "brilho": "sparkles_2728", "coracao": "brown-heart_1f90e", "laco": "ribbon_1f380",
    "hibisco": "hibiscus_1f33a", "concha": "spiral-shell_1f41a", "estrela": "star_2b50",
    "coracao_branco": "white-heart_1f90d", "sol": "sun_2600-fe0f", "peixe": "tropical-fish_1f420",
}


def adesivo(nome, x, y, tam, rot=0):
    """Emoji do iPhone solto na tela, como adesivo (x, y = canto de cima à esquerda)."""
    return (f'<img class="adesivo" src="assets/emoji/{ARQ_EMO[nome]}.png" alt="" '
            f'style="left:{x}px;top:{y}px;width:{tam}px;transform:rotate({rot}deg)">')

SETA_BAIXO = """<svg class="seta" viewBox="0 0 200 220" width="{w}" style="{st}">
  <path d="M40 10 C 150 30, 170 120, 110 200" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round"/>
  <path d="M86 178 L 110 202 L 132 172" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""

import math


def seta(p0, c1, c2, p1, cor, sombra=False):
    """Seta feita à mão: curva de p0 a p1 (pontos na tela de 1080x1920) e ponta em p1."""
    ang = math.atan2(p1[1] - c2[1], p1[0] - c2[0])
    pts = []
    for d in (math.radians(150), math.radians(-150)):
        pts.append((p1[0] + 38 * math.cos(ang + d), p1[1] + 38 * math.sin(ang + d)))
    f = "filter:drop-shadow(0 2px 4px rgba(0,0,0,.5));" if sombra else ""
    return (f'<svg class="seta" viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px;{f}">'
            f'<path d="M{p0[0]} {p0[1]} C {c1[0]} {c1[1]}, {c2[0]} {c2[1]}, {p1[0]} {p1[1]}" fill="none" stroke="{cor}" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M{pts[0][0]:.0f} {pts[0][1]:.0f} L {p1[0]} {p1[1]} L {pts[1][0]:.0f} {pts[1][1]:.0f}" fill="none" stroke="{cor}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>')


# ---------- CAMINHO A: legenda nativa ----------
A = [
    ("cena1", '<p class="a-frase escura" style="top:1290px">Você pediu<br>uma peça.</p>'),
    ("cena2", f'<p class="a-frase escura" style="top:1450px">Tudo isso por uma peça só? {EMO["brilho"]}</p>'),
    ("cena3", f'<p class="a-frase" style="top:1230px">Sim, madame. {EMO["coracao"]}</p>'),
]

# ---------- CAMINHO B: editorial (sans apertada + serifa itálica + nota à mão) ----------
B = [
    ("cena1", '<h2 class="b-titulo" style="top:262px">Você pediu<br><em>uma peça.</em></h2>'),
    ("cena2", '<h2 class="b-titulo" style="top:262px">Tudo isso por<br><em>uma peça só?</em></h2>'
              '<div class="b-nota escura" style="left:56px;top:470px;transform:rotate(-4deg)">ecobag,<br>saquinho<br>e etiqueta</div>'
              + seta((190, 705), (150, 960), (360, 1160), (570, 1185), "#3A1F0E")),
    ("cena3", '<h2 class="b-titulo" style="top:262px">Sim,<br><em>madame.</em></h2>'
              '<div class="b-nota" style="left:110px;top:1150px;transform:rotate(-5deg)">a etiqueta<br>da Solara</div>'
              + seta((330, 1135), (300, 1070), (330, 1020), (360, 975), "#FCFDF5", sombra=True)),
]

# ---------- CAMINHO C: etiquetas ----------
C = [
    ("cena1", '<div class="c-grupo" style="top:1130px"><span class="tag">Você pediu</span><span class="tag tag2">uma peça.</span></div>'),
    ("cena2", f'<div class="c-grupo" style="top:1180px"><span class="tag">Tudo isso por</span><span class="tag tag2">uma peça só?</span></div>'
              f'<div class="c-sticker" style="left:770px;top:1060px;transform:rotate(12deg)">{EMO["brilho"]}</div>'),
    ("cena3", f'<div class="c-grupo" style="top:1250px"><span class="tag tag2">Sim, madame.</span></div>'
              f'<div class="c-sticker" style="left:750px;top:1150px;transform:rotate(-10deg)">{EMO["coracao"]}</div>'),
]


# ---------- CAMINHO D: legenda que acende (palavra da vez em cor) ----------
D = [
    ("cena1", '<p class="d-leg" style="top:1250px">VOCÊ PEDIU<br>UMA <span class="aceso">PEÇA.</span></p>'),
    ("cena2", '<p class="d-leg" style="top:1330px">TUDO <span class="aceso">ISSO</span> POR<br>UMA PEÇA SÓ?</p>'),
    ("cena3", '<p class="d-leg" style="top:1250px">SIM, <span class="aceso">MADAME.</span></p>'),
]

# ---------- CAMINHO E: palavra gigante vazada + frase pequena ----------
E = [
    ("cena1", '<div class="e-giga" style="top:255px">1 PEÇA</div><p class="e-peq" style="top:540px">Você pediu uma peça.</p>'),
    ("cena2", '<div class="e-giga" style="top:255px">TUDO</div><p class="e-peq" style="top:540px">isso por uma peça só?</p>'),
    ("cena3", '<div class="e-giga claro" style="top:1220px">SIM,</div><p class="e-peq claro" style="top:1495px">madame. ' + EMO["coracao"] + '</p>'),
]


def rabisco_circulo(cx, cy, rx, ry, cor, sombra=False):
    f = "filter:drop-shadow(0 2px 4px rgba(0,0,0,.5));" if sombra else ""
    d = (f"M{cx - rx*0.15:.0f} {cy - ry:.0f} "
         f"C {cx + rx*1.05:.0f} {cy - ry*1.05:.0f}, {cx + rx*1.1:.0f} {cy + ry*0.95:.0f}, {cx:.0f} {cy + ry:.0f} "
         f"C {cx - rx*1.1:.0f} {cy + ry*1.0:.0f}, {cx - rx*1.15:.0f} {cy - ry*0.9:.0f}, {cx + rx*0.25:.0f} {cy - ry*1.08:.0f}")
    return (f'<svg viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px;{f}">'
            f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="8" stroke-linecap="round"/></svg>')


def sublinhado(x0, x1, y, cor):
    pts = " ".join(f"{'M' if i == 0 else 'L'}{x0 + i*(x1-x0)/12:.0f} {y + (10 if i % 2 else -6)}" for i in range(13))
    return (f'<svg viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px">'
            f'<path d="{pts}" fill="none" stroke="{cor}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def estrelas(lista, cor):
    paths = "".join(f'<path d="M{x} {y-r} L{x} {y+r} M{x-r} {y} L{x+r} {y}" stroke="{cor}" stroke-width="6" stroke-linecap="round"/>'
                    for x, y, r in lista)
    return f'<svg viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px">{paths}</svg>'


# ---------- CAMINHO F: rabisco à mão (tudo escrito e desenhado à mão) ----------
F = [
    ("cena1", '<p class="f-mao" style="top:262px">você pediu uma peça...</p>'
              + sublinhado(330, 760, 372, "#3A1F0E") + estrelas([(240, 520, 22), (850, 470, 16), (880, 560, 10)], "#3A1F0E")),
    ("cena2", '<p class="f-mao" style="top:262px">tudo isso por uma peça só?</p>'
              + rabisco_circulo(730, 1290, 235, 190, "#FCFDF5", sombra=True)),
    ("cena3", rabisco_circulo(305, 965, 195, 265, "#FCFDF5", sombra=True)
              + '<p class="f-mao claro" style="top:1300px">sim, madame ♡</p>'),
]


def estrelas5(lista, cor="#64A6C9"):
    """Estrelinhas cheias de 5 pontas: (x, y, raio, giro)."""
    out = []
    for x, y, r, g in lista:
        pts = []
        for k in range(10):
            a = math.radians(-90 + g + k * 36)
            rr = r if k % 2 == 0 else r * 0.45
            pts.append(f"{x + rr*math.cos(a):.1f},{y + rr*math.sin(a):.1f}")
        out.append(f'<polygon points="{" ".join(pts)}" fill="{cor}" stroke="#FCFDF5" stroke-width="4" stroke-linejoin="round"/>')
    return ('<svg viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px;'
            'filter:drop-shadow(0 3px 5px rgba(0,0,0,.3))">' + "".join(out) + '</svg>')


# ---------- CAMINHO G: adesivos de verão (refs da Stephanie 1, 4 e 5) ----------
G = [
    ("cena1", '<p class="g-frase escura" style="top:285px">você pediu<br>uma peça.</p>'
              + adesivo("hibisco", 205, 262, 92, -12) + adesivo("laco", 790, 420, 84, 10) + adesivo("estrela", 255, 470, 58, -6)),
    ("cena4", '<p class="g-frase" style="top:1010px">tudo isso por<br>uma peça só?</p>'
              + adesivo("concha", 150, 960, 86, -10) + adesivo("brilho", 830, 955, 66, 0) + adesivo("coracao_branco", 820, 1215, 74, 12)),
    ("cena3", '<p class="g-frase" style="top:1300px">sim, madame.</p>'
              + adesivo("sol", 170, 1220, 82, -8) + adesivo("hibisco", 830, 1400, 84, 10)),
]

# ---------- CAMINHO H: bilhete e serifa (ref da Stephanie 2) ----------
H = [
    ("cena1", '<div class="h-bloco" style="top:262px"><span class="h-mao">você pediu</span><span class="h-serif">uma peça.</span></div>'
              + adesivo("hibisco", 850, 420, 72, 10)),
    ("cena4", '<div class="h-bloco claro" style="top:950px"><span class="h-mao">tudo isso por</span><span class="h-serif">uma peça só?</span></div>'
              + adesivo("peixe", 150, 880, 76, -10)),
    ("cena3", '<div class="h-bloco claro" style="top:1250px"><span class="h-mao">sim,</span><span class="h-serif">madame.</span></div>'
              + adesivo("concha", 790, 1290, 74, 12)),
]

# ---------- CAMINHO I: amarelo no tecido (ref da Stephanie 3) ----------
I = [
    ("cena1", '<p class="i-frase" style="top:1110px">Você pediu<br>uma peça.</p>'
              + estrelas5([(175, 1105, 36, 10), (905, 1300, 28, -8), (870, 1085, 18, 20)])),
    ("cena4", '<p class="i-frase" style="top:1000px">Tudo isso por<br>uma peça só?</p>'
              + estrelas5([(160, 985, 34, -12), (915, 1215, 38, 14), (900, 965, 18, 0)])),
    ("cena3", '<p class="i-frase" style="top:1320px">Sim, madame.</p>'
              + estrelas5([(165, 1300, 32, 8), (905, 1450, 26, -10), (880, 1290, 16, 0)])),
]

CAMINHOS = [
    ("A", "pa", A),
    ("B", "pb", B),
    ("C", "pc", C),
    ("D", "pd", D),
    ("E", "pe", E),
    ("F", "pf", F),
    ("G", "pg", G),
    ("H", "ph", H),
    ("I", "pi", I),
]


def tela(classe, foto, miolo):
    return f'<div class="tela {classe}" style="background-image:url(\'assets/fotos/{foto}.jpg\')">{miolo}</div>'


FOLHA_TOPO = {
    "A": '<div class="f-rotulo">Caminho A</div><div class="f-nome a-nome">Legenda nativa</div>'
         '<div class="f-desc">Como as lojas que viralizam: frase curta no meio da tela, letra do próprio Instagram, emoji do iPhone.</div>',
    "B": '<div class="f-rotulo">Caminho B</div><div class="f-nome b-nome">Editorial <em>quente</em></div>'
         '<div class="f-desc">Como os carrosséis da pasta de TikToks salvos: título grande, palavra em itálico e nota escrita à mão.</div>',
    "C": '<div class="f-rotulo">Caminho C</div><div class="f-nome"><span class="tag">Etiquetas</span></div>'
         '<div class="f-desc">A frase vira uma etiqueta, igual à que vai presa na peça. Emoji do iPhone como adesivo.</div>',
    "D": '<div class="f-rotulo">Caminho D</div><div class="f-nome d-nome">LEGENDA QUE <span class="aceso">ACENDE</span></div>'
         '<div class="f-desc">Frase grande em caixa alta com contorno; a palavra da vez acende em amarelo, como legenda de criadora.</div>',
    "E": '<div class="f-rotulo">Caminho E</div><div class="f-nome e-nome">GIGANTE</div>'
         '<div class="f-desc">Uma palavra enorme só no contorno, como capa de revista, e a frase pequena embaixo.</div>',
    "F": '<div class="f-rotulo">Caminho F</div><div class="f-nome fm-nome">rabisco à mão</div>'
         '<div class="f-desc">Tudo escrito e desenhado à mão: círculo em volta da etiqueta, sublinhado, estrelinhas.</div>',
    "G": '<div class="f-rotulo">Caminho G · das referências da Stephanie</div><div class="f-nome g-nome">adesivos de verão '
         + EMO["hibisco"] + '</div>'
         '<div class="f-desc">Frase no meio da tela em letra alta e estreita, sem fundo, e emojis pequenos soltos em volta, como adesivos.</div>',
    "H": '<div class="f-rotulo">Caminho H · das referências da Stephanie</div><div class="f-nome h-nome"><span class="h-mao">bilhete</span> <span class="h-serif">e serifa</span></div>'
         '<div class="f-desc">Duas vozes: uma linha escrita à mão em cima e a parte importante grande, numa serifa clássica e colorida.</div>',
    "I": '<div class="f-rotulo">Caminho I · das referências da Stephanie</div><div class="f-nome i-nome">Amarelo no tecido</div>'
         '<div class="f-desc">Frase toda em amarelo com contorno fino, por cima do tecido da peça, e estrelinhas azuis em volta.</div>',
}

FOLHA_KIT = {
    "A": """
      <div class="k-linha"><span class="k-t">Fonte</span><span style="font:600 50px 'Instrument Sans'">Instrument Sans</span></div>
      <div class="k-cores">
        <span><i style="background:#FCFDF5"></i>Creme<br><small>com sombra curta</small></span>
        <span><i style="background:#5E3416"></i>Marrom<br><small>em fundo claro</small></span>
      </div>
      <div class="k-linha"><span class="k-t">Elementos</span><span class="k-emos">{brilho}{coracao}{laco}</span><span class="k-mini">1 a 3 emojis do iPhone, no fim da frase</span></div>
      <div class="k-regra">Texto entra palavra por palavra · fica no meio da tela · nada de cartão nem escurecido</div>
    """,
    "B": """
      <div class="k-linha"><span class="k-t">Fontes</span><span style="font:800 50px 'Inter Tight';letter-spacing:-.04em">Inter Tight</span><span style="font:italic 600 56px 'Fraunces';font-variation-settings:'SOFT' 100">Fraunces itálico</span><span style="font:600 54px 'Caveat'">Caveat</span></div>
      <div class="k-cores">
        <span><i style="background:#3A1F0E"></i>Cacau<br><small>título</small></span>
        <span><i style="background:#B4532A"></i>Terracota<br><small>palavra em itálico</small></span>
        <span><i style="background:#FCFDF5"></i>Creme<br><small>nota à mão</small></span>
      </div>
      <div class="k-linha"><span class="k-t">Elementos</span><span class="k-mini">título no alto, sobre a parede clara · nota à mão com seta apontando a peça</span></div>
      <div class="k-regra">Título sobe devagar · a seta se desenha · a nota aparece depois</div>
    """,
    "C": """
      <div class="k-linha"><span class="k-t">Fonte</span><span style="font:600 50px 'Instrument Sans'">Instrument Sans</span></div>
      <div class="k-cores">
        <span><i style="background:#2F5D74"></i>Azul Fundo<br><small>etiqueta</small></span>
        <span><i style="background:#64A6C9"></i>Azul Solara<br><small>destaque</small></span>
        <span><i style="background:#17323F"></i>Marinho<br><small>letra no azul</small></span>
      </div>
      <div class="k-linha"><span class="k-t">Elementos</span><span class="k-emos">{brilho}{coracao}</span><span class="k-mini">etiqueta com furinho, como a que vai presa na peça · emoji grande como adesivo</span></div>
      <div class="k-regra">Etiqueta entra pendurada, com um balanço leve · uma etiqueta por ideia</div>
    """,
    "D": """
      <div class="k-linha"><span class="k-t">Fonte</span><span style="font:900 50px 'Inter Tight';letter-spacing:-.02em">INTER TIGHT 900</span></div>
      <div class="k-cores">
        <span><i style="background:#FCFDF5"></i>Creme<br><small>letra</small></span>
        <span><i style="background:#3A1F0E"></i>Cacau<br><small>contorno</small></span>
        <span><i style="background:#F2C14E"></i>Sol<br><small>palavra da vez</small></span>
      </div>
      <div class="k-linha"><span class="k-t">Elementos</span><span class="k-mini">contorno grosso na letra (lê em qualquer fundo) · palavra da vez em amarelo</span></div>
      <div class="k-regra">As palavras acendem uma a uma, no ritmo da fala · ótimo para vídeo com narração</div>
    """,
    "E": """
      <div class="k-linha"><span class="k-t">Fontes</span><span style="font:900 50px 'Inter Tight'">INTER TIGHT</span><span style="font:600 46px 'Instrument Sans'">Instrument Sans</span></div>
      <div class="k-cores">
        <span><i style="background:#3A1F0E"></i>Cacau<br><small>contorno no claro</small></span>
        <span><i style="background:#FCFDF5"></i>Creme<br><small>contorno no escuro</small></span>
      </div>
      <div class="k-linha"><span class="k-t">Elementos</span><span class="k-mini">palavra gigante só no contorno, de ponta a ponta · frase pequena logo abaixo</span></div>
      <div class="k-regra">O contorno da palavra gigante corre e se fecha · a frase pequena aparece depois</div>
    """,
    "F": """
      <div class="k-linha"><span class="k-t">Fonte</span><span style="font:700 60px 'Caveat'">Caveat</span></div>
      <div class="k-cores">
        <span><i style="background:#3A1F0E"></i>Cacau<br><small>no claro</small></span>
        <span><i style="background:#FCFDF5"></i>Creme<br><small>no escuro, com sombra</small></span>
      </div>
      <div class="k-linha"><span class="k-t">Elementos</span><span class="k-mini">círculo feito à mão em volta da peça ou da etiqueta · sublinhado tremidinho · estrelinhas</span></div>
      <div class="k-regra">Os traços se desenham como caneta no papel · a frase aparece letra por letra</div>
    """,
    "G": """
      <div class="k-linha"><span class="k-t">Fonte</span><span style="font:500 64px 'Roboto Serif';font-variation-settings:'wdth' 50,'opsz' 40">Roboto Serif estreita</span></div>
      <div class="k-cores">
        <span><i style="background:#FCFDF5"></i>Creme<br><small>no tecido e na peça, com sombra suave</small></span>
        <span><i style="background:#3A1F0E"></i>Cacau<br><small>na parede clara</small></span>
      </div>
      <div class="k-linha"><span class="k-t">Elementos</span><span class="k-emos">{hibisco}{concha}{estrela}{coracao_branco}{sol}{laco}</span><span class="k-mini">2 a 4 emojis pequenos soltos em volta da frase, um pouco tortos</span></div>
      <div class="k-regra">A frase entra inteira, subindo de leve · os adesivos aparecem um a um, com um pulinho</div>
    """,
    "H": """
      <div class="k-linha"><span class="k-t">Fontes</span><span style="font:700 62px 'Dancing Script'">Dancing Script</span><span style="font:400 62px 'DM Serif Display'">DM Serif Display</span></div>
      <div class="k-cores">
        <span><i style="background:#B4532A"></i>Terracota<br><small>serifa no claro</small></span>
        <span><i style="background:#F2C14E"></i>Sol<br><small>serifa no escuro</small></span>
        <span><i style="background:#3A1F0E"></i>Cacau<br><small>à mão no claro</small></span>
      </div>
      <div class="k-linha"><span class="k-t">Elementos</span><span class="k-emos">{hibisco}{peixe}{concha}</span><span class="k-mini">linha à mão pequena em cima, palavra importante grande embaixo · 1 emoji só</span></div>
      <div class="k-regra">A linha à mão se escreve da esquerda para a direita · a serifa aparece logo depois</div>
    """,
    "I": """
      <div class="k-linha"><span class="k-t">Fonte</span><span style="font:600 56px 'Poppins'">Poppins SemiBold</span></div>
      <div class="k-cores">
        <span><i style="background:#F2C14E"></i>Sol<br><small>letra</small></span>
        <span><i style="background:#3A1F0E"></i>Cacau<br><small>contorno fino</small></span>
        <span><i style="background:#64A6C9"></i>Azul Solara<br><small>estrelinhas</small></span>
      </div>
      <div class="k-linha"><span class="k-t">Elementos</span><span class="k-mini">frase inteira em amarelo, de preferência sobre o tecido da peça · 2 ou 3 estrelinhas azuis cheias</span></div>
      <div class="k-regra">A frase aparece de uma vez, crescendo de leve · as estrelinhas surgem uma a uma</div>
    """,
}


def folha(letra, classe, cenas):
    minis = "".join(
        f'<div class="mini"><b class="num">{i+1}</b>{tela(classe, foto, miolo)}</div>'
        for i, (foto, miolo) in enumerate(cenas)
    )
    kit = FOLHA_KIT[letra].format(**EMO) + (
        '<div class="k-regra"><b>Cortes e enquadramento (em todos):</b> câmera parada, peça no centro e na mesma escala; '
        'corte só quando a mão sai do quadro, sem escurecer a tela.</div>')
    return (f'<div class="topo">{FOLHA_TOPO[letra]}</div>'
            f'<div class="minis">{minis}</div>'
            f'<div class="kit">{kit}</div>')


CSS = """
@font-face { font-family:"Instrument Sans"; src:url("assets/fontes/InstrumentSans-VF.ttf"); font-weight:400 700; }
@font-face { font-family:"Inter Tight"; src:url("assets/fontes/InterTight-VF.ttf"); font-weight:100 900; }
@font-face { font-family:"Instrument Serif"; src:url("assets/fontes/InstrumentSerif-Italic.ttf"); font-style:italic; }
@font-face { font-family:"Instrument Serif"; src:url("assets/fontes/InstrumentSerif-Regular.ttf"); font-style:normal; }
@font-face { font-family:"Fraunces"; src:url("assets/fontes/Fraunces-Italic-VF.ttf"); font-style:italic; font-weight:100 900; }
@font-face { font-family:"Caveat"; src:url("assets/fontes/Caveat-VF.ttf"); font-weight:400 700; }
@font-face { font-family:"Roboto Serif"; src:url("assets/fontes/RobotoSerif-VF.ttf"); font-weight:100 900; }
@font-face { font-family:"Dancing Script"; src:url("assets/fontes/DancingScript-VF.ttf"); font-weight:400 700; }
@font-face { font-family:"DM Serif Display"; src:url("assets/fontes/DMSerifDisplay-Regular.ttf"); }
@font-face { font-family:"Poppins"; src:url("assets/fontes/Poppins-SemiBold.ttf"); font-weight:600; }
* { margin:0; padding:0; box-sizing:border-box; }
html, body { width:1080px; height:1920px; overflow:hidden; background:#FCFDF5; }
#root { position:relative; width:100%; height:100%; }
.quadro { position:absolute; inset:0; }
.tela { position:absolute; left:0; top:0; width:1080px; height:1920px; background:#ddd center/cover no-repeat; overflow:hidden; }
.emo { height:1.05em; width:auto; vertical-align:-0.16em; }

/* A: legenda nativa */
.a-frase { position:absolute; left:90px; right:90px; text-align:center; font:600 64px/1.16 "Instrument Sans";
           color:#FCFDF5; text-shadow:0 2px 6px rgba(0,0,0,.55), 0 0 2px rgba(0,0,0,.3); letter-spacing:-.005em; }
.a-frase.escura { color:#5E3416; text-shadow:0 0 18px rgba(252,253,245,.55); }

/* B: editorial */
.b-titulo { position:absolute; left:60px; right:60px; text-align:center; font:800 122px/.92 "Inter Tight";
            letter-spacing:-.05em; color:#3A1F0E; }
.b-titulo em { font:italic 600 128px/.95 "Fraunces"; font-variation-settings:"SOFT" 100, "WONK" 0; letter-spacing:-.03em; color:#B4532A; }
.b-nota { position:absolute; font:700 76px/.95 "Caveat"; color:#FCFDF5; text-shadow:0 2px 5px rgba(0,0,0,.55); }
.b-nota.escura { color:#3A1F0E; text-shadow:none; }

/* C: etiquetas */
.c-grupo { filter:drop-shadow(0 10px 18px rgba(0,0,0,.25)); position:absolute; left:0; right:0; display:flex; flex-direction:column; align-items:center; gap:18px; }
.tag { position:relative; display:inline-block; font:600 66px/1 "Instrument Sans"; letter-spacing:-.01em;
       color:#FCFDF5; background:#2F5D74; padding:28px 48px 30px 92px;
       clip-path:polygon(40px 0, 100% 0, 100% 100%, 40px 100%, 0 50%); transform:rotate(-2deg); }
.tag::before { content:""; position:absolute; left:40px; top:50%; width:24px; height:24px; margin-top:-12px;
       border-radius:50%; background:#FCFDF5; box-shadow:inset 0 2px 3px rgba(0,0,0,.35); }
.tag2 { background:#64A6C9; color:#17323F; transform:rotate(1.5deg); font-weight:700; }
.tag2::before { background:#FCFDF5; }
.c-sticker { position:absolute; font-size:150px; filter:drop-shadow(0 8px 14px rgba(0,0,0,.25)); }


/* D: legenda que acende */
.d-leg { position:absolute; left:50px; right:50px; text-align:center; font:900 92px/1.02 "Inter Tight"; letter-spacing:-.02em;
         color:#FCFDF5; -webkit-text-stroke:14px #3A1F0E; paint-order:stroke fill; }
.aceso { color:#F2C14E; }
/* E: palavra gigante vazada */
.e-giga { position:absolute; left:0; right:0; text-align:center; font:900 270px/1 "Inter Tight"; letter-spacing:-.04em;
          color:transparent; -webkit-text-stroke:9px #3A1F0E; white-space:nowrap; word-spacing:.18em; }
.e-giga.claro { -webkit-text-stroke-color:#FCFDF5; filter:drop-shadow(0 2px 4px rgba(0,0,0,.45)); }
.e-peq { position:absolute; left:80px; right:80px; text-align:center; font:600 58px/1.1 "Instrument Sans"; color:#3A1F0E; }
.e-peq.claro { color:#FCFDF5; text-shadow:0 2px 6px rgba(0,0,0,.55); }
/* F: rabisco à mão */
.f-mao { position:absolute; left:60px; right:60px; text-align:center; font:700 96px/1 "Caveat"; color:#3A1F0E; }
.f-mao.claro { color:#FCFDF5; text-shadow:0 2px 6px rgba(0,0,0,.55); }
.f-nome.d-nome { font:900 74px/1.05 "Inter Tight"; color:#FCFDF5; -webkit-text-stroke:10px #3A1F0E; paint-order:stroke fill; letter-spacing:-.02em; }
.f-nome.e-nome { font:900 150px/1 "Inter Tight"; color:transparent; -webkit-text-stroke:4px #3A1F0E; letter-spacing:-.04em; }
.f-nome.fm-nome { font:700 124px/1 "Caveat"; letter-spacing:0; }


.adesivo { position:absolute; height:auto; filter:drop-shadow(0 3px 5px rgba(0,0,0,.25)); }
/* G: adesivos de verão */
.g-frase { position:absolute; left:80px; right:80px; text-align:center; font:500 104px/1.0 "Roboto Serif";
           font-variation-settings:"wdth" 50, "opsz" 40; letter-spacing:-.01em; color:#FCFDF5;
           text-shadow:0 2px 12px rgba(0,0,0,.45), 0 1px 3px rgba(0,0,0,.4); }
.g-frase.escura { color:#3A1F0E; text-shadow:none; }
/* H: bilhete e serifa */
.h-bloco { position:absolute; left:50px; right:50px; text-align:center; }
.h-mao { display:block; font:700 96px/1.05 "Dancing Script"; color:#3A1F0E; }
.h-serif { display:block; font:400 150px/.98 "DM Serif Display"; color:#B4532A; letter-spacing:-.01em; }
.h-bloco.claro .h-mao { color:#FCFDF5; text-shadow:0 2px 8px rgba(0,0,0,.5); }
.h-bloco.claro .h-serif { color:#F2C14E; text-shadow:0 3px 12px rgba(0,0,0,.4); }
/* I: amarelo no tecido */
.i-frase { position:absolute; left:70px; right:70px; text-align:center; font:600 90px/1.12 "Poppins"; letter-spacing:-.01em;
           color:#F2C14E; -webkit-text-stroke:7px #3A1F0E; paint-order:stroke fill; filter:drop-shadow(0 3px 6px rgba(0,0,0,.35)); }
.f-nome.g-nome { font:500 120px/1 "Roboto Serif"; font-variation-settings:"wdth" 50, "opsz" 40; letter-spacing:-.01em; }
.f-nome.g-nome .emo { height:.8em; vertical-align:-.05em; }
.f-nome.h-nome .h-mao { display:inline; font-size:96px; }
.f-nome.h-nome .h-serif { display:inline; font-size:112px; }
.f-nome.i-nome { font:600 92px/1.05 "Poppins"; color:#F2C14E; -webkit-text-stroke:7px #3A1F0E; paint-order:stroke fill; letter-spacing:-.01em; }

/* folhas */
.folha { background:#FCFDF5; color:#3A1F0E; font-family:"Instrument Sans"; padding:100px 50px 0; }
.folha.fb { background:#F4ECE1; }
.topo { height:320px; }
.f-rotulo { font:600 30px "Instrument Sans"; letter-spacing:.2em; text-transform:uppercase; color:#7A5A44; }
.f-nome { font:600 104px/1.05 "Instrument Sans"; letter-spacing:-.02em; margin:14px 0 16px; }
.b-nome { font:800 104px/1.05 "Inter Tight"; letter-spacing:-.05em; }
.b-nome em { font:italic 600 112px "Fraunces"; font-variation-settings:"SOFT" 100, "WONK" 0; color:#B4532A; letter-spacing:-.03em; }
.f-nome .tag { font-size:76px; transform:rotate(-2deg); } .f-nome { filter:drop-shadow(0 8px 14px rgba(0,0,0,.15)); }
.f-desc { font:500 34px/1.3 "Instrument Sans"; color:#5E3416; max-width:940px; }
.minis { display:flex; gap:14px; justify-content:center; margin-top:30px; }
.mini { position:relative; width:324px; height:576px; border-radius:18px; overflow:hidden; box-shadow:0 8px 24px rgba(58,31,14,.18); }
.mini .tela { transform:scale(.3); transform-origin:0 0; }
.num { position:absolute; z-index:5; left:12px; top:12px; width:54px; height:54px; border-radius:50%; background:#3A1F0E;
       color:#FCFDF5; font:700 32px/54px "Instrument Sans"; text-align:center; }
.kit { margin-top:50px; display:flex; flex-direction:column; gap:30px; }
.k-linha { display:flex; align-items:baseline; gap:30px; flex-wrap:wrap; }
.k-t { font:600 26px "Instrument Sans"; letter-spacing:.2em; text-transform:uppercase; color:#7A5A44; width:100%; }
.k-cores { display:flex; gap:40px; }
.k-cores span { display:flex; flex-direction:column; align-items:flex-start; gap:6px; font:600 30px/1.15 "Instrument Sans"; padding-left:86px; position:relative; min-height:70px; justify-content:center; }
.k-cores small { font-weight:400; font-size:24px; color:#7A5A44; }
.k-cores i { position:absolute; left:0; top:0; width:70px; height:70px; border-radius:50%; border:2px solid rgba(58,31,14,.25); }
.k-cores br { display:none; }
.k-emos .emo { height:72px; margin-right:12px; vertical-align:middle; }
.k-mini { font:400 30px/1.3 "Instrument Sans"; color:#5E3416; }
.k-regra { font:500 30px/1.35 "Instrument Sans"; color:#3A1F0E; border-top:2px solid rgba(58,31,14,.2); padding-top:26px; }
"""


def main():
    clips = []
    t = 0
    for letra, classe, cenas in CAMINHOS:
        for foto, miolo in cenas:
            clips.append(f'<div class="quadro clip" data-start="{t}" data-duration="1" data-track-index="{t}">{tela(classe, foto, miolo)}</div>')
            t += 1
    for letra, classe, cenas in CAMINHOS:
        extra = " fb" if letra == "B" else ""
        clips.append(f'<div class="quadro folha{extra} clip" data-start="{t}" data-duration="1" data-track-index="{t}">{folha(letra, classe, cenas)}</div>')
        t += 1
    html = f"""<!doctype html>
<!-- Gerado por trabalho/gerar-amostras.py. Não edite à mão. -->
<html lang="pt-BR" data-resolution="portrait">
<head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script>
<style>{CSS}</style></head>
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


main()
