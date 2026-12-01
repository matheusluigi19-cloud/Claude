---
name: reels-solara
description: Reels e vídeos verticais (1080x1920, MP4) da Madame Solara, com texto animado, fotos e vídeos das peças, narração opcional, capa e legenda. Use quando a Stephanie pedir Reels, vídeo, story em vídeo, vídeo de lançamento, "chegou", bastidores, vídeo da loja, anúncio em vídeo, ou animar uma arte.
---

# Reels da Madame Solara

Vídeo vertical 1080 × 1920, 30 fps, MP4 (H.264). Feito com **hyperframes**: cada vídeo é uma página HTML com animações, transformada em MP4 neste computador, sem custo. O modelo já traz as fontes, as cores, os estilos de texto, os emojis do iPhone, o GSAP e os logos dentro da pasta.

**Estilo dos Reels: `ferramentas/reels/estilos.md` (leia sempre).** A Stephanie não quer um estilo único: cada Reels usa um estilo diferente do cardápio que ela aprovou (2.2, 6.2, 7.1, 7.4, 7.6, 8.3 e 13.1), e o que se repete é só o acabamento fixo (câmera parada e centralizada, cortes no fim de um gesto, sem cartão nem escurecido atrás do texto, sem letra fina, elementos só de praia, mar, luz, sol e feminino, emoji do iPhone). Nos Reels, fonte e cores podem sair do visual da marca (exceção dela, 2026-11-30); o logo oficial e as regras de texto continuam.

Escolhido em 2026-11-30 depois de testar contra o Remotion: o resultado foi igual, mas o hyperframes usa o mesmo HTML das peças estáticas e cada vídeo ocupa poucos MB (o Remotion ocupava 319 MB por projeto). As skills `remotion-*` continuam instaladas, mas **para Reels da Solara use esta**.

## Antes de começar
1. Leia o `CLAUDE.md`, `.agents/product-marketing.md`, `ferramentas/checklist-marca.md` e `ferramentas/reels/estilos.md` (acabamento fixo, cardápio e a tabela de onde cada estilo já foi usado).
2. Pergunte, em uma mensagem curta: o assunto, se há fotos ou vídeos da peça (peça os arquivos), a duração desejada (padrão: 7 a 15 s) e **se terá narração**.

## 1. Estilo (rodízio) e roteiro, antes de animar
**Estilo:** ofereça 3 opções de visual (`estilos.md`, seção 3): duas do cardápio aprovado que **não** apareceram nos últimos 3 Reels, combinando com o vídeo, e **uma ideia nova** inventada para aquele vídeo, dentro do acabamento fixo. Mostre cada opção numa prévia de uma cena (imagem), com o número do cardápio.

**Roteiro:** mostre em tabela e espere o ok:

| Tempo | O que aparece | Texto na tela | Movimento |
|---|---|---|---|

- **Primeiros 1,5 s:** o gancho. A peça ou a frase principal já aparecem; nada de abrir com logo. Antes de escrever, escolha um molde em `vault/Madame Solara/Banco de ganchos.md` (de preferência um que não apareceu nos últimos Reels) e escreva uma frase nova no tom da marca, nunca a de outro perfil. Diga no roteiro qual molde usou.
- Uma ideia por cena; cada cena de 2 a 4 s; texto na tela com até 8 palavras (dá tempo de ler).
- **Final:** chamada calma ("Chame na DM", "Venha provar") e logo + "Você é o seu padrão!" (2 a 3 s), com a assinatura na fonte do estilo (`.fecho-reels` no `estilos.css`).
- **Vídeo gravado:** diga onde é cada corte (segundos do original) e por quê. Corte só no fim de um gesto, mesmo recorte e mesma escala em todas as tomadas, peça no centro, pulando rosto e câmera tremida.
- Junto, a legenda do post seguindo `legenda-solara`.

## 2. Montagem
1. Pasta da peça `criativos/AAAA-MM-DD-nome/` e projeto do vídeo:
   `python ferramentas/reels/novo-reels.py criativos/AAAA-MM-DD-nome`
   Isso cria `trabalho/reels/` com `index.html` de exemplo e `assets/` (fontes, `estilos.css`, `emoji/`, `gsap.min.js`, `marca/` com logos e sol).
   Ao reabrir um Reels antigo, se `assets/fontes/`, `assets/marca/` ou `assets/gsap.min.js` faltarem (não vão para o GitHub), copie-os de `ferramentas/reels/modelo/assets/`.
