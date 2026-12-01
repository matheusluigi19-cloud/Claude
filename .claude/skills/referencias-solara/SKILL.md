---
name: referencias-solara
description: Pesquisa de referências virais de moda feminina, moda praia e resort no Instagram, no TikTok e no YouTube Shorts para a Madame Solara, com ficha de cada vídeo e uma receita do que adotar no próximo. Use quando a Stephanie (ou a conversa chefe) pedir "pesquisa referências", "o que está viralizando", "Reels virais de moda", "vídeos virais do TikTok", "Shorts de moda", "analisa esse perfil", "me traz ideias de outros perfis", "trend de moda", "referência para o Reels", "como os outros fazem", "o que as lojas pequenas estão postando", ou mandar o link de um Reels, TikTok ou Short de outro perfil para entender por que funcionou. Use também antes de refazer um Reels recusado por acabamento (fonte, texto, cortes, enquadramento).
---

# Referências virais para a Solara

Esta skill acha vídeos curtos de moda feminina que **comprovadamente** foram muito vistos, no **Instagram (Reels)**, no **TikTok** e no **YouTube (Shorts)**. Depois olha cena por cena como foram feitos e devolve uma receita prática para o próximo vídeo da Solara. Ela existe porque as ideias da Solara agradam, mas o acabamento (fonte, texto, cortes, enquadramento) ainda não. A pesquisa tem de mostrar **como quem viraliza resolve esses pontos**, com prova (link, números e folha de quadros), e nunca virar cópia.

O resultado é uma nota em `vault/Madame Solara/Referências/AAAA-MM-DD-<tema>.md`. Nesta pasta ficam:
- o modelo da nota, em `modelo-nota.md`;
- os perfis e canais que já renderam bem, em `perfis.md`;
- o ajudante que lê as páginas das três plataformas, em `ajudante-navegador.js`.

## Antes de começar
1. Leia `vault/Madame Solara/Gosto da Stephanie.md` (o que ela recusou e por quê). Se houver, leia também a última nota de `vault/Madame Solara/Referências/` e o relatório da peça que motivou a pesquisa. A pesquisa responde a uma pergunta; escreva-a em uma linha no topo da nota. Exemplo: "Como lojas pequenas deixam o texto legível sem cartão nem gradiente?"
2. Leia a skill `anthropic-skills:built-in-browser` (o navegador embutido, ferramentas `mcp__Claude_Browser__*`). Use uma aba por plataforma: `preview_start` com a `url` abre uma aba nova.
3. Se o pedido traz um link (Reels, TikTok ou Short), comece por ele e use o resto da skill para achar mais 5 a 7 parecidos.

## Regras (valem sempre)
- **Só conteúdo público, sem login.** Nunca faça login, siga, curta, comente, salve, se inscreva ou mande mensagem. Feche o aviso de cadastro (o X do quadro) e siga.
- **Só o que a página mostra.** Leia a página e o HTML público dela, com um `fetch` da própria página do vídeo, do perfil ou da busca. Não use API interna (o `/api/...` do Instagram foi barrado em 2026-11-30), raspador pago nem extensão de terceiros.
- **Tire a receita, não o conteúdo.** Nunca copie arte, frase, música, roteiro inteiro, estampa nem marca d'água de outro perfil. A ficha descreve *como* foi feito; a frase da Solara é sempre nova.
- **Nada de dado pessoal.** Não anote telefone, endereço, nome de cliente nem rosto de ninguém na nota. Perfil comercial pode ser citado pelo @ e pelo link. Se a legenda tiver telefone, não copie.
- **Imagens de outros perfis:** só folhas de quadros pequenas (até uns 120 KB cada), em `vault/Madame Solara/Referências/quadros/`, pasta que não vai para o GitHub. Na nota, prefira o link e a descrição.
- **Busque nas três plataformas**, salvo se o pedido disser outra coisa. Meta: de 3 a 4 aprovados de cada. Na nota, diga de onde veio cada um.

## Carregar o ajudante
O `ajudante-navegador.js` cria `window.__solara` na página. O cabeçalho do arquivo explica como carregar. O `localStorage` é separado por site, então guarde uma vez em cada site (instagram.com, tiktok.com, youtube.com) e carregue em cada página nova:
- **Instagram:** o site bloqueia `eval` nas páginas de Reels. Carregue com o script "blob:" do cabeçalho.
- **TikTok e YouTube:** `eval(localStorage.getItem('__solara_js'))` funciona.

