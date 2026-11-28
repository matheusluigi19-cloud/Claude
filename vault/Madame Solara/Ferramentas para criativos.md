---
tipo: pesquisa
marca: Madame Solara
data: 2026-11-28
tags: [criativos, instagram, anuncios, ferramentas, ia]
---

# Ferramentas para criativos da Madame Solara

Pesquisa feita para montar a estrutura de criação de posts e anúncios do Instagram. Ponto de partida: cinco prints de um perfil que mostra o fluxo de uma marca de dermocosméticos (skill de vídeo, skill de imagem com Magnific via MCP, resumo diário de mercado, painel de workflow e pós-produção no Photoshop).

## O que já temos

- Conectores ativos: **Canva** e **Google Drive**. Gmail, Google Docs e Spotify estão instalados, mas desconectados.
- Canva: nenhum Brand Kit criado. Só um design solto, sem relação com a marca.
- Skills no repositório (`.claude/skills`): impeccable, design-taste-frontend, frontend-design, emil-design-eng, brandkit, find-skills. Todas voltadas a site e identidade, nenhuma para post, anúncio ou vídeo.
- Base de marca pronta: [[DESIGN]] e [[PRODUCT]] na raiz do repositório, logos e elementos em SVG, paleta, fontes Italiana e Work Sans.
- Falta o principal: fotos reais das peças. Sem elas, qualquer imagem gerada mostra uma peça que não existe.

## Os prints servem?

| Print | Serve? | Como fica para nós |
|---|---|---|
| Skill de vídeo com prompt cinematográfico | Sim | Skill própria de roteiro e prompt de Reels, gerando no Magnific ou Higgsfield a partir de foto real da peça |
| Skill de imagem + Magnific por MCP | Sim, é o centro | Magnific tem plugin oficial para Claude Code com skills de produto que travam a fidelidade da peça |
| Resumo diário do mercado e concorrentes | Sim | Skill "Solara Intel" rodando como tarefa agendada: moda praia, resort, concorrentes, datas do varejo |
| Dashboard de workflow com template de prompt | Sim | Página (artifact) com o passo a passo e os templates preenchidos por linha de produto |
| Pós-produção no Photoshop | Opcional | Existe conector oficial da Adobe; Canva já cobre ajuste de texto e redimensionamento |

## Geração de imagem e vídeo

### Magnific (antigo Freepik), a recomendada
- Freepik virou Magnific em abril de 2026. O MCP antigo do Freepik foi desativado.
- Servidor MCP: `https://mcp.magnific.com/mcp` (login OAuth, sem chave).
- Plugin para Claude Code: `claude plugin marketplace add freepik-company/magnific-plugin` e depois `claude plugin install magnific@magnific`. No claude.ai entra como conector personalizado.
- Modelos: Nano Banana, Seedream, GPT Image, vídeo, upscale, remoção e troca de fundo.
- 12 skills, licença MIT. As úteis para nós: `magnific-essentials`, `product-imagery`, `ad-campaign`, `video-ad`, `precise-image-edits`, `consistent-characters`, `video-finishing`.
- A skill `product-imagery` separa o que preserva os pixels da peça (recorte, troca de fundo, upscale) do que regenera a peça (cena nova). Para biquíni com estampa isso importa muito.
- Exige plano pago; as skills mostram o custo em créditos antes de gastar.

### Higgsfield — alternativa forte para vídeo
- Conector: `https://mcp.higgsfield.ai/mcp`. No Claude Code: `claude mcp add higgsfield https://mcp.higgsfield.ai/mcp`.
- Modelos de vídeo Seedance, Kling, Veo, Hailuo. Gera em créditos; exige assinatura paga.
- Escolher um dos dois para não pagar duas assinaturas. Magnific cobre imagem e vídeo; Higgsfield é mais forte só em vídeo.

### Outros vistos e descartados por agora
Creative Claw, OpenClips, CellCog, AI UGC Video Ads Maker: todos fazem geração parecida com Magnific/Higgsfield, por conta própria e com créditos próprios. Duplicam custo.

## Skills de marketing

### marketingskills (Corey Haines, MIT, gratuito)
Repositório mais usado de skills de marketing. As que interessam:
- `product-marketing`: cria o arquivo de contexto da marca que as outras leem.
- `social`: posts, carrosséis, roteiros de vídeo curto, calendário.
- `ad-creative`: títulos, textos e variações para Meta, com hipótese de teste.
- `image` e `video`: escolha de ferramenta e prompt.
- `copywriting`, `marketing-psychology`, `offers`, `influencer-marketing`, `launch`.
Instalação: copiar as pastas escolhidas para `.claude/skills`.