2. Coloque fotos e vídeos da Stephanie em `trabalho/reels/assets/fotos/`. **Tudo que o vídeo usa precisa estar dentro de `trabalho/reels/`** (arquivos de fora, como fontes em outra pasta, não carregam no render).
3. Edite `index.html`:
   - `#root`: ajuste `data-duration` para a duração total em segundos.
   - Estilo: `<link rel="stylesheet" href="assets/estilos.css">` (o modelo já tem) e a classe do estilo no elemento que segura o texto (`e2-2`, `e6-2`, `e7`, `e8-3`, `e13-1`). O HTML de cada estilo está em `estilos.md`; desenhos (seta em onda, círculo, risco, brilhos, frase curvada, faixas) saem prontos de `ferramentas/reels/desenhos.py`; emojis do iPhone em `assets/emoji/`.
   - Para montar esse arquivo de base a partir dos vídeos dela (câmera travada, mesmo recorte, fusão curta entre as tomadas, câmera lenta, borrão no telefone): `python ferramentas/reels/montar-base.py criativos/.../trabalho/base.json` (formato no começo do script).
   - Vídeo da peça: um só arquivo de base já cortado, com fusão curta (0,3 a 0,5 s) sem escurecer entre as tomadas, com `<video class="clip" src="assets/fotos/base.mp4" data-start="0" data-duration="N" muted style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">`. O texto vai direto sobre o vídeo: **sem cartão, faixa creme ou escurecido** atrás.
   - Cena tipográfica (sem vídeo): `<div class="cena fundo-creme clip" data-start="S" data-duration="D">`.
   - Animações na timeline `tl` (GSAP), com tempos em segundos. Movimentos calmos: `power2.out`/`power3.out`, de 0,5 a 0,9 s, subir 20 a 40 px e aparecer, palavra por palavra, traço que se desenha (`strokeDashoffset` de 1 a 0 nos `.traco`). Nada de tremer, girar, piscar, texto voando ou zoom rápido.
   - Referência completa dos atributos: `npx --yes hyperframes@0.10.2 docs data-attributes` (também `gsap`, `audio`, `transcribe`, `troubleshooting`).
4. Áreas seguras: nada importante nos 250 px de cima nem nos 340 px de baixo (o padding da `.cena` já respeita isso; no texto sobre vídeo, confira a posição de cada frase).

## 3. Prévia em quadros
De dentro de `trabalho/reels/`:
`npx --yes hyperframes@0.10.2 snapshot --at 1,3,5,8`
(use os segundos das cenas principais). Abra o `contact-sheet.jpg` indicado na saída, confira cada quadro com o checklist da marca e corrija. Avisos `nested_structure_needs_subcomposition` do lint podem ser ignorados.
Mostre o contact sheet à Stephanie como prévia. Se ela quiser ver o movimento, renderize um rascunho (`-o ../../_previa/reels-rascunho.mp4`) e envie.