## Passo 1. Achar candidatos

Prioridade: **moda praia, moda resort e lojas pequenas que vendem pelas redes** (a realidade da Solara). Marcas grandes entram para olhar acabamento, não para copiar produção cara.

### Instagram (Reels)
| Ordem | Onde | Observação (testado em 2026-11-30) |
|---|---|---|
| 1 | `instagram.com/popular/<tema>/` (ou `/explore/tags/<tag>/`, que redireciona para lá) | Sem login, mostra 12 Reels do tema com o @ e as views. Temas que existem: `moda-praia`, `moda-resort`, `embalando-pedidos`. Não existem: `biquini`, `loja-de-biquini`. Tente variações com hífen (`look-de-praia`, `provador`, `unboxing`). |
| 2 | `/reels/audio/<id>/` (link do áudio de um Reels bom) | Lista outros Reels com o mesmo áudio e as views. Bom para achar lojas pequenas no mesmo formato. |
| 3 | `instagram.com/<perfil>/reels/` | Os perfis-semente estão em `perfis.md`. |

### TikTok
| Ordem | Onde | Observação (testado em 2026-11-30) |
|---|---|---|
| 1 | `tiktok.com/discover/<tema>` | Sem login, mostra uns 15 a 45 vídeos do tema (role a página). Junte os links com `__solara.linksTiktok()`. Funcionou com `moda-praia`. **Confira o endereço depois de abrir:** tema que não existe cai em `/explore`, que é o feed geral, com vídeos de qualquer assunto. |
| 2 | `tiktok.com/@perfil` e a página de cada vídeo | Para os perfis de `perfis.md` e os links que a Stephanie mandar. |
| 3 | Creative Center (`ads.tiktok.com/business/creativecenter/...`) | Sem login mostra só uns 3 itens de trend e de áudio. Serve para dar nome a uma trend, não para achar vídeos. |
| x | Busca do TikTok (`/search?q=`) | Dá erro sem login. Não use. |

### YouTube (Shorts)
| Ordem | Onde | Observação (testado em 2026-11-30) |
|---|---|---|
| 1 | Busca com o filtro "Shorts": `__solara.youtubeBusca(['loja de biquini', 'provador loja de roupas', ...])` | Sem login. Cada termo traz de 20 a 50 Shorts. Termos que renderam: "moda praia biquini", "loja de biquini", "embalando pedidos loja de roupas", "loja de moda feminina pequena", "provador loja de roupas feminina", "moda resort feminina". Termos em inglês ("try on", "haul") trazem muito canal grande e muito anúncio. |
| 2 | `youtube.com/@canal/shorts` | Os Shorts recentes do canal com as views, para a mediana. |

## Passo 2. Saber se viralizou de verdade

**Viralizou** = 3× os seguidores (ou inscritos) ou mais. Em perfil grande (mais de 200 mil), vale 5× a mediana do próprio perfil. Para medir, use o ajudante:

| Plataforma | Comando | O que devolve |
|---|---|---|
| Instagram | `await __solara.perfil()` na grade `/<perfil>/reels/` | seguidores, mediana e, para cada Reels, `xSeguidores` e `xMediana`. Se vier `total: 0`, a grade ainda não carregou ou pediu login: espere, role e rode de novo. |
| Instagram | `await __solara.legenda('<id>')` | dono, curtidas, comentários, data e legenda. Os seguidores vêm do `og:description` de `fetch('/<perfil>/')`. |
| TikTok | `await __solara.tiktok('/@perfil/video/<n>')` | views, curtidas, `curtidasPct`, seguidores, `xSeguidores`, duração, data, texto e áudio. Tudo vem da página pública do vídeo. |
| TikTok | `__solara.tiktokLista(links)` sem `await`, depois ler `window.__lista` quando `window.__listaPronta` | o mesmo, para uma lista inteira (uns 0,5 s por vídeo). |
| YouTube | `await __solara.youtube('<id>')` | views, curtidas, `curtidasPct`, inscritos, `xInscritos`, duração, data, título e o @ do canal. |
| YouTube | `__solara.youtubeLista(ids)` sem `await`, depois `window.__lista` | o mesmo, para uma lista (uns 1 a 2 s por Short). |
| YouTube | `await __solara.youtubeCanal('/@canal')` | a mediana dos Shorts recentes do canal. |

