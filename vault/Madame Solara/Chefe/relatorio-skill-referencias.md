SITUAÇÃO: FINAL PRONTO

# Relatório: skill de pesquisa de referências (2026-11-30)

A skill `referencias-solara` agora busca vídeos virais no Instagram, no TikTok e no YouTube Shorts. A primeira pesquisa com ela trouxe 16 referências: 9 do Instagram, 4 do TikTok e 3 do YouTube. A nota diz de onde veio cada uma, e cada vídeo tem a sua ficha. Ela fecha com uma receita para os 4 problemas que a Stephanie apontou:
- gradiente atrás do texto;
- fonte fina;
- cortes bruscos;
- vídeo fora do centro.

## Onde está
- **Skill:** `.claude/skills/referencias-solara/SKILL.md`. Para cada plataforma, ela diz:
  - como achar os virais;
  - como medir (views ÷ seguidores ou inscritos, e a mediana do perfil);
  - como ver as cenas sem login;
  - o que fazer quando a plataforma bloquear.

  Os arquivos de apoio ficam na mesma pasta:
  - `ajudante-navegador.js` lê os números das três plataformas, conta os cortes e monta as folhas de quadros;
  - `perfis.md` guarda os perfis e canais que rendem, as páginas de tema que existem e os anúncios que enganam;
  - `modelo-nota.md` ganhou o campo "Plataforma".
- **Nota da pesquisa:** `vault/Madame Solara/Referências/2026-11-30-reels-virais-moda-praia.md`. Tem:
  - uma tabela com a plataforma de cada referência;
  - 16 fichas, separadas por plataforma;
  - as descartadas de cada plataforma;
  - a comparação dentro do mesmo perfil;
  - a "Receita para a Solara".
- **Folhas de quadros mais fortes** (só neste computador; a pasta `quadros/` está no `.gitignore` e pesa 1,7 MB):
  - `vault/Madame Solara/Referências/quadros/2026-11-30-tiktok-brasilmodapraia-como-chegar.jpg` (TikTok): o caminho até a loja numa tomada só. 54,7 mil views com 448 seguidores (122×).
  - `vault/Madame Solara/Referências/quadros/2026-11-30-youtube-bemviver-casual-elegante.jpg` (YouTube): "casual × elegante" em tela dividida. 750 mil views com 2,7 mil inscritos (278×).
  - `vault/Madame Solara/Referências/quadros/2026-11-30-cris_closet-primeiro-pedido.jpg` (Instagram): o primeiro pedido embalado, sem corte. 450 mil views com 2,5 mil seguidores (180×).
- **Registro:**
  - a linha do `CLAUDE.md` e a entrada em `Skills instaladas.md` agora citam o TikTok e os Shorts;
  - em `Pendências da Solara.md`, a "Solara Intel" agora cobre o TikTok e o YouTube, e só falta o resumo automático;
  - também em Pendências, "Para depois" ganhou dois formatos para filmar: "vem comigo até a loja" e "praia × fim de tarde" em tela dividida.

## Como cada plataforma foi pesquisada (sem login)
- **Instagram:** páginas "Popular" e a grade de Reels dos perfis.
- **TikTok:** as páginas de tema `/discover/` (moda-praia, moda-resort, look-de-praia, embalando-pedidos) e a página pública de cada vídeo. A página do vídeo mostra:
  - views, seguidores e curtidas;
  - a duração;
  - o áudio;
  - se tem link de produto (afiliado) e se é anúncio.

  A busca do TikTok pede login. O Creative Center mostra só uns 3 itens sem login, então a skill usa as páginas de tema e anota isso.
- **YouTube:** a busca com o filtro de Shorts e a página de cada vídeo, que mostra views, curtidas, inscritos e data. A aba Shorts do canal dá a mediana. Com menos de 1% de curtidas por view, o vídeo é anúncio pago, e três dos maiores "virais" eram isso.

## Receita em uma linha por problema
- **Gradiente e cartão:** nenhum dos 16 usa. O texto é creme com sombra curta nas letras (no TikTok, contorno fino), no meio da tela, em cima da peça ou das mãos.
- **Fonte fina:** a Italiana sai dos Reels. Entram a Instrument Sans 600 nas frases e a Cormorant 700 no destaque, as duas grátis no Google Fonts.
- **Cortes bruscos:** de 0 a 5 cortes. O corte cai no fim de um gesto, com a câmera no mesmo lugar. Seis dos 16 vídeos são uma tomada só.
- **Fora do centro:** tripé, câmera de cima ou de frente, e o mesmo recorte do começo ao fim.

## O que conferi
- **Fichas:** abri a folha de quadros de cada uma das 16 referências.
- **Números:** tirei os números da página pública de cada vídeo e de cada perfil ou canal. Fiz a conta "quantas vezes os seguidores ou inscritos" para todos. No TikTok e no YouTube, conferi também as curtidas: todos os aprovados ficam entre 1,6% e 5,8%.
- **Cortes:** contados pelo ajudante e conferidos na folha. No TikTok, conferi que a duração medida batia com a do vídeo certo. A página carrega o próximo vídeo junto, e isso já tinha dado uma medida errada.
- **Leitor de números:** o ajudante lia "6,36 milhões" de inscritos como 636, o que fazia canais grandes parecerem virais. Corrigi o leitor, testei com números em português e em inglês e refiz as contas. Esses canais saíram.
- **Ajudante:** testado ao vivo nas três plataformas. Também conferi que o código não tem erro de escrita.
- **Segurança:**
  - só páginas públicas;
  - nenhum login, curtida, seguida ou comentário;
  - nenhuma API interna nem raspador pago;
  - nada enviado ao GitHub;
  - nada mexido em `criativos/`;
  - a pasta de quadros fica fora do GitHub (conferido).

## O que não conferi
- **Creative Center do TikTok:** sem login, mostra pouco. Não serviu para achar os vídeos desta pesquisa.
- **Idade dos vídeos:** as referências do YouTube são de 2021 a 2024. Os Shorts recentes de lojas pequenas quase não viralizam; os que viralizaram eram anúncio. Os formatos se repetem no TikTok de 2025 e 2026.
- **Campos novos do ajudante:** "link de produto", "anúncio" e "bio" do TikTok foram testados direto no navegador. Não testei de novo a partir do arquivo final.
- **Áudio de três vídeos:** não anotei o áudio das referências 12, 14 e 15. Está escrito "não anotei" na ficha.
- **Testes formais da skill-creator:** não rodei a rodada com e sem a skill. O teste foi este uso real.
- **Receita na prática:** a receita ainda não virou vídeo. Falta testar no próximo Reels.
