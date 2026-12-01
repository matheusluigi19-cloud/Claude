"""Desenhos dos estilos aprovados dos Reels da Madame Solara (gera trechos de HTML/SVG para colar no index.html).

Tudo do tema da marca: onda, sol, brilho de luz, coração, concha, hibisco (regra da Stephanie, 2026-11-30).
Cada traço sai com pathLength="1" e a classe "traco", para se desenhar na tela com GSAP:
    tl.fromTo("#c2 .traco", {strokeDashoffset: 1}, {strokeDashoffset: 0, duration: .8, ease: "power2.inOut"}, 2.4)

Uso dentro de um script de montagem (ex.: trabalho/montar.py da peça):
    import sys; sys.path.insert(0, "ferramentas/reels"); import desenhos as d
    html = d.frase_curva([("você pediu", d.arco(540, 420, 760, 58))])

Ou na linha de comando, para ver um exemplo:  python ferramentas/reels/desenhos.py
Estilos e regras: ferramentas/reels/estilos.md.
"""
import math

_SVG = '<svg viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px;{f}"{extra}>'
_SOMBRA = "filter:drop-shadow(0 2px 4px rgba(0,0,0,.5));"
_TRACO = 'class="traco" pathLength="1" stroke-dasharray="1" fill="none" stroke-linecap="round" stroke-linejoin="round"'

EMOJI = {
    "brilho": "sparkles_2728", "coracao": "brown-heart_1f90e", "coracao_branco": "white-heart_1f90d",
    "laco": "ribbon_1f380", "hibisco": "hibiscus_1f33a", "concha": "spiral-shell_1f41a",
    "sol": "sun_2600-fe0f", "peixe": "tropical-fish_1f420", "onda": "water-wave_1f30a",
}


def adesivo(nome, x, y, tam, rot=0, ident=""):
    """Emoji do iPhone solto, como adesivo (x, y = canto de cima à esquerda; tam = largura em px)."""
    i = f' id="{ident}"' if ident else ""
    return (f'<img{i} class="adesivo" src="assets/emoji/{EMOJI[nome]}.png" alt="" '
            f'style="left:{x}px;top:{y}px;width:{tam}px;transform:rotate({rot}deg)">')


def _svg(conteudo, sombra=False, ident=""):
    extra = f' id="{ident}"' if ident else ""
    return _SVG.format(f=_SOMBRA if sombra else "", extra=extra) + conteudo + "</svg>"


def _bezier(p0, c1, c2, p1, t):
    u = 1 - t
    return tuple(u**3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t**3 * d for a, b, c, d in zip(p0, c1, c2, p1))


def seta_onda(p0, c1, c2, p1, cor, sombra=False, amp=17, ident=""):
    """Seta em onda, feita à mão (estilo 2.2): curva de p0 a p1 que ondula como o mar, com ponta em p1."""
    comp = sum(math.dist(_bezier(p0, c1, c2, p1, k / 40), _bezier(p0, c1, c2, p1, (k + 1) / 40)) for k in range(40))
    ondas, pts, n = max(2, round(comp / 120)), [], 160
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
    cab = [(p1[0] + 38 * math.cos(ang + a), p1[1] + 38 * math.sin(ang + a)) for a in (math.radians(150), math.radians(-150))]
    return _svg(f'<path {_TRACO} d="{d}" stroke="{cor}" stroke-width="7"/>'
                f'<path {_TRACO} d="M{cab[0][0]:.0f} {cab[0][1]:.0f} L{p1[0]} {p1[1]} L{cab[1][0]:.0f} {cab[1][1]:.0f}" stroke="{cor}" stroke-width="7"/>',
                sombra, ident)


def sublinhado_onda(x0, x1, y, cor, amp=9, periodo=86, sombra=False, ident=""):
    """Sublinhado em onda, como uma marola (estilo 6.2)."""
    n = 60
    pts = [(x0 + (x1 - x0) * k / n, y + amp * math.sin(2 * math.pi * ((x1 - x0) * k / n) / periodo)) for k in range(n + 1)]
    d = "M" + " L".join(f"{x:.1f} {yy:.1f}" for x, yy in pts)
    return _svg(f'<path {_TRACO} d="{d}" stroke="{cor}" stroke-width="7"/>', sombra, ident)