Depois de medir:
- **Compare o mais visto com os menos vistos do mesmo perfil.** A diferença entre eles é a lição. No teste, o "como chega" da Usee Sirena fez 4× os seguidores, e o chamado com "corre" ficou no fundo.
- **Desconfie de anúncio pago, sobretudo no YouTube.** O YouTube conta a view do anúncio. Canal pequeno com milhão de views e **menos de 1% de curtidas por view** é anúncio, não viral. No teste foram três assim: a Azulô (0,5%), a PANŌ (8 curtidas em 1,5 mi) e a Charme Praiano (0,1%). Viral de verdade ficou entre 1,5% e 5%. Use também a mediana do canal: um Short 500× acima da mediana, com produção de campanha e poucas curtidas, é anúncio.
- **Descarte e anote o motivo** quando as views vierem de fora do vídeo:
  - colaboração com celebridade ou outra marca (o dono é outro perfil, ou a legenda tem "x" e o @ de famoso);
  - perfil que reposta vídeo de outra pessoa ("inspo" marcando outra @);
  - sorteio;
  - preço muito baixo como gancho ("R$ 15");
  - vídeo de afiliado ("clique em COMPRAR", seta para o link da loja do TikTok, cupom da Shein);
  - anúncio pago;
  - pessoa ou cenário gerado por IA.
  Pode citar como contraexemplo, mas não entra na receita.
- **Data:** no YouTube, muitos virais de loja pequena são de 2021 a 2023. Pode usar quando o formato não envelheceu, mas anote a data na ficha e prefira os dos últimos 12 meses.

Meta: de 9 a 12 aprovados no total, 3 a 4 de cada plataforma, de pelo menos 6 perfis diferentes, com pelo menos metade de lojas pequenas.

## Passo 3. Ver o vídeo cena por cena

Abra a página do vídeo:
- Reels: `instagram.com/<perfil>/reel/<id>/`
- TikTok: `tiktok.com/@perfil/video/<n>`
- Short: `youtube.com/shorts/<id>`

Carregue o ajudante e espere o vídeo aparecer.

1. **Confira que é o vídeo certo.** TikTok e YouTube deixam o próximo vídeo já carregado na página. O ajudante pega o mais visível, mas compare a duração que ele mede com a da página (`tiktok()`/`youtube()`). Se não bater, espere 2 s e rode de novo.
2. **Cortes:** rode sem `await`, porque um vídeo de 20 s leva perto de 50 s e o navegador corta em 45 s:
   `window.__res=null; __solara.cortes().then(r=>window.__res=r)`
   Na chamada seguinte: `await new Promise(r=>{const f=()=>window.__res?r():setTimeout(f,1000);f()}); JSON.stringify(window.__res)`.
   Vem a duração, os momentos de corte e o tamanho de cada tomada. O detector acha corte seco. Fusão, câmera andando e troca de peça com a câmera parada quase não aparecem, então confira na folha.
3. **Legenda e áudio:**
   - Reels: `legenda('<id>')` e `audio()`;
   - TikTok: o `texto` e o `audio` de `tiktok()`;
   - Short: o `titulo` de `youtube()`.
4. **Folha de quadros:** `await __solara.folha()` (12 quadros espalhados) ou com os tempos que importam: o primeiro segundo, logo antes e logo depois de cada corte, e o fim. Depois, `computer` → `screenshot`.
5. **Fonte e texto de perto:** `await __solara.folha([t1, t2], 2, 400)` com dois quadros que tenham texto, e `computer` → `zoom` na região do texto. O zoom só recorta. Para ver a letra grande, o quadro tem de ser desenhado grande.
6. **Guardar:** o screenshot sai num arquivo da pasta de resultados da conversa (o caminho vem na resposta da ferramenta). Copie para `vault/Madame Solara/Referências/quadros/AAAA-MM-DD-<plataforma>-<perfil>-<assunto>.jpg` (PNG: converta para JPG). Feche a folha clicando nela ou com `document.getElementById('__folha')?.remove()`.

Vídeo com mais de 60 s: o ajudante usa passos maiores. Se mesmo assim demorar, pule os cortes e olhe só a folha. Vídeo longo raramente é a melhor referência.

