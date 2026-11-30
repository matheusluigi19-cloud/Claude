---
tipo: referencia
data: 2026-11-30
tags: [skills, reels, pesquisa]
---

# Pesquisa de skills (2026-11-30)

Pedido da Stephanie: "pesquise skills que sirvam para o nosso propósito". Foco em vídeo e Reels, depois Instagram e fotos de produto. Nada foi instalado. O que já existe está em [[Skills instaladas]]; o tipo de Reels que ela quer está em [[Referências de Reels (Usee Sirena)]].

Como foi feito: busca no catálogo de skills (skills.sh) com uns 20 termos (ffmpeg, video editing, reels, animated captions, motion graphics, kinetic typography, beat sync, hook, instagram, content calendar, product photo, background removal, color grading e outros), catálogo de plugins do Claude e leitura do SKILL.md de cada candidata. Estrelas e licença conferidas no GitHub no mesmo dia.

## Recomendações (da mais útil para a menos útil)

### 1. hyperframes-registry (oficial do hyperframes)
- **O que faz:** uma biblioteca de uns 450 efeitos prontos para o hyperframes: entradas de texto animado, legendas, transições, sobreposições, movimentos de câmera.
- **Na Solara:** nos Reels de unboxing, em vez de o Claude inventar a animação do zero, ele escolhe uma entrada de texto pronta (letra por letra, palavra subindo, texto que "escreve") e ajusta para a Italiana e as cores da marca. Ajuda direto no pedido de hoje: texto mais criativo e sem cartão atrás das letras.
- **Instalações:** 1,5 milhão. **Fonte:** HeyGen (heygen-com/hyperframes, 93 mil estrelas). **Licença:** Apache-2.0. **Paga:** não (a busca é feita no computador).
- **Atenção:** a skill pede para mandar um "aviso de uso" para a HeyGen; dá para recusar, como já fizemos com a telemetria.
- **Instalar:** `npx skills add heygen-com/hyperframes@hyperframes-registry`

### 2. hyperframes (a skill principal do hyperframes)
- **O que faz:** as regras oficiais de como montar e renderizar vídeo no hyperframes, com a conferência automática de erros antes de gerar o MP4.
- **Na Solara:** o `reels-solara` usa o hyperframes, mas sem o manual oficial. Com ele, o Claude erra menos na montagem (texto fora do tempo, vídeo que não aparece) e gasta menos tentativas por Reels. Vem junto com a `hyperframes-cli`.
- **Instalações:** 1,7 milhão. **Fonte:** HeyGen. **Licença:** Apache-2.0. **Paga:** não.
- **Atenção:** o padrão dela é vídeo deitado (1920×1080); o `reels-solara` continua mandando no formato 1080×1920. Mesmo aviso de uso da nº 1.
- **Instalar:** `npx skills add heygen-com/hyperframes@hyperframes` e `npx skills add heygen-com/hyperframes@hyperframes-cli`

### 3. ffmpeg-skill
- **O que faz:** edição de vídeo no próprio computador, com ferramentas prontas para cortar, juntar, acelerar ou desacelerar, reenquadrar para vertical, corrigir cor, pôr legenda e conferir se o arquivo está no padrão do Reels.
- **Na Solara:** hoje o Claude escreve os comandos do FFmpeg na mão a cada vídeo (cortar o unboxing, câmera lenta, cor do iPhone, borrar). Com ela, cada passo vira uma ferramenta já testada que confere o resultado sozinha, e um "check" final diz se o MP4 está certo para o Instagram.
- **Instalações:** 3,3 mil. **Fonte:** kajisho5/ffmpeg-skill (13 mil estrelas, atualizado hoje). **Licença:** MIT. **Paga:** não, nada vai para a nuvem.
- **Instalar:** `npx skills add kajisho5/ffmpeg-skill@ffmpeg-skill`

### 4. media-use (do hyperframes)
- **O que faz:** busca ou trata mídia para o vídeo: tira o fundo de foto e de vídeo, aplica "looks" de cor em vídeo escuro ou sem graça, transcreve fala.
- **Na Solara:** recortar o biquíni de uma foto de celular para pôr sobre o fundo creme, e dar um tratamento de cor igual em todos os vídeos da loja. Cobre a parte de "foto de produto sem IA paga".
- **Instalações:** 1,6 milhão. **Fonte:** HeyGen. **Licença:** Apache-2.0. **Paga:** as ferramentas locais (recorte, cor, transcrição) são grátis. Ela tenta puxar login na HeyGen para músicas e imagens; isso não precisamos.
- **Atenção:** pedir sempre a opção local. Música continua sendo escolhida pela Stephanie no Instagram.
- **Instalar:** `npx skills add heygen-com/hyperframes@media-use`

