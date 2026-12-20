---
tipo: referencia
data: 2026-11-28
tags: [skills, criativos]
---

# Skills instaladas

Todas ficam em `.claude/skills` dentro do repositório, então funcionam tanto no PC quanto nas conversas na nuvem. Pesquisa que levou a essa escolha: [[Ferramentas para criativos]].

## Skills da Madame Solara (próprias, criadas em 2026-11-30)
São as principais: já carregam a marca, o tom, os formatos e o fluxo de prévia antes do final. Todas usam o kit em `ferramentas/` e passam pelo `ferramentas/checklist-marca.md`.

| Skill | Quando usar | Como faz |
|---|---|---|
| `chefe` | "chefe", "modo chefe", delegar, várias peças de uma vez | Conversa onde se pede tudo: abre uma conversa por peça no modelo certo, leva prévia e perguntas, entrega só o resultado e limpa a própria conversa no fim |
| `campanha-solara` | Ideia solta, campanha, semana de posts | Perguntas uma a uma → 2 ou 3 direções → plano de uma página salvo em `Campanhas/` |
| `story-solara` | Story de imagem, aviso, capa de destaque | 3 opções de visual em HTML → prévia → PNG 1080×1920 |
| `carrossel-solara` | Carrossel ou post de feed | Roteiro (capa, o ponto, resposta, chamada) → arte → PNGs 1080×1350 + legenda |
| `reels-solara` | Reels, vídeo, story em vídeo | Roteiro em tabela → hyperframes → quadros de prévia → MP4 1080×1920 + capa + legenda |
| `anuncio-solara` | Anúncio, impulsionar, "em todos os tamanhos" | 3 a 5 variações de texto + arte em 9:16, 4:5 e 1:1 |
| `legenda-solara` | Legenda, hashtags, bio, DM, revisão de texto | Voz da marca + lista do que não escrever (regras da marca e cara de IA) |
| `referencias-solara` | "Pesquisa referências", "o que está viralizando", "vídeos virais do TikTok", "Shorts de moda", "analisa esse perfil", trend, referência para o Reels | Acha vídeos virais de moda praia e lojas pequenas no Instagram, no TikTok e no YouTube Shorts pelo navegador embutido, sem login (páginas "Popular" e `/discover/`, busca de Shorts, áudios, perfis-semente), mede views × seguidores ou inscritos, faz folha de quadros e ficha de cada um, e fecha com a "Receita para a Solara". Nota em `Referências/`; folhas de quadros em `Referências/quadros/`, só no computador. Criada em 2026-11-30 |

**Kit em `ferramentas/`:** `marca.css` (cores e fontes), `peca.js`, `modelos/` (story, carrossel, anúncio), `renderizar.py` (HTML → PNG no tamanho certo, com prévia e guias das áreas seguras), `reels/` (modelo hyperframes e `novo-reels.py`), `checklist-marca.md`.

**Vídeo:** hyperframes (HeyGen, Apache-2.0) foi escolhido em vez do Remotion depois de testar os dois com o mesmo vídeo: resultado igual, mas usa o mesmo HTML das peças estáticas e cada projeto ocupa poucos MB. A telemetria do hyperframes foi desligada. As skills `remotion-*` continuam aqui, como alternativa.

**Como as skills são escritas** (padrão copiado de `addyosmani/agent-skills`, MIT, em 2026-11-30): a descrição diz só quando usar; cada skill termina com **Desculpa × Realidade** (as desculpas que o Claude daria para pular uma regra, já respondidas), **Sinais de alerta** e **Conferência final** (marcada só com a prova na mão: imagem aberta, tamanho conferido). O `anuncio-solara` tem ainda uma **revisão com olhar de fora**, feita por outro Claude que não viu a conversa. O checklist da marca ganhou a parte "Leitura fácil" (contraste, tamanho de letra, legenda em vídeo, texto alternativo). As skills do repositório não foram instaladas: são todas de programação.

Ideias tiradas da pesquisa no tópico agent-skills do GitHub (huashu-design para carrosséis, humanizer para texto sem cara de IA) foram incorporadas nessas skills, sem instalar os repositórios. Para depois: `last30days-skill` como base do "Solara Intel" (precisa de chave do ScrapeCreators para Instagram e TikTok).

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

