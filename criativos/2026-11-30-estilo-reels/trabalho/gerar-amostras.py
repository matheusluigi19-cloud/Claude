"""Gera reels/index.html com as amostras dos caminhos de estilo dos Reels (A a I).

Cada caminho tem 3 cenas (quadros reais do vídeo da embalagem) e uma folha 1080x1920
que junta as 3 cenas com as fontes, as cores e os elementos.
Linha do tempo: 1 s por quadro, sem animação (é só para tirar as fotos).
  0..26  cenas (3 por caminho, de A a I, em ordem)
  27..35 folhas A a I
Uso (de dentro de trabalho/):  python gerar-amostras.py
Depois, de dentro de trabalho/reels/:
  npx --yes hyperframes@0.10.2 snapshot --at 0.5,1.5,...,35.5 -o ../../_previa/amostras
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
    "onda": '<img class="emo" src="assets/emoji/water-wave_1f30a.png" alt="">',
}

ARQ_EMO = {
    "brilho": "sparkles_2728", "coracao": "brown-heart_1f90e", "laco": "ribbon_1f380",
    "hibisco": "hibiscus_1f33a", "concha": "spiral-shell_1f41a", "estrela": "star_2b50",
    "coracao_branco": "white-heart_1f90d", "sol": "sun_2600-fe0f", "peixe": "tropical-fish_1f420",
    "onda": "water-wave_1f30a",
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


def _bezier(p0, c1, c2, p1, t):
    u = 1 - t
    return tuple(u**3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t**3 * d for a, b, c, d in zip(p0, c1, c2, p1))


def seta(p0, c1, c2, p1, cor, sombra=False, ondas=None, amp=17):
    """Seta em onda, feita à mão: curva de p0 a p1 que ondula como o mar, com ponta em p1."""
    pts = []
    n = 160
    if ondas is None:
        comp = sum(math.dist(_bezier(p0, c1, c2, p1, k / 40), _bezier(p0, c1, c2, p1, (k + 1) / 40)) for k in range(40))
        ondas = max(2, round(comp / 120))
    for k in range(n + 1):
        t = k / n
        x, y = _bezier(p0, c1, c2, p1, t)
        x2, y2 = _bezier(p0, c1, c2, p1, min(1, t + 0.01))
        x1, y1 = _bezier(p0, c1, c2, p1, max(0, t - 0.01))
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1
        off = amp * math.sin(2 * math.pi * ondas * t) * math.sin(math.pi * min(1, t * 1.15))
        pts.append((x - dy / L * off, y + dx / L * off))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    ang = math.atan2(p1[1] - c2[1], p1[0] - c2[0])
    cab = [(p1[0] + 38 * math.cos(ang + dd), p1[1] + 38 * math.sin(ang + dd)) for dd in (math.radians(150), math.radians(-150))]
    f = "filter:drop-shadow(0 2px 4px rgba(0,0,0,.5));" if sombra else ""
    return (f'<svg class="seta" viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px;{f}">'
            f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M{cab[0][0]:.0f} {cab[0][1]:.0f} L {p1[0]} {p1[1]} L {cab[1][0]:.0f} {cab[1][1]:.0f}" fill="none" stroke="{cor}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def sol_traco(cx, cy, r, cor, sombra=False, raios=12):
    """Solzinho desenhado em traço: círculo e raios."""
    f = "filter:drop-shadow(0 2px 4px rgba(0,0,0,.5));" if sombra else ""
    linhas = "".join(
        f'<path d="M{cx + r*1.35*math.cos(a):.1f} {cy + r*1.35*math.sin(a):.1f} L{cx + r*1.75*math.cos(a):.1f} {cy + r*1.75*math.sin(a):.1f}"/>'
        for a in (2 * math.pi * k / raios for k in range(raios)))
    return (f'<svg viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px;{f}">'
            f'<g fill="none" stroke="{cor}" stroke-width="7" stroke-linecap="round"><circle cx="{cx}" cy="{cy}" r="{r}"/>{linhas}</g></svg>')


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


def sublinhado(x0, x1, y, cor, amp=9, periodo=86):
    """Sublinhado em onda, como uma marola."""
    n = 60
    pts = [(x0 + (x1 - x0) * k / n, y + amp * math.sin(2 * math.pi * ((x1 - x0) * k / n) / periodo)) for k in range(n + 1)]
    d = "M" + " L".join(f"{x:.1f} {yy:.1f}" for x, yy in pts)
    return (f'<svg viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px">'
            f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def estrelas(lista, cor):
    """Brilhos de luz (estrela de 4 pontas, de lados curvos), cheios."""
    paths = "".join(f'<path d="M{x} {y-r} Q{x} {y} {x+r*0.8:.0f} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r*0.8:.0f} {y} Q{x} {y} {x} {y-r} Z" fill="{cor}"/>'
                    for x, y, r in lista)
    return f'<svg viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px">{paths}</svg>'


def raios_elipse(cx, cy, rx, ry, cor, sombra=False, raios=14):
    """Raios em volta de um círculo feito à mão: o círculo vira um sol."""
    f = "filter:drop-shadow(0 2px 4px rgba(0,0,0,.5));" if sombra else ""
    linhas = "".join(
        f'<path d="M{cx + rx*1.16*math.cos(a):.1f} {cy + ry*1.12*math.sin(a):.1f} L{cx + (rx*1.16+46)*math.cos(a):.1f} {cy + (ry*1.12+46)*math.sin(a):.1f}"/>'
        for a in (2 * math.pi * (k + 0.5) / raios for k in range(raios)))
    return (f'<svg viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px;{f}">'
            f'<g fill="none" stroke="{cor}" stroke-width="8" stroke-linecap="round">{linhas}</g></svg>')


# ---------- CAMINHO F: rabisco à mão (tudo escrito e desenhado à mão) ----------
F = [
    ("cena1", '<p class="f-mao" style="top:262px">você pediu uma peça...</p>'
              + sublinhado(330, 760, 372, "#3A1F0E") + estrelas([(240, 520, 34), (850, 470, 26), (885, 560, 16)], "#3A1F0E")),
    ("cena2", '<p class="f-mao" style="top:262px">tudo isso por uma peça só?</p>'
              + rabisco_circulo(730, 1290, 235, 190, "#FCFDF5", sombra=True)),
    ("cena3", rabisco_circulo(305, 965, 195, 265, "#FCFDF5", sombra=True)
              + '<p class="f-mao claro" style="top:1300px">sim, madame ♡</p>'),
]


def estrelas5(lista, cor="#64A6C9"):
    """Estrelas-do-mar cheias, de braços gordinhos e pontinhos: (x, y, raio, giro)."""
    out = []
    for x, y, r, g in lista:
        pts = []
        for k in range(10):
            a = math.radians(-90 + g + k * 36)
            rr = r if k % 2 == 0 else r * 0.46
            pts.append(f"{x + rr*math.cos(a):.1f},{y + rr*math.sin(a):.1f}")
        pts = " ".join(pts)
        out.append(f'<polygon points="{pts}" fill="#FCFDF5" stroke="#FCFDF5" stroke-width="{r*0.34+8:.1f}" stroke-linejoin="round"/>')
        out.append(f'<polygon points="{pts}" fill="{cor}" stroke="{cor}" stroke-width="{r*0.34:.1f}" stroke-linejoin="round"/>')
        for k in range(5):
            a = math.radians(-90 + g + k * 72)
            out.append(f'<circle cx="{x + r*0.55*math.cos(a):.1f}" cy="{y + r*0.55*math.sin(a):.1f}" r="{max(2.5, r*0.07):.1f}" fill="#FCFDF5" opacity=".85"/>')
        out.append(f'<circle cx="{x}" cy="{y}" r="{max(2.5, r*0.08):.1f}" fill="#FCFDF5" opacity=".85"/>')
    return ('<svg viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px;'
            'filter:drop-shadow(0 3px 5px rgba(0,0,0,.3))">' + "".join(out) + '</svg>')


# ---------- CAMINHO G: adesivos de verão (refs da Stephanie 1, 4 e 5) ----------
G = [
    ("cena1", '<p class="g-frase escura" style="top:285px">você pediu<br>uma peça.</p>'
              + adesivo("hibisco", 130, 262, 92, -12) + adesivo("laco", 830, 420, 84, 10) + adesivo("onda", 250, 470, 64, -6)),
    ("cena4", '<p class="g-frase" style="top:1010px">tudo isso por<br>uma peça só?</p>'
              + adesivo("concha", 150, 960, 86, -10) + adesivo("brilho", 830, 955, 66, 0) + adesivo("coracao_branco", 880, 1235, 70, 12)),
    ("cena3", '<p class="g-frase" style="top:1300px">sim, madame.</p>'
              + adesivo("sol", 120, 1215, 82, -8) + adesivo("hibisco", 880, 1410, 80, 10)),
]

# ---------- CAMINHO H: bilhete e serifa (ref da Stephanie 2) ----------
H = [
    ("cena1", '<div class="h-bloco" style="top:262px"><span class="h-mao">você pediu</span><span class="h-serif">uma peça.</span></div>'
              + adesivo("hibisco", 890, 330, 72, 10)),
    ("cena4", '<div class="h-bloco claro" style="top:950px"><span class="h-mao">tudo isso por</span><span class="h-serif">uma peça só?</span></div>'
              + adesivo("peixe", 150, 880, 76, -10)),
    ("cena3", '<div class="h-bloco" style="top:262px"><span class="h-mao">sim,</span><span class="h-serif">madame.</span></div>'
              + adesivo("concha", 760, 300, 74, 12)),
]

# ---------- CAMINHO I: amarelo no tecido (ref da Stephanie 3) ----------
I = [
    ("cena1", '<p class="i-frase" style="top:1110px">Você pediu<br>uma peça.</p>'
              + estrelas5([(170, 1100, 44, 10), (905, 1300, 36, -8), (872, 1078, 22, 20)])),
    ("cena4", '<p class="i-frase" style="top:1000px">Tudo isso por<br>uma peça só?</p>'
              + estrelas5([(150, 980, 42, -12), (915, 1225, 44, 14), (905, 958, 22, 0)])),
    ("cena3", '<p class="i-frase" style="top:1320px">Sim, madame.</p>'
              + estrelas5([(150, 1295, 40, 8), (905, 1455, 32, -10), (885, 1282, 20, 0)])),
]

# ---------- CAMINHO J: balãozinho de mensagem (pedido da Stephanie) ----------
def reacao(nome):
    return f'<span class="j-reacao"><img src="assets/emoji/{ARQ_EMO[nome]}.png" alt=""></span>'


J = [
    ("cena1", '<div class="j-dm" style="top:285px">Você pediu uma peça.</div>'),
    ("cena4", '<div class="j-dm esq" style="top:1000px">Tudo isso por<br>uma peça só? ' + EMO["brilho"] + '</div>'),
    ("cena3", '<div class="j-dm" style="top:285px">Sim, madame. ' + EMO["coracao"] + reacao("hibisco") + '</div>'),
]

# J2: o mesmo estilo, com balão de fala (mais leve), ponta apontando a peça
J2 = [
    ("cena1", '<div class="j-fala" style="top:262px;left:190px;--cauda:48%">Você pediu<br>uma peça.</div>'
              + adesivo("brilho", 790, 262, 64, 8)),
    ("cena4", '<div class="j-fala cima" style="top:860px;left:120px;--cauda:36%">Tudo isso por<br>uma peça só?</div>'
              + adesivo("concha", 830, 1060, 72, 10)),
    ("cena3", '<div class="j-fala" style="top:262px;left:300px;--cauda:30%">Sim, madame.</div>'
              + adesivo("sol", 200, 300, 70, -8)),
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
    ("J", "pj", J),
    ("J2", "pj", J2),
]


def tela(classe, foto, miolo):
    return f'<div class="tela {classe}" style="background-image:url(\'assets/fotos/{foto}.jpg\')">{miolo}</div>'


FOLHA_TOPO = {
    "A": '<div class="f-rotulo">Caminho A</div><div class="f-nome a-nome">Legenda nativa</div>'
         '<div class="f-desc">Como as lojas que viralizam: frase curta no meio da tela, letra do próprio Instagram, emoji do iPhone.</div>',
    "B": '<div class="f-rotulo">Caminho B</div><div class="f-nome b-nome">Editorial <em>quente</em></div>'
         '<div class="f-desc">Título grande, palavra em itálico e nota escrita à mão, com uma seta em onda apontando a peça.</div>',
    "C": '<div class="f-rotulo">Caminho C</div><div class="f-nome"><span class="tag">Etiquetas</span></div>'
         '<div class="f-desc">A frase vira uma etiqueta com um solzinho, como a etiqueta da Solara presa na peça. Emoji do iPhone como adesivo.</div>',
    "D": '<div class="f-rotulo">Caminho D</div><div class="f-nome d-nome">LEGENDA QUE <span class="aceso">ACENDE</span></div>'
         '<div class="f-desc">Frase grande em caixa alta com contorno; a palavra da vez acende em amarelo, como legenda de criadora.</div>',
    "E": '<div class="f-rotulo">Caminho E</div><div class="f-nome e-nome">GIGANTE</div>'
         '<div class="f-desc">Uma palavra enorme só no contorno, como capa de revista, e a frase pequena embaixo.</div>',
    "F": '<div class="f-rotulo">Caminho F</div><div class="f-nome fm-nome">rabisco à mão</div>'
         '<div class="f-desc">Tudo escrito e desenhado à mão: círculo em volta da etiqueta, sublinhado em onda, brilhos de luz.</div>',
    "G": '<div class="f-rotulo">Caminho G · das referências da Stephanie</div><div class="f-nome g-nome">adesivos de verão '
         + EMO["hibisco"] + '</div>'
         '<div class="f-desc">Frase no meio da tela em letra alta e estreita, sem fundo, e emojis pequenos soltos em volta, como adesivos.</div>',
    "H": '<div class="f-rotulo">Caminho H · das referências da Stephanie</div><div class="f-nome h-nome"><span class="h-mao">bilhete</span> <span class="h-serif">e serifa</span></div>'
         '<div class="f-desc">Duas vozes: uma linha escrita à mão em cima e a parte importante grande, numa serifa clássica e colorida.</div>',
    "I": '<div class="f-rotulo">Caminho I · das referências da Stephanie</div><div class="f-nome i-nome">Amarelo no tecido</div>'
         '<div class="f-desc">Frase toda em amarelo com contorno fino, por cima do tecido da peça, e estrelas-do-mar azuis em volta.</div>',
    "J": '<div class="f-rotulo">Caminho J · pedido da Stephanie · jeito 1</div><div class="f-nome"><span class="j-dm j-titulo">balãozinho de DM</span></div>'
         '<div class="f-desc">A frase vira uma conversa de DM: a loja fala à direita, a cliente à esquerda, com reação de hibisco.</div>',
    "J2": '<div class="f-rotulo">Caminho J · pedido da Stephanie · jeito 2</div><div class="f-nome"><span class="j-fala j-titulo">balão de fala</span></div>'
          '<div class="f-desc">Balão de fala amarelo-sol, mais leve, com a pontinha apontando a peça ou a etiqueta.</div>',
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
      <div class="k-linha"><span class="k-t">Elementos</span><span class="k-mini">título no alto, sobre a parede clara · nota à mão com seta em onda (como o mar) apontando a peça</span></div>
      <div class="k-regra">Título sobe devagar · a seta se desenha · a nota aparece depois</div>
    """,
    "C": """
      <div class="k-linha"><span class="k-t">Fonte</span><span style="font:600 50px 'Instrument Sans'">Instrument Sans</span></div>
      <div class="k-cores">
        <span><i style="background:#2F5D74"></i>Azul Fundo<br><small>etiqueta</small></span>
        <span><i style="background:#64A6C9"></i>Azul Solara<br><small>destaque</small></span>
        <span><i style="background:#17323F"></i>Marinho<br><small>letra no azul</small></span>
      </div>
      <div class="k-linha"><span class="k-t">Elementos</span><span class="k-emos">{brilho}{coracao}</span><span class="k-mini">etiqueta de canto arredondado com um solzinho no lugar do furo · emoji grande como adesivo</span></div>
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
      <div class="k-linha"><span class="k-t">Elementos</span><span class="k-mini">círculo feito à mão em volta da peça ou da etiqueta · sublinhado em onda · brilhos de luz de 4 pontas</span></div>
      <div class="k-regra">Os traços se desenham como caneta no papel · a frase aparece letra por letra</div>
    """,
    "G": """
      <div class="k-linha"><span class="k-t">Fonte</span><span style="font:500 68px 'Libre Caslon Condensed'">Libre Caslon Condensed</span></div>
      <div class="k-cores">
        <span><i style="background:#FCFDF5"></i>Creme<br><small>no tecido e na peça, com sombra suave</small></span>
        <span><i style="background:#3A1F0E"></i>Cacau<br><small>na parede clara</small></span>
      </div>
      <div class="k-linha"><span class="k-t">Elementos</span><span class="k-emos">{hibisco}{concha}{onda}{coracao_branco}{sol}{laco}</span><span class="k-mini">2 a 4 emojis pequenos soltos em volta da frase, um pouco tortos (só praia, mar, sol e delicados)</span></div>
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
        <span><i style="background:#64A6C9"></i>Azul Solara<br><small>estrelas-do-mar</small></span>
      </div>
      <div class="k-linha"><span class="k-t">Elementos</span><span class="k-mini">frase inteira em amarelo, de preferência sobre o tecido da peça · 2 ou 3 estrelas-do-mar azuis com pontinhos</span></div>
      <div class="k-regra">A frase aparece de uma vez, crescendo de leve · as estrelas-do-mar surgem uma a uma</div>
    """,
    "J": """
      <div class="k-linha"><span class="k-t">Fonte</span><span style="font:600 56px 'Instrument Sans'">Instrument Sans</span></div>
      <div class="k-cores">
        <span><i style="background:#2F5D74"></i>Azul Fundo<br><small>balão da loja</small></span>
        <span><i style="background:#64A6C9"></i>Azul Solara<br><small>balão da cliente</small></span>
        <span><i style="background:#FCFDF5"></i>Creme<br><small>bolinha da reação</small></span>
      </div>
      <div class="k-linha"><span class="k-t">Elementos</span><span class="k-emos">{brilho}{coracao}{hibisco}</span><span class="k-mini">balão de canto arredondado · emoji no fim da frase · reação pequena embaixo do balão</span></div>
      <div class="k-regra">O balão sobe e aparece como mensagem chegando · a reação surge depois, com um pulinho</div>
    """,
    "J2": """
      <div class="k-linha"><span class="k-t">Fonte</span><span style="font:700 56px 'Instrument Sans'">Instrument Sans</span></div>
      <div class="k-cores">
        <span><i style="background:#F2C14E"></i>Sol<br><small>balão</small></span>
        <span><i style="background:#3A1F0E"></i>Cacau<br><small>letra e contorno</small></span>
      </div>
      <div class="k-linha"><span class="k-t">Elementos</span><span class="k-emos">{brilho}{concha}{sol}</span><span class="k-mini">balão arredondado com pontinha virada para a peça · 1 emoji ao lado</span></div>
      <div class="k-regra">O balão cresce a partir da pontinha · a frase aparece junto</div>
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
@font-face { font-family:"Libre Caslon Condensed"; src:url("assets/fontes/LibreCaslonCondensed-VF.ttf"); font-weight:400 700; }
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
       color:#FCFDF5; background:#2F5D74; padding:28px 48px 30px 108px; border-radius:18px; transform:rotate(-2deg); }
.tag::before { content:""; position:absolute; left:34px; top:50%; width:54px; height:54px; margin-top:-27px;
       background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 52 52'%3E%3Cg fill='none' stroke='%23FCFDF5' stroke-width='4' stroke-linecap='round'%3E%3Ccircle cx='26' cy='26' r='9'/%3E%3Cpath d='M40.0 26.0L47.0 26.0'/%3E%3Cpath d='M35.9 35.9L40.8 40.8'/%3E%3Cpath d='M26.0 40.0L26.0 47.0'/%3E%3Cpath d='M16.1 35.9L11.2 40.8'/%3E%3Cpath d='M12.0 26.0L5.0 26.0'/%3E%3Cpath d='M16.1 16.1L11.2 11.2'/%3E%3Cpath d='M26.0 12.0L26.0 5.0'/%3E%3Cpath d='M35.9 16.1L40.8 11.2'/%3E%3C/g%3E%3C/svg%3E") center/contain no-repeat; }
.tag2 { background:#64A6C9; color:#17323F; transform:rotate(1.5deg); font-weight:700; }
.tag2::before { background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 52 52'%3E%3Cg fill='none' stroke='%2317323F' stroke-width='4' stroke-linecap='round'%3E%3Ccircle cx='26' cy='26' r='9'/%3E%3Cpath d='M40.0 26.0L47.0 26.0'/%3E%3Cpath d='M35.9 35.9L40.8 40.8'/%3E%3Cpath d='M26.0 40.0L26.0 47.0'/%3E%3Cpath d='M16.1 35.9L11.2 40.8'/%3E%3Cpath d='M12.0 26.0L5.0 26.0'/%3E%3Cpath d='M16.1 16.1L11.2 11.2'/%3E%3Cpath d='M26.0 12.0L26.0 5.0'/%3E%3Cpath d='M35.9 16.1L40.8 11.2'/%3E%3C/g%3E%3C/svg%3E"); }
.tag.cacau::before, .v-poente .tag2::before { background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 52 52'%3E%3Cg fill='none' stroke='%233A1F0E' stroke-width='4' stroke-linecap='round'%3E%3Ccircle cx='26' cy='26' r='9'/%3E%3Cpath d='M40.0 26.0L47.0 26.0'/%3E%3Cpath d='M35.9 35.9L40.8 40.8'/%3E%3Cpath d='M26.0 40.0L26.0 47.0'/%3E%3Cpath d='M16.1 35.9L11.2 40.8'/%3E%3Cpath d='M12.0 26.0L5.0 26.0'/%3E%3Cpath d='M16.1 16.1L11.2 11.2'/%3E%3Cpath d='M26.0 12.0L26.0 5.0'/%3E%3Cpath d='M35.9 16.1L40.8 11.2'/%3E%3C/g%3E%3C/svg%3E"); }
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
.g-frase { position:absolute; left:80px; right:80px; text-align:center; font:500 116px/1.0 "Libre Caslon Condensed"; letter-spacing:0; color:#FCFDF5;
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
.f-nome.g-nome { font:500 108px/1 "Libre Caslon Condensed"; white-space:nowrap; letter-spacing:0; }
.f-nome.g-nome .emo { height:.8em; vertical-align:-.05em; }
.f-nome.h-nome .h-mao { display:inline; font-size:96px; }
.f-nome.h-nome .h-serif { display:inline; font-size:112px; }
.f-nome.i-nome { font:600 92px/1.05 "Poppins"; color:#F2C14E; -webkit-text-stroke:7px #3A1F0E; paint-order:stroke fill; letter-spacing:-.01em; }


/* J: balãozinho de mensagem */
.j-dm { position:absolute; right:70px; max-width:800px; font:600 62px/1.18 "Instrument Sans"; letter-spacing:-.01em;
        color:#FCFDF5; background:#2F5D74; padding:30px 46px 34px; border-radius:58px 58px 16px 58px;
        box-shadow:0 10px 24px rgba(0,0,0,.2); }
.j-dm.esq { right:auto; left:70px; background:#64A6C9; color:#17323F; border-radius:58px 58px 58px 16px; }
.j-dm .emo { height:1em; }
.j-reacao { position:absolute; left:36px; bottom:-40px; width:76px; height:76px; border-radius:50%; background:#FCFDF5;
            display:flex; align-items:center; justify-content:center; box-shadow:0 4px 10px rgba(0,0,0,.2); }
.j-reacao img { width:50px; height:50px; }
.j-fala { position:absolute; font:700 64px/1.14 "Instrument Sans"; letter-spacing:-.01em; color:#3A1F0E; background:#F2C14E;
          border:5px solid #3A1F0E; border-radius:64px; padding:30px 52px 34px; text-align:center;
          box-shadow:0 10px 22px rgba(0,0,0,.18); }
.j-fala::after { content:""; position:absolute; left:var(--cauda, 50%); bottom:-27px; width:44px; height:44px; margin-left:-22px;
          background:#F2C14E; border-right:5px solid #3A1F0E; border-bottom:5px solid #3A1F0E; transform:rotate(45deg); }
.j-fala.cima::after { bottom:auto; top:-27px; border:none; border-left:5px solid #3A1F0E; border-top:5px solid #3A1F0E; }
.j-titulo { position:relative !important; display:inline-block; right:auto; top:auto; left:auto; font-size:84px; }
.j-fala.j-titulo { font-size:84px; padding:20px 50px 26px; }
.j-dm.j-titulo { padding:20px 50px 26px; }
.j-fala.j-titulo::after { left:22%; }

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


if __name__ == "__main__":
    main()