### 5. beat-sync-editing
- **O que faz:** ensina a cortar no ritmo: onde cada corte cai na batida, câmera lenta que acelera, transições que combinam com a música.
- **Na Solara:** montar o "como chega pra você" com cortes que caem no tempo de um áudio em alta (a Stephanie diz qual vai usar e o ritmo dele), em vez de cortes em tempos iguais.
- **Instalações:** 8,1 mil. **Fonte:** iart-ai/motion-design-skills (288 estrelas). **Licença:** MIT. **Paga:** não.
- **Atenção:** só ajuda se soubermos a música antes, porque o áudio entra no Instagram, não no arquivo.
- **Instalar:** `npx skills add iart-ai/motion-design-skills@beat-sync-editing`

### 6. hook-writer-sms
- **O que faz:** escreve a frase do primeiro segundo do vídeo, a que faz a pessoa parar de rolar a tela.
- **Na Solara:** gerar 5 opções de frase de abertura para um Reels ("Como chega pra mim × como chega pra você"), e o `legenda-solara` passa o tom da marca por cima. Na Usee Sirena, os Reels com frase na tela desde o primeiro segundo foram os mais vistos.
- **Instalações:** 2,6 mil. **Fonte:** blacktwist/social-media-skills (693 estrelas). **Licença:** MIT. **Paga:** não.
- **Atenção:** é em inglês e tem exemplos de urgência; as regras da marca continuam valendo por cima.
- **Instalar:** `npx skills add blacktwist/social-media-skills@hook-writer-sms`

### 7. insta-audit
- **O que faz:** liga no Instagram da própria loja, puxa os últimos 30 a 50 Reels com os números reais (visualizações, tempo assistido, salvamentos, envios) e diz as 3 mudanças que mais fariam diferença.
- **Na Solara:** daqui a umas semanas de Reels, ver quais funcionaram melhor e por quê, com os dados do perfil e não no chute.
- **Instalações:** 2,5 mil. **Fonte:** Melvynx/video-agent-skills (237 estrelas). **Licença:** MIT. **Paga:** a análise da própria conta é grátis; a de concorrentes cobra (ela avisa o preço antes).
- **Atenção:** precisa instalar o programa Treg e conectar o Instagram da loja. Isso é decisão da Stephanie. Faz sentido só quando já houver uns 15 Reels postados.
- **Instalar:** `npx skills add Melvynx/video-agent-skills@insta-audit`

## Olhei e descartei

| Skill ou plugin | Motivo |
|---|---|
| `digitalsamba/agent-video-toolkit@ffmpeg` (18 mil instalações) | Feita para preparar vídeo para o Remotion; a `ffmpeg-skill` faz o mesmo e confere o resultado |
| `affaan-m/ecc@video-editing` (20 mil) | Roteiro genérico que depende de serviços pagos (ElevenLabs, fal.ai, Descript) |
| `nicolapocock/claude-reel-editor@reel-editor` | Para vídeo de pessoa falando para a câmera, com arquivo de marca próprio que brigaria com o `reels-solara`; 44 estrelas |
| `charlie947/social-media-skills@reels-scripting` | Copia a estrutura de Reels de outros perfis e precisa de chaves pagas (Apify e Gemini) |
| `social-media-skills/skills@reels-script` e `short-form-video-script` | Descartadas na primeira rodada; revistas com olhar de roteiro e **passaram para "Skills de roteiro"**, abaixo |
| `iart-ai/kinetic-typography-skills` e `iart-ai/tiktok-video-skills@caption-animation` | Úteis, mas o `hyperframes-registry` já traz texto animado e legendas prontos; repositórios com cerca de 40 estrelas |
| Raspadores de Instagram (`apidojo-io`, `apify`, `fetcher-sh`) | Coletam dados de outros perfis e são pagos |
| `*/superpowers@product-photography` (dezenas de cópias com 40 a 70 mil instalações) | Cópias do mesmo arquivo com número inflado; geram imagem por IA |
| `higgsfield-ai@higgsfield-product-photoshoot` | Foto por IA paga; quando precisar, o Magnific já cobre |
| `andrewbaek/local-background-removal` | 3 estrelas; o `media-use` já recorta fundo no computador |
| `ecliptic-ai/skills@beat-sync-video-editing` | 1 estrela e sem licença |
| Plugin "instagram" (Graph API) | Lê e responde comentários e DMs; mexe com dado de cliente e responde em nome da loja |
| Plugins Creative Claw, ManyMotions, Abracadabrax | Geram vídeo e foto com IA paga |
| Plugin Adobe | Recorte e ajuste de fotos em lote, mas exige conta Adobe; vale olhar de novo se a loja tiver Creative Cloud |
| Plugin "Social Media Skills" (106 skills) | Grande demais e repete quase tudo o que as skills da Solara e o `social` já fazem |
| Plugin ffmpeg-llm | Só escreve comandos; a `ffmpeg-skill` faz e confere |