### Quando a plataforma bloquear
| O que aparece | O que fazer |
|---|---|
| Quadro de cadastro ou "Entrar" por cima | Feche no X. No TikTok, o título da aba vira "Entrar \| TikTok", mas a página e o vídeo continuam funcionando. |
| `tiktok()` ou `youtube()` devolve "página sem dados" | Abra o vídeo no navegador e leia os números na tela (`get_page_text`). Se nem assim aparecer, pule o vídeo e anote. |
| Tema do `/discover/` cai em `/explore` | O tema não existe. Tente outra palavra (com hífen) ou vá pelos perfis. |
| Vídeo não carrega (`Nenhum vídeo na página`) | Espere 3 s, role um pouco e rode de novo. Se for a terceira vez, use só os números e a capa e diga na ficha que as cenas não foram vistas. |
| A página pede login para ver o vídeo | Não faça login. Pule e anote "pede login". |
| A ferramenta recusa um endereço (API interna, por exemplo) | Não tente contornar. Use só a página pública. |

## Passo 4. A ficha de cada vídeo
Preencha a ficha do `modelo-nota.md` para cada vídeo aprovado, começando pela **plataforma**. Os campos que mais importam agora são os quatro problemas da Solara:
- **Transição:** corte seco, corte escondido no movimento (mão passa na frente, peça cobre a câmera, giro), fusão ou tomada única. Diga **como o corte casa com o movimento**.
- **Enquadramento:** onde está a câmera (de cima, de frente, na altura da peça), se fica parada, se a peça está no centro, quanto da tela ela ocupa e se o centro se mantém entre os cortes.
- **Fonte:** qual parece (as do próprio Instagram ou TikTok: Clássico, Moderno, Máquina de escrever, Forte, Elegante, Literatura, Pôster etc.), o peso, o tamanho em relação à tela e se vai em caixa alta ou baixa.
- **Legibilidade sem cartão nem gradiente:** cor, contorno, sombra, posição (sobre área escura ou lisa da cena), tamanho e quanto tempo fica.

Seja concreto e conte. Exemplos: "3 cortes em 23 s, todos quando a mão sai do quadro"; "texto branco pequeno, 2 linhas, no centro, sombra leve".

## Passo 5. A Receita para a Solara
No fim da nota, transforme o que se repetiu (de preferência nas três plataformas) em decisões para o próximo vídeo. Uma linha por item, com o porquê vindo das fichas:
- **Fonte:** 1 ou 2 fontes concretas de licença livre (Google Fonts), com o peso. Equivalentes livres das fontes do Instagram (fonte: Kapwing):

  | Fonte do Instagram | Equivalente livre |
  |---|---|
  | Clássico | Instrument Sans |
  | Moderno | Gabarito |
  | Máquina de escrever | Courier Prime |
  | Forte | Racing Sans One |
  | Elegante | Antic Didone |
  | Literatura | Cormorant |
  | Pôster | Gravitas One |
  | Squeeze | Fjalla One |
  | Signature | Marck Script |
  | Bubble | Coiny |
- **Cores do texto** e como ficam legíveis sem cartão e sem gradiente.
- **Jeito de cortar:** quantos cortes e onde esconder o corte.
- **Jeito de enquadrar e centralizar:** câmera parada, de cima ou de frente; a peça no mesmo ponto em todas as tomadas.
- **Duração e gancho do primeiro segundo.**
- **O que não adotar**, e por quê: urgência, preço como gancho, pessoa gerada por IA, celebridade, afiliado.

O que pode e o que não pode mudar:
- Nos **Reels**, a fonte e algumas cores podem sair do visual da marca. É uma exceção autorizada pela Stephanie em 2026-11-30, anotada em "Gosto da Stephanie".
- Continuam valendo:
  - o **logo oficial** (arquivos de `madame-solara/identidade-visual/logos-e-elementos/`, nunca redesenhado);
  - **emoji no estilo do iPhone**;
  - as regras de texto da marca: sem urgência ("corre", "últimas unidades"), sem prometer troca, nada inventado (preço, prazo, número de vendas), sem telefone, sem "exclusiva" ou "autoral", sem travessão.
- Ideias que dependem de material novo (vídeo no provador, cliente real, modelo): diga que precisam de filmagem da Stephanie e anote em "Pendências da Solara".