## 4. Som
- **Padrão: sem música no arquivo.** Recomende à Stephanie colocar a música no próprio Instagram, na hora de postar (a biblioteca do Instagram é licenciada e ajuda o alcance). Diga isso na entrega.
- Se ela mandar uma música (com direito de uso), coloque em `assets/` com `<audio src="assets/musica.mp3" data-start="0" data-duration="N" data-volume="0.5" data-fade-in="0.5" data-fade-out="1">`.
- Nunca use música baixada da internet sem licença.
- **Narração** (só se ela quiser): use o VoiceStudio deste computador, como no projeto `C:\Users\User\Desktop\Videos animados\circunferencia-video\` (`gerar_voz.py`: app VoiceStudio aberto, API em 127.0.0.1:3900, `class_temperature` 0,8). Crie uma voz feminina calma para a marca, salve em `assets/voz.wav` e sincronize as cenas com o tempo das falas. É demorado: rode em segundo plano. Legenda na tela é obrigatória quando há narração (muita gente assiste sem som); `npx --yes hyperframes@0.10.2 docs transcribe` explica como gerar o tempo de cada palavra.

## 5. Final
De dentro de `trabalho/reels/`:
`npx --yes hyperframes@0.10.2 render -o ../../reels.mp4`
(leva em torno de 15 a 60 s). Depois:
- Confira com `ffprobe` que saiu 1080×1920, 30 fps, e a duração esperada.
- **Capa do Reels:** gere um quadro bonito (`snapshot --at <segundo>`) e copie o PNG para a pasta da peça como `capa.png`, ou faça uma capa com `story-solara`.
- Salve a legenda em `legenda.txt`.
- Entregue: o MP4, a capa e a legenda, dizendo onde estão e lembrando da música no Instagram.

## Ideias que combinam com a marca
- "Chegou na Madame Solara": 4 a 6 peças, 2 s cada, nome da peça no estilo do vídeo (sem faixa creme).
- "Da praia ao fim de tarde": biquíni → saída → vestido, com a peça no centro e na mesma escala em cada corte.
- Bastidores da embalagem: vídeo real das mãos dobrando a peça + texto "Como o seu pedido sai daqui".
- Dica de tamanho ou cuidado: tipografia animada em fundo creme, 3 a 4 cenas.
- Mais roteiros prontos em `vault/Madame Solara/Plano de lançamento do Instagram.md`.

## Desculpa × Realidade
| Desculpa para pular uma regra | Realidade |
|---|---|
| "O vídeo é curto, monto direto sem roteiro." | O roteiro em tabela é onde ela aprova a ideia. Refazer um vídeo animado custa muito mais do que refazer uma tabela. |
| "Abro com o logo, para marcar a marca." | Os primeiros 1,5 s decidem se a pessoa fica. Abra com a peça ou a frase; o logo vai no final. |
| "Coloco uma música de fundo para ficar mais bonito." | Música sem licença derruba o vídeo. O padrão é sem música; ela escolhe no Instagram. |
| "Tem narração, então a legenda na tela é opcional." | Muita gente assiste sem som. Com narração, legenda na tela é obrigatória. |
| "Os quadros ficaram bons, o vídeo também vai ficar." | Os quadros não mostram transição nem ritmo. Se houver dúvida sobre o movimento, renderize um rascunho e assista. |
| "Um zoom rápido e um texto girando dão energia." | A marca é calma. Movimentos suaves, de 0,5 a 0,9 s; nada de tremer, girar ou piscar. |
| "Um escurecido ou uma faixa creme atrás deixa o texto mais legível." | Ela recusou os dois. A leitura vem da letra: escura no claro, creme com sombra curta no escuro. Única exceção: as faixas azuis do 13.1, que ela escolheu. |
| "O estilo do último Reels ficou bom, repito." | Ela quer coisa nova a cada vídeo. Nada de repetir o estilo dos últimos 3 Reels. |
| "Uma fusão longa disfarça o corte." | Ela achou os cortes bruscos e malfeitos. O que resolve é cortar no fim de um gesto, com a câmera travada e o mesmo enquadramento, e uma fusão curta (0,3 a 0,5 s) sem escurecer. Ela pediu cortes suaves, nada brusco. |

## Sinais de alerta
- Texto na tela com mais de 8 palavras, ou cena com menos de 2 s para ler.
- Fonte Times ou Arial no quadro de prévia (as fontes não carregaram: algum arquivo ficou fora de `trabalho/reels/`).
- Corte no meio de um gesto, fusão escura, ou vídeo que muda de tamanho ou sai do centro de um corte para o outro.
- Cartão, faixa creme ou escurecido atrás da frase; Italiana ou outra letra fina em frase sobre vídeo.
- Emoji que não seja do iPhone, ou elemento fora do tema (estrela comum, cruzinha, zigue-zague, seta reta).
- Mesmo estilo de um dos últimos 3 Reels.
- Logo nos primeiros 1,5 s.
- Duração do MP4 diferente do `data-duration` do `#root`.

## Conferência final (só marque com a prova na mão)
- [ ] A Stephanie aprovou o roteiro em tabela.
- [ ] Abri o `contact-sheet.jpg` e olhei cada quadro com o checklist da marca.
- [ ] `ffprobe` mostra 1080×1920, 30 fps e a duração esperada.
- [ ] Se tem narração: a legenda na tela está sincronizada com a fala.
- [ ] `capa.png` e `legenda.txt` estão na pasta da peça.
- [ ] Na entrega, lembrei a Stephanie de escolher a música no Instagram.
- [ ] Registrei o estilo usado na tabela "Onde cada estilo já foi usado" do `ferramentas/reels/estilos.md`.