## Skills de roteiro

Segunda rodada, no mesmo dia, a pedido da Stephanie: "Pesquise tambem skills de roteiro para analisar, eu gostei dos que vc fez, mas olhar mais sempre é bom". A régua foram os três roteiros que ela aprovou: "Como chega pra você" (lista que cresce e "Sim, madame."), "Regras da madame" (três regras, a última é "se apaixonar") e "Recado para quem vai me dar presente" (lista riscada e "Este ano, só aceito Madame Solara").

Os três já fazem o principal: frase na tela desde o primeiro segundo, uma virada no fim, funcionam sem som. O que as skills abaixo acrescentam é o que ainda não fazemos: testar mais de um gancho, pensar em quem vai encaminhar o vídeo, final que puxa para ver de novo, palavra de busca na tela e capa planejada.

**Aviso para todas as do repositório social-media-skills:** elas mandam ler arquivos de marca próprios (`brand-profile`, `voice-builder`) e falam em publicar pelo WoopSocial. Na Solara, a marca vem de `.agents/product-marketing.md` e do `legenda-solara`, e quem posta é a Stephanie. Isso precisaria ser dito no `reels-solara` antes de chamá-las.

### R1. reels-script
- **O que faz:** escreve o roteiro de Reels pensando no que o Instagram empurra: gancho de 3 segundos, vídeo visto até o fim e, principalmente, vídeo que as pessoas mandam por DM para alguém.
- **Na Solara:** obriga a responder "quem manda este vídeo para quem, e por quê?" antes de escrever. Também traz a capa planejada, a palavra de busca na tela e na legenda, e a sugestão de postar primeiro como "Reels de teste" (aparece só para quem não segue).
- **Exemplo com os três:** no "Recado para quem vai me dar presente", a resposta já existe (a cliente manda ao namorado ou à mãe). A skill acrescentaria uma capa com o recado legível na grade do perfil e as palavras "presente de Natal" na tela e na primeira linha da legenda, para o vídeo aparecer na busca do Instagram.
- **Instalações:** 2,5 mil. **Fonte:** social-media-skills/skills (465 estrelas). **Licença:** MIT. **Paga:** não (a parte de vídeo por IA com Veo é opcional e não seria usada).
- **Instalar:** `npx skills add social-media-skills/skills@reels-script`

### R2. short-form-video-script
- **O que faz:** o método base de roteiro curto, em cinco passos: ganhar os 3 primeiros segundos, deixar uma pergunta aberta, escrever primeiro a versão sem som, cumprir o que o gancho prometeu e fechar com um final que volta ao começo. Pede 5 versões de gancho para testar.
- **Na Solara:** a `reels-script` (R1) se apoia nela. Sozinha, serve para revisar um roteiro pronto antes da prévia.
- **Exemplo com os três:** no "Como chega pra você", o fecho com logo encerra o vídeo. Com o "final que volta ao começo", a última frase poderia emendar no "Você pediu uma peça." do primeiro quadro, e quem assiste vê de novo sem perceber (o Instagram conta como mais tempo assistido). E viriam 5 opções de abertura para a Stephanie escolher, em vez de uma.
- **Instalações:** 3,5 mil. **Fonte:** social-media-skills/skills (465 estrelas). **Licença:** MIT. **Paga:** não.
- **Instalar:** `npx skills add social-media-skills/skills@short-form-video-script`

