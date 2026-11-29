"""Story avisando (todo em minúsculas, a pedido da cliente) que a loja está aberta até um horário, no estilo do story de localização.

Uso: python gerar_story_aberta.py "12:00"
Gera stories/story-loja-aberta-<horário>.png (1080x1920, exportado em 2x).
"""
import os
import sys

import cairosvg

import gerar_card as base
from gerar_card import AZUL, CREME, MARROM, OURO, brilho, logo_bruto

AQUI = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920


def story(horario):
    base.W, base.H = W, H
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
         f'width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         '<defs>',
         f'<g id="logoBruto">{logo_bruto()}</g>',
         '<symbol id="logo" viewBox="68 108 129.5 116"><use href="#logoBruto"/></symbol>',
         '<symbol id="sol" viewBox="89 106 86 44"><use href="#logoBruto"/></symbol>',
         '<linearGradient id="ouro" x1="0" x2="1" y1="0" y2="0">'
         '<stop offset="0" stop-color="#8E651E"/><stop offset="0.5" stop-color="#C9A132"/>'
         '<stop offset="1" stop-color="#7A4E1C"/></linearGradient>',
         '</defs>',
         f'<rect width="{W}" height="{H}" fill="{CREME}"/>',
         base.faixa_de_sois(-34, False),
         base.faixa_de_sois(H - 42, True)]

    # logo
    lw = 250
    lh = lw * 116 / 129.5
    y0 = 300
    s.append(f'<use href="#logo" x="{(W-lw)/2:.1f}" y="{y0}" width="{lw}" height="{lh:.1f}"/>')

    # chamada
    y = y0 + lh + 150
    s.append(f'<text x="{W/2}" y="{y:.0f}" text-anchor="middle" font-family="Outfit" font-size="30" '
             f'letter-spacing="8" fill="{AZUL}">hoje a loja está</text>')
    y += 190
    s.append(f'<text x="{W/2}" y="{y:.0f}" text-anchor="middle" font-family="Italiana" font-size="210" '
             f'letter-spacing="10" fill="url(#ouro)">aberta</text>')
    y += 70
    s.append(brilho(W / 2, y, 10, OURO))
    s.append(f'<line x1="{W/2-170}" y1="{y}" x2="{W/2-28}" y2="{y}" stroke="{OURO}" stroke-width="1" opacity="0.6"/>')
    s.append(f'<line x1="{W/2+28}" y1="{y}" x2="{W/2+170}" y2="{y}" stroke="{OURO}" stroke-width="1" opacity="0.6"/>')
    y += 130
    s.append(f'<text x="{W/2}" y="{y:.0f}" text-anchor="middle" font-family="Italiana" font-size="104" '
             f'letter-spacing="6" fill="{MARROM}">até {horario}</text>')
    y += 110
    s.append(f'<text x="{W/2}" y="{y:.0f}" text-anchor="middle" font-family="Outfit" font-size="32" '
             f'fill="{MARROM}">dentro da loja Madame Dress</text>')

    # assinatura
    s.append(f'<text x="{W/2}" y="{H-205}" text-anchor="middle" font-family="Italiana" font-size="50" '
             f'letter-spacing="4" fill="url(#ouro)">você é o seu padrão!</text>')
    s.append("</svg>")
    return "\n".join(s), y


if __name__ == "__main__":
    horario = sys.argv[1] if len(sys.argv) > 1 else "12:00"
    svg, fim = story(horario)
    print("fim do conteúdo em y =", round(fim))
    pasta = os.path.join(AQUI, "stories"); os.makedirs(pasta, exist_ok=True)
    saida = os.path.join(pasta, "story-loja-aberta-" + horario.replace(":", "h"))
    open(saida + ".svg", "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=saida + ".png", scale=2)
    print(saida + ".png")