def rabisco_circulo(cx, cy, rx, ry, cor, sombra=False, ident=""):
    """Círculo feito à mão em volta de algo (estilo 6.2): não fecha certinho, como caneta."""
    d = (f"M{cx - rx*0.15:.0f} {cy - ry:.0f} "
         f"C {cx + rx*1.05:.0f} {cy - ry*1.05:.0f}, {cx + rx*1.1:.0f} {cy + ry*0.95:.0f}, {cx:.0f} {cy + ry:.0f} "
         f"C {cx - rx*1.1:.0f} {cy + ry*1.0:.0f}, {cx - rx*1.15:.0f} {cy - ry*0.9:.0f}, {cx + rx*0.25:.0f} {cy - ry*1.08:.0f}")
    return _svg(f'<path {_TRACO} d="{d}" stroke="{cor}" stroke-width="8"/>', sombra, ident)


def risco_mao(x0, x1, y, cor, subida=10, sombra=False, ident=""):
    """Risco feito à mão por cima de uma palavra (estilo 6.2): sobe de leve e ondula um pouco."""
    n = 30
    pts = [(x0 + (x1 - x0) * k / n, y - subida * k / n + 3 * math.sin(k * 0.9)) for k in range(n + 1)]
    d = "M" + " L".join(f"{x:.1f} {yy:.1f}" for x, yy in pts)
    return _svg(f'<path {_TRACO} d="{d}" stroke="{cor}" stroke-width="8"/>', sombra, ident)


def brilhos(lista, cor, sombra=False, ident=""):
    """Brilhos de luz (estrela de 4 pontas de lados curvos), cheios: lista de (x, y, raio)."""
    paths = "".join(f'<path class="brilho" d="M{x} {y-r} Q{x} {y} {x+r*0.8:.0f} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r*0.8:.0f} {y} Q{x} {y} {x} {y-r} Z" fill="{cor}"/>'
                    for x, y, r in lista)
    return _svg(paths, sombra, ident)


# ---------- frase curvada (estilos 7.4 e 7.6) ----------
def arco(cx, y, w, h):
    """Caminho em arco: h > 0 sobe no meio (7.4). Curva boa: h de 55 a 65 px por linha."""
    return f"M{cx - w / 2:.0f} {y} Q{cx} {y - 2 * h} {cx + w / 2:.0f} {y}"


def onda(cx, y, w, h):
    """Caminho em onda leve (7.6): sobe e desce uma vez. h de 30 a 40 px."""
    x0, x1 = cx - w / 2, cx + w / 2
    return f"M{x0:.0f} {y} C{x0 + w / 3:.0f} {y - 2 * h} {x0 + 2 * w / 3:.0f} {y + 2 * h} {x1:.0f} {y}"


_n = [0]


def frase_curva(linhas, escura=False, ident=""):
    """linhas: lista de (texto, caminho). Cada linha corre sobre o caminho, centralizada.
    y do caminho é a linha de base: com arco para cima, a 1ª linha precisa de base em 400 px ou mais
    (o meio da frase sobe ~h px e a letra tem ~90 px de altura; nada de texto nos 250 px de cima)."""
    defs, textos = "", ""
    for texto, d in linhas:
        _n[0] += 1
        pid = f"curva{_n[0]}"
        defs += f'<path id="{pid}" d="{d}" fill="none"/>'
        textos += (f'<text class="g-curva"><textPath href="#{pid}" startOffset="50%" text-anchor="middle">'
                   f'{texto}</textPath></text>')
    i = f' id="{ident}"' if ident else ""
    cls = "g-svg escura" if escura else "g-svg"
    return f'<svg{i} class="{cls}" viewBox="0 0 1080 1920" width="1080" height="1920"><defs>{defs}</defs>{textos}</svg>'


# ---------- faixas de maré (estilo 13.1) ----------
def faixas(palavras, top, cx=540, ident=""):
    """Uma palavra por faixa azul, desalinhadas como ondas. top = alto da 1ª faixa; cx = centro."""
    ondas = [-22, 16, -10, 24, -16, 8]
    spans = "".join(f'<span style="--dx:{ondas[k % len(ondas)]}px">{p}</span>' for k, p in enumerate(palavras))
    i = f' id="{ident}"' if ident else ""
    return f'<div{i} class="m-faixas" style="top:{top}px;left:{cx - 400}px">{spans}</div>'


if __name__ == "__main__":
    print(frase_curva([("você pediu", arco(540, 420, 760, 58)), ("uma peça.", arco(540, 536, 700, 58))]))