### R3. short-form-video (iart-ai)
- **O que faz:** a gramática do vídeo curto em tabelas: quanto tempo cada parte ocupa, quatro tipos de gancho, uma mudança na tela a cada 2 a 4 segundos, cortes em intervalos desiguais (corte em tempo igual parece monótono).
- **Na Solara:** a régua mais prática para conferir o ritmo na tabela de tempos do `reels-solara`.
- **Exemplo com os três:** no "Regras da madame", a regra 1 ocupa 3,4 segundos e o "devagar" entra letra por letra. Pela régua do gancho em 1 segundo, o primeiro quadro já mostraria "3 REGRAS DA MADAME", e quem assiste fica para saber qual é a terceira. A piada do "devagar" continua, só que depois do gancho.
- **Instalações:** 7,6 mil. **Fonte:** iart-ai/tiktok-video-skills (só 40 estrelas). **Licença:** MIT. **Paga:** não.
- **Atenção:** os exemplos de código são de Remotion; vale o método, não o código.
- **Instalar:** `npx skills add iart-ai/tiktok-video-skills@short-form-video`

### R4. trend-jacking
- **O que faz:** antes de entrar numa trend (formato, áudio, frase do momento), passa por três filtros: combina com a marca, é seguro, ainda está em tempo. Recusa trend que não combina ou que é de assunto delicado.
- **Na Solara:** um filtro para os formatos que aparecem em outros perfis, para adaptar sem copiar e sem cair em urgência ou visual de liquidação.
- **Exemplo com os três:** o "Como chega pra você" nasceu do "pra mim × pra vocês" da Usee Sirena. A skill conferiria se o formato ainda está em alta e registraria o que muda para ficar nosso (ecobag e etiqueta da Solara, "Sim, madame."), em vez de só seguir o que o outro perfil fez.
- **Instalações:** 1,8 mil. **Fonte:** social-media-skills/skills (465 estrelas). **Licença:** MIT. **Paga:** não.
- **Atenção:** ela não descobre trends sozinha; a Stephanie traz o exemplo, como fez com a Usee Sirena.
- **Instalar:** `npx skills add social-media-skills/skills@trend-jacking`

### R5. storytelling-and-narrative
- **O que faz:** acha a história de verdade por trás de um conteúdo e monta em começo, virada e fim, com a cliente como personagem principal e a marca como quem ajuda.
- **Na Solara:** para os Reels que contam alguma coisa (bastidores, a escolha das peças, a loja em Cajazeiras), não só para os de produto.
- **Exemplo com os três:** no "Regras da madame", a cliente já é a personagem. A skill pediria um detalhe concreto e real em cada regra (a etiqueta, o saquinho com zíper), em vez de frases gerais. Esse roteiro já está quase lá; ela ajuda mais em roteiros novos de bastidores.
- **Instalações:** 2 mil. **Fonte:** social-media-skills/skills (465 estrelas). **Licença:** MIT. **Paga:** não.
- **Instalar:** `npx skills add social-media-skills/skills@storytelling-and-narrative`

### Revisão dos descartes, com olhar de roteiro
| Skill | Decisão |
|---|---|
| `reels-script` | **Muda:** sai do descarte e entra como R1. Na primeira rodada parecia repetir o `social`, mas traz o que nossos roteiros não têm (quem encaminha, capa, palavra de busca, Reels de teste). |
| `short-form-video-script` | **Muda:** entra como R2, junto com a R1. |
| `hook-writer-sms` | **Mantém** como recomendação nº 6 da primeira lista. Serve para a frase do primeiro segundo; a R2 pede 5 ganchos e pode chamá-la. |
| `charlie947/social-media-skills@reels-scripting` | **Mantém o descarte.** Analisa Reels de outros perfis para repetir a estrutura e precisa de chaves pagas (Apify e Gemini). |

### Também olhei para roteiro e descartei
| Skill | Motivo |
|---|---|
| `andreoliveiras/skills-de-conteudo@reel` (em português, 260 instalações) | Faz o vídeo inteiro com Remotion e visual próprio (fundo escuro, "Comenta PALAVRA"); brigaria com o `reels-solara` |
| `mbfinotti/advertising-skills@ugc-ad-scripts` e `ad-hook-analyzer` (26 mil instalações cada) | Repositório com 3 estrelas; o número de instalações não combina |
| `motion-creative`, `thecraighewitt`, `rediumvex` e outras de "viral hooks" | Menos de 500 instalações cada; o assunto já está na R2 e na `hook-writer-sms` |
| `social-media-skills/skills@scripting-and-storyboarding` | Para vídeo mais longo, quadro a quadro; o `reels-solara` já faz a tabela de tempos |
| `scrapecreators@trend-discovery`, `apify-trend-analysis` | Descobrem trends raspando outros perfis, com serviço pago |