## Vídeo e roteiro (instaladas em 2026-11-30)
Escolhidas na [[Pesquisa de skills (2026-11-30)]], que tem o motivo, a fonte e a licença de cada uma. Instaladas no projeto com `npx skills add <pacote> -a claude-code --copy -y` (registro em `skills-lock.json`). Todas grátis. Elas **apoiam** o `reels-solara`: ele continua mandando no formato (1080×1920), nas regras da marca e no fluxo de prévia.

| Skill | Para que serve na Solara |
|---|---|
| `hyperframes` e `hyperframes-cli` | Manual oficial do hyperframes, que monta e gera os Reels. Recusar o "aviso de uso" para a HeyGen, como a telemetria |
| `hyperframes-registry` | Uns 450 efeitos prontos de texto animado, legenda e transição |
| `media-use` | Tirar fundo de foto e vídeo, dar cor igual aos vídeos. Usar só as ferramentas locais, sem login na HeyGen |
| `ffmpeg-skill` | Cortar, desacelerar, enquadrar, corrigir cor do iPhone e conferir se o MP4 está no padrão do Instagram. Demonstrações, site e testes do repositório ficam fora do GitHub (`.gitignore`) |
| `beat-sync-editing` | Cortes no ritmo da música (só quando a Stephanie disser o áudio antes) |
| `hook-writer-sms` | Opções de frase do primeiro segundo; o `legenda-solara` passa o tom da marca por cima |
| `reels-script`, `short-form-video-script`, `short-form-video` | Roteiro de Reels: quem encaminha o vídeo, 5 ganchos, final que volta ao começo, ritmo de cortes, capa e palavra de busca |
| `trend-jacking` | Filtro antes de entrar numa trend: combina com a marca, é seguro, ainda está em alta |
| `storytelling-and-narrative` | Reels que contam uma história (bastidores, a loja) |
| `insta-audit` | Análise dos Reels da própria loja com os números reais. Só quando houver uns 15 Reels postados; precisa instalar o Treg e conectar o Instagram, decisão da Stephanie |

As skills do repositório social-media-skills mandam ler arquivos de marca próprios (`brand-profile`, `voice-builder`) e falam em publicar pelo WoopSocial. Na Solara, a marca vem de `.agents/product-marketing.md` e do `legenda-solara`, e quem posta é a Stephanie.

## Vídeo por código (Remotion)
`remotion-best-practices`, `remotion-create`, `remotion-render`, `remotion-captions`. Reels com texto animado, legendas e fotos reais, renderizados sem gastar crédito. A licença do Remotion é gratuita para pessoas físicas e empresas pequenas; conferir os termos em remotion.dev antes de crescer o time.

## Peças estáticas (Anthropic)
`canvas-design`: pôster, card e peça tipográfica em PNG ou PDF.

## Já existiam no projeto
`impeccable`, `design-taste-frontend`, `frontend-design`, `emil-design-eng` (site e interface), `brandkit` (pranchas de identidade), `find-skills` (achar skills novas).

## Quando usar as skills de apoio
Saiu do `CLAUDE.md` em 2026-12-20, para ele ficar enxuto. Fora destes casos, use as skills da marca.
- `ad-creative`: dentro do `anuncio-solara`, quando ela pedir estratégia ("qual anúncio deixo rodando?", "esse cansou, e agora?").
- `marketing-psychology`: conferir se um argumento de venda é honesto e funciona.
- `influencer-marketing`: parceria com criadora de conteúdo.
- `product-marketing`: só para atualizar `.agents/product-marketing.md` quando um dado da marca mudar (endereço, horário, política).
- `image`: decidir entre fotografar ou gerar uma imagem, e escrever o prompt.
- **Magnific** (`magnific-essentials`, `product-imagery`, `precise-image-edits`, `consistent-characters`, `video-finishing`, e `ad-campaign`/`video-ad` só neste caso): apenas quando ela pedir imagem ou vídeo **gerado por IA** e o conector Magnific estiver ligado. Comece sempre por `magnific-essentials` (mostrar o custo antes). Sem o conector, diga que essa parte precisa do plano pago.
- `impeccable`, `frontend-design`, `design-taste-frontend`, `emil-design-eng`: só para o site ou a futura loja online (`madame-solara/site/`).
- `remotion-*`: só se ela pedir um efeito de vídeo que o `reels-solara` não consegue fazer.
- `find-skills`: quando nenhuma skill cobre o pedido.

## Ainda falta criar (próprias da marca)
Fica em [[Pendências da Solara]], a lista única do que falta.