### Plugin oficial "Marketing" da Anthropic
brand-review, campaign-plan, content-creation, draft-content, competitive-brief, performance-report. Já vem preparado para Canva e Figma.

### Skills oficiais da Anthropic
- `canvas-design`: peças estáticas em PNG/PDF a partir de uma filosofia visual. Bom para card de cuidados, etiquetas, posts tipográficos.
- `theme-factory`: aplica tema de cores e fontes em peças.
- `brand-guidelines`: é da marca da Anthropic; serve só como modelo para criarmos a nossa.

### Remotion (oficial, gratuito)
Vídeo feito por código, renderizado aqui mesmo. Bom para Reels com texto animado, lançamento de coleção, carrossel virando vídeo, sempre com fotos reais. Instalação: `npx -y skills add remotion-dev/skills --skill remotion-best-practices --agent claude-code`.

### Descartado
"Social Media Skills" (106 skills, comunidade): muito amplo, sobrepõe marketingskills.

## Canva (já conectado)
- Lê Brand Kit (cores, fontes, logos) e usa ao gerar peças. Redimensiona post para Stories, exporta PNG/JPG/PDF, cria em lote a partir de templates.
- Primeiro passo: criar o Brand Kit da Madame Solara com a paleta e as fontes do [[DESIGN]] e subir os SVGs do logo.
- Se o time tiver Magic Design desligado, a geração não funciona.

## Agendamento e análise (para depois)
- Metricool: agenda posts, melhor horário, métricas. Disponível no diretório de conectores.
- Supermetrics, Windsor.ai, Adspirer, AdWhispr: análise de Meta Ads. Só faz sentido com anúncio rodando.

## O que a pesquisa diz sobre Instagram e anúncios em 2026
- **Originalidade (confirmado pelo Instagram, 30/04/2026):** a regra que penalizava Reels não originais passou a valer para fotos e carrosséis. Conta que posta majoritariamente conteúdo repostado sai das recomendações. Conteúdo próprio é obrigatório.
- **Carrossel** aparece primeiro para quem já segue; bom para relacionamento. **Reels** é o que alcança gente nova. **Trial Reels** testam com não seguidores antes de mostrar ao perfil.
- Sinais que mais pesam nos Reels, segundo blogs (não oficial): tempo assistido, compartilhamentos e salvamentos acima de curtidas.
- **Meta Ads (Andromeda):** consenso entre as fontes é segmentação ampla, poucos conjuntos e muitos criativos realmente diferentes entre si (ângulo, formato, pessoa, primeiros 3 segundos, visual). Números de "quantos criativos" variam e a Meta não publicou nenhum; tratar como regra prática.
- **Tendências de moda praia verão 2026 (blogs brasileiros):** biquíni estruturado com aro, alças mais grossas, animal print (onça e zebra), biquíni usado em produção urbana, plumas e pedrarias em saídas.

## Riscos e cuidados
- Gerar modelo vestindo peça a partir de foto da peça é possível, mas a estampa e o caimento podem mudar. Toda imagem gerada precisa ser conferida com a peça real antes de ir para anúncio.
- Não inventar peça, preço, depoimento ou número em criativo.
- Créditos de geração custam dinheiro: rascunho barato primeiro, versão final só depois de aprovado.

## Próximos passos sugeridos
1. Fotos reais das peças (celular com luz natural já serve para referência).
2. Escolher Magnific ou Higgsfield e assinar.
3. Instalar skills gratuitas: marketingskills (seleção), canvas-design, Remotion, skills do Magnific.
4. Criar Brand Kit no Canva.
5. Criar skills próprias: prompt de imagem da Solara, roteiro de Reels, Solara Intel (resumo diário).
6. Montar o painel de workflow.

## Fontes
- https://github.com/freepik-company/magnific-plugin
- https://www.magnific.com/mcp
- https://en.wikipedia.org/wiki/Magnific
- https://higgsfield.ai/blog/Generate-AI-Videos-From-Claude-with-Higgsfield-MCP
- https://github.com/coreyhaines31/marketingskills
- https://github.com/anthropics/skills
- https://remotion.dev/skills
- https://www.canva.com/canva-mcp/
- https://creators.instagram.com/blog/rewarding-original-creators-on-instagram
- https://www.trygaas.com/blog/meta-andromeda-creative-diversity
- https://adsuploader.com/blog/meta-andromeda
- https://revistatextil.com.br/verao-2026-as-principais-tendencias-da-moda-praia-que-conectam-o-brasil-as-celebs-globais/
- https://ndmais.com.br/moda-e-beleza/as-5-tendencias-de-moda-praia-que-vao-reinar-absolutos-no-verao-de-2026/