## Passo 6. Entregar
1. Salve a nota em `vault/Madame Solara/Referências/AAAA-MM-DD-<tema>.md` (crie a pasta se não existir).
2. Atualize `perfis.md` com os perfis e canais novos que renderam.
3. Acrescente os ganchos dos vídeos aprovados em `vault/Madame Solara/Banco de ganchos.md`: uma linha na tabela ranqueada (na posição certa pela conta) e, se for um jeito novo de abrir, um molde com exemplo no jeito Solara.
4. Ideias para depois vão em `vault/Madame Solara/Pendências da Solara.md` (lista única), não na nota.
5. Para a Stephanie: mostre 2 ou 3 folhas de quadros das referências mais fortes e diga, em frases curtas, as 3 lições e a receita. Sem números demais na conversa: os números ficam na nota.

## Desculpa × Realidade
| Desculpa para pular uma regra | Realidade |
|---|---|
| "Esse vídeo tem 7 milhões, entra na lista." | Número alto sem comparar com os seguidores e com a mediana do perfil não prova nada. O da Frankies com 7,3 mi era a Jennie (celebridade), e o da PANŌ com 1,5 mi tinha 8 curtidas (anúncio). |
| "Fazer login mostraria mais coisa." | A regra é sem login. O que é público basta para 9 a 12 referências: Popular e áudio no Instagram, `/discover/` no TikTok, busca de Shorts no YouTube. |
| "O TikTok não deixa buscar, então fico só no Instagram." | A busca do TikTok não funciona, mas o `/discover/<tema>` e a página de cada vídeo funcionam sem login. |
| "Copio a frase dela, é só adaptar uma palavra." | Frase, arte e música são de quem fez. A receita descreve o jeito; a frase da Solara é nova. |
| "Descrevo o vídeo pela legenda, não preciso ver as cenas." | Os problemas da Solara (fonte, cortes, centro) só aparecem nos quadros. Sem folha de quadros não há ficha. |
| "Vou guardar o vídeo para ver depois." | Só folhas de quadros pequenas e só na pasta que não vai para o GitHub. O link basta. |
| "O fundo é IA, mas o enquadramento é ótimo." | Pode citar o enquadramento, avisando que é IA. Pessoa gerada por IA não entra em peça da Solara. |
| "Marca grande sempre tem a melhor referência." | Para o caso da Solara, quem mais ensinou foram lojas pequenas filmando com celular e câmera parada (de 37× a 180× os seguidores, nas três plataformas). |

## Sinais de alerta
- O dono do vídeo é outro perfil: é colaboração ou repostagem, e as views não são do perfil que você está olhando.
- Legenda com "#publi", "clique em COMPRAR", "comenta EU QUERO", cupom ou preço como chamada: o número pode vir do anúncio, do afiliado ou do sorteio.
- Canal pequeno com milhão de views e menos de 1% de curtidas: anúncio.
- Inscritos que parecem pequenos demais para as views. Confira se o texto dizia "milhões": o ajudante já entende "6,36 milhões de inscritos", mas confira à mão quando a conta parecer boa demais.
- A duração medida pelo ajudante não bate com a da página: a folha é de outro vídeo.
- Todas as referências de uma plataforma só, muitas do mesmo perfil ou só marcas grandes.
- A receita pede algo que quebra regra da marca (urgência, troca, telefone) só porque "funcionou lá".
- A ficha não diz nada sobre fonte, cortes, centro e legibilidade.
- Arquivo de imagem de outro perfil fora de `Referências/quadros/`.

## Conferência final (só marque com a prova na mão)
- [ ] Há referências das três plataformas (ou a nota diz por que uma ficou de fora) e cada ficha diz de onde veio.
- [ ] Cada vídeo da nota tem link, views, seguidores ou inscritos e a conta (× seguidores ou × mediana), feita a partir do que a página mostrou.
- [ ] Os do YouTube têm a porcentagem de curtidas conferida (1% ou mais).
- [ ] Abri a folha de quadros de cada vídeo aprovado, com a duração batendo, e escrevi a ficha olhando para ela.
- [ ] Os descartados estão listados com o motivo.
- [ ] A Receita responde aos problemas que motivaram a pesquisa, com fonte de licença livre, cor, corte, enquadramento e legibilidade.
- [ ] Nenhuma frase, arte ou música copiada; nenhum telefone, nome de cliente ou dado pessoal na nota.
- [ ] As imagens estão só em `Referências/quadros/` e o `git check-ignore` confirma que a pasta não vai para o GitHub.
- [ ] `perfis.md` e o "Banco de ganchos" atualizados; ideias para depois anotadas em "Pendências da Solara".
