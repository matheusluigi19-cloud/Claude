SITUAÇÃO: FINAL PRONTO

# Relatório: skill de pesquisa de referências (2026-11-30)

Fiz a skill `referencias-solara` e a primeira pesquisa com ela: 9 Reels virais de moda praia e lojas pequenas, com uma ficha para cada um e uma receita para os 4 problemas que a Stephanie apontou (gradiente atrás do texto, fonte fina, cortes bruscos, vídeo fora do centro).

## Onde está
- **Skill:** `.claude/skills/referencias-solara/SKILL.md`. Os arquivos de apoio ficam na mesma pasta: `ajudante-navegador.js` (lê views, seguidores, cortes e monta as folhas de quadros), `perfis.md` (perfis que rendem, com números) e `modelo-nota.md`.
- **Nota da pesquisa:** `vault/Madame Solara/Referências/2026-11-30-reels-virais-moda-praia.md`, com 9 fichas, 4 descartadas, a comparação dentro do mesmo perfil e a "Receita para a Solara".
- **Folhas de quadros mais fortes** (só neste computador; a pasta `quadros/` está no `.gitignore`):
  - `vault/Madame Solara/Referências/quadros/2026-11-30-cris_closet-primeiro-pedido.jpg`: "primeiro pedido" embalado, câmera de cima, sem corte; 450 mil views com 2,5 mil seguidores (180×).
  - `vault/Madame Solara/Referências/quadros/2026-11-30-veraomoda-look-montado.jpg`: look de praia montado sobre a mesa; 483 mil com 4,6 mil seguidores (106×).
  - `vault/Madame Solara/Referências/quadros/2026-11-30-useanaq-embalando.jpg`: "vem embalar um pedido comigo?", cortes no fim de cada gesto; 328 mil com 8,9 mil seguidores (37×).
- **Registro:**
  - uma linha nova na tabela "Qual skill usar" do `CLAUDE.md`;
  - uma entrada em `Skills instaladas.md`;
  - em `Pendências da Solara.md`, a "Solara Intel" aparece como coberta em parte (falta o resumo automático e o TikTok). Os 3 formatos para filmar entraram em "Para depois".

## Receita em uma linha por problema
- **Gradiente e cartão:** nenhum dos 9 usa. O texto é creme com sombra curta nas letras, no meio da tela, em cima da peça ou das mãos. Em fundo muito claro, o texto vai em marrom.
- **Fonte fina:** a Italiana sai dos Reels. Entram Instrument Sans 600 (equivale à "Clássico" do Instagram) nas frases e Cormorant 700 no destaque, as duas grátis no Google Fonts.
- **Cortes bruscos:** de 0 a 5 cortes no vídeo todo. O corte cai no fim de um gesto e a câmera fica no mesmo lugar, então a cena muda sem salto.
- **Fora do centro:** tripé, câmera de cima ou de frente, e o mesmo recorte e escala do começo ao fim.

## O que conferi
- **Fichas:** abri a folha de quadros de cada um dos 9 Reels e olhei o texto de perto para identificar a fonte.
- **Números:** views, seguidores e a mediana tirados da própria página pública de cada perfil. A conta "quantas vezes os seguidores" foi feita para todos.
- **Cortes:** contados pelo ajudante em cada vídeo e conferidos na folha de quadros.
- **Ajudante:** o arquivo final foi testado do zero no navegador (perfil, legenda, cortes, folha e áudio), em @usee_sirena e @lojado_mano. Os resultados bateram com os da pesquisa. O teste mostrou que a grade de Reels demora a carregar, então o ajudante agora espera por ela. Também conferi que o código não tem erro de escrita.
- **Pasta de quadros:** confirmei que ela fica fora do GitHub, e ela pesa 1,1 MB.
- **Segurança:** só páginas públicas. Nenhum login, curtida, seguida ou comentário. Nenhuma API interna nem raspador pago. Nada enviado ao GitHub. Nada mexido em `criativos/`.

## O que não conferi
- **Testes formais da skill-creator:** não rodei a rodada de testes com e sem a skill. O teste foi o uso real nesta pesquisa.
- **TikTok:** sem login, a busca dá erro. A skill registra isso e usa as páginas "Popular" do Instagram no lugar.
- **Reels menos vistos:** não abri os menos vistos da maioria dos perfis. A comparação "melhor × pior" foi feita só onde está escrita na nota.
- **@clzeballos:** ficou sem análise (100 s, fora do formato).
- **Comentários:** o número de comentários não foi checado um por um.
- **Tendências da Later:** a página foi usada só para o nome dos formatos.
- **Receita:** ainda não virou vídeo. Falta testar na prática, no próximo Reels.
