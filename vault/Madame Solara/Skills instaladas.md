---
tipo: referencia
data: 2026-11-28
tags: [skills, criativos]
---

# Skills instaladas

Todas ficam em `.claude/skills` dentro do repositório, então funcionam tanto no PC quanto nas conversas na nuvem. Pesquisa que levou a essa escolha: [[Ferramentas para criativos]].

## Marketing e texto (marketingskills, Corey Haines, MIT)
| Skill | Quando usar |
|---|---|
| `product-marketing` | Primeiro de tudo: cria `.agents/product-marketing.md`, o contexto da marca que as outras skills leem |
| `social` | Post, carrossel, roteiro de Reels, calendário |
| `ad-creative` | Texto e variações de anúncio para Meta, ângulos novos quando um criativo cansa |
| `copywriting` | Texto de página, banner, descrição de coleção |
| `marketing-psychology` | Conferir se um argumento de venda é honesto e funciona |
| `launch` | Lançamento de coleção |
| `influencer-marketing` | Parceria com criadoras, briefing, direito de uso |
| `image` | Escolher entre gerar, desenhar ou fotografar, e escrever o prompt |
| `video` | Escolher o jeito de fazer um vídeo |

## Geração com Magnific (Magnific AI, MIT)
Só funcionam depois de conectar o Magnific (plano pago). Endereço do conector: `https://mcp.magnific.com/mcp`.
| Skill | Quando usar |
|---|---|
| `magnific-essentials` | Regras de toda geração: custo antes, rascunho barato, versão final depois |
| `product-imagery` | Foto de peça: recorte, fundo novo, cena de praia mantendo a peça |
| `ad-campaign` | Post, story e banner de campanha em todos os formatos |
| `video-ad` | Reels e anúncio em vídeo a partir da foto da peça |
| `precise-image-edits` | Mudar só um detalhe numa imagem aprovada |
| `consistent-characters` | Mesma modelo em várias peças da campanha |
| `video-finishing` | Upscale, cor e reenquadramento de vídeo pronto |

## Vídeo por código (Remotion)
`remotion-best-practices`, `remotion-create`, `remotion-render`, `remotion-captions`. Reels com texto animado, legendas e fotos reais, renderizados sem gastar crédito. A licença do Remotion é gratuita para pessoas físicas e empresas pequenas; conferir os termos em remotion.dev antes de crescer o time.

## Peças estáticas (Anthropic)
`canvas-design`: pôster, card e peça tipográfica em PNG ou PDF.

## Já existiam no projeto
`impeccable`, `design-taste-frontend`, `frontend-design`, `emil-design-eng` (site e interface), `brandkit` (pranchas de identidade), `find-skills` (achar skills novas).

## Ainda falta criar (próprias da marca)
- Prompt de imagem da Solara com trava de fidelidade da peça.
- Roteiro e prompt de Reels.
- Solara Intel: resumo diário de moda praia e concorrentes.
