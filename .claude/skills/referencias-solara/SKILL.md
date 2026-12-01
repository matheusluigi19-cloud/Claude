---
name: referencias-solara
description: Pesquisa de referências virais de moda feminina, moda praia e resort para a Madame Solara, com ficha de cada Reels e uma receita do que adotar no próximo vídeo. Use quando a Stephanie (ou a conversa chefe) pedir "pesquisa referências", "o que está viralizando", "Reels virais de moda", "analisa esse perfil", "me traz ideias de outros perfis", "trend de moda", "referência para o Reels", "como os outros fazem", "o que as lojas pequenas estão postando", ou mandar o link de um Reels ou TikTok de outro perfil para entender por que funcionou. Use também antes de refazer um Reels recusado por acabamento (fonte, texto, cortes, enquadramento).
---

# Referências virais para a Solara

Esta skill acha Reels de moda feminina que **comprovadamente** foram muito vistos, olha cena por cena como foram feitos e devolve uma receita prática para o próximo vídeo da Solara. Ela existe porque as ideias da Solara agradam, mas o acabamento (fonte, texto, cortes, enquadramento) ainda não. A pesquisa tem de mostrar **como quem viraliza resolve esses pontos**, com prova (link, números e folha de quadros), e nunca virar cópia.

O resultado é uma nota em `vault/Madame Solara/Referências/AAAA-MM-DD-<tema>.md`. O modelo da nota está em `modelo-nota.md` (nesta pasta); os perfis que já renderam bem estão em `perfis.md`; o ajudante que lê as páginas está em `ajudante-navegador.js`.

## Antes de começar
1. Leia `vault/Madame Solara/Gosto da Stephanie.md` (o que ela recusou e por quê) e, se houver, a última nota de `vault/Madame Solara/Referências/` e o relatório da peça que motivou a pesquisa. A pesquisa responde a uma pergunta; escreva-a em uma linha no topo da nota. Exemplo: "Como lojas pequenas deixam o texto legível sem cartão nem gradiente?"
2. Leia a skill `anthropic-skills:built-in-browser` (o navegador embutido, ferramentas `mcp__Claude_Browser__*`).
3. Se o pedido traz um link de Reels ou perfil, comece por ele e use o resto da skill para achar mais 5 a 7 parecidos.

## Regras (valem sempre)
- **Só conteúdo público, sem login.** Nunca faça login, siga, curta, comente, salve ou mande mensagem. Feche o aviso de cadastro (o X do quadro) e siga.
- **Só o que a página mostra.** Leia a página e o HTML público dela (`fetch` da própria página do Reels ou do perfil). Nada de API interna do Instagram, raspador pago ou extensão de terceiros.
- **Tire a receita, não o conteúdo.** Nunca copie arte, frase, música, roteiro inteiro, estampa nem marca d'água de outro perfil. A ficha descreve *como* foi feito; a frase da Solara é sempre nova.
- **Nada de dado pessoal.** Não anote telefone, endereço, nome de cliente nem rosto de ninguém na nota. Perfil comercial pode ser citado pelo @ e pelo link. Se a legenda tiver telefone, não copie.
- **Imagens de outros perfis:** só folhas de quadros pequenas (até uns 120 KB cada), em `vault/Madame Solara/Referências/quadros/`, pasta que não vai para o GitHub. Na nota, prefira o link e a descrição.

## Passo 1. Achar candidatos (comece pelo que mais rende)

| Ordem | Onde | Como | Observação (testado em 2026-11-30) |
|---|---|---|---|
| 1 | **Páginas "Popular" do Instagram** | `instagram.com/popular/<tema>/` (ou `/explore/tags/<tag>/`, que redireciona para lá) | Funciona sem login. Mostra 12 Reels do tema com o @ e as visualizações. Temas que existem: `moda-praia`, `moda-resort`, `embalando-pedidos`. Não existem: `biquini`, `loja-de-biquini`. Tente variações com hífen (`look-de-praia`, `moda-feminina`, `provador`, `unboxing`). |
| 2 | **Página do áudio** | link `/reels/audio/<id>/` de um Reels bom | Funciona sem login. Lista outros Reels com o mesmo áudio e as views: bom para achar lojas pequenas no mesmo formato. |
| 3 | **Perfis-semente** | `instagram.com/<perfil>/reels/` | Lista em `perfis.md`. Atualize a lista no fim de cada pesquisa. |
| 4 | **Trends da semana** | `later.com/blog/instagram-reels-trends/` | Atualizado toda semana; diz o formato, o áudio e para quem serve. Serve para dar nome ao formato e achar a ideia; os Reels de prova vêm do Instagram. |
| 5 | Busca na web | WebSearch | Não acha Reels. Use só para artigos de trend e para fontes. |
| 6 | TikTok | `tiktok.com/@perfil` | A busca do TikTok dá erro sem login, e o Creative Center sem login mostra só 3 itens. Só vale quando ela mandar um link de TikTok. |

Prioridade: **moda praia, moda resort e lojas pequenas que vendem pelo Instagram** (a realidade da Solara). Marcas grandes entram para olhar acabamento, não para copiar produção cara.

## Passo 2. Saber se viralizou de verdade

Carregue o ajudante (`ajudante-navegador.js`; o cabeçalho do arquivo diz como, em duas linhas) e, na grade de Reels do perfil, rode `await __solara.perfil()`. Ele devolve seguidores, mediana de views e, para cada Reels, `xSeguidores` (views ÷ seguidores) e `xMediana` (views ÷ mediana do perfil). Se vier `total: 0`, a grade ainda não carregou ou a página pediu login: espere, role e rode de novo antes de concluir que o perfil não tem Reels.

- **Viralizou** = 3× os seguidores ou mais. Em marca grande (mais de 200 mil seguidores), vale 5× a mediana do próprio perfil.
- Para um Reels achado na página Popular, pegue o dono e a legenda com `await __solara.legenda('<id>')` e os seguidores com o `og:description` de `fetch('/<perfil>/')`.
- **Compare o mais visto com os menos vistos do mesmo perfil.** A diferença entre eles é a lição (no teste: o "como chega" da Usee Sirena fez 4× os seguidores; o chamado com "corre" ficou no fundo).
- **Descarte e anote o motivo** quando as views vierem de fora do vídeo: colaboração com celebridade ou outra marca (o dono do Reels é outro perfil, ou a legenda tem "x" e @ de famoso), sorteio, preço muito baixo como gancho ("R$ 15"), vídeo de afiliado ("clique em COMPRAR"), pessoa ou cenário gerado por IA. Pode citar como contraexemplo, mas não entra na receita.

Meta: de 8 a 10 Reels aprovados, de pelo menos 6 perfis diferentes, com pelo menos metade de lojas pequenas.

## Passo 3. Ver o vídeo cena por cena

Na página do Reels (`instagram.com/<perfil>/reel/<id>/`), carregue o ajudante e:

1. **Cortes:** rode sem `await`, porque um vídeo de 20 s leva perto de 50 s e o navegador corta em 45 s:
   `window.__res=null; __solara.cortes().then(r=>window.__res=r)`
   Na chamada seguinte: `await new Promise(r=>{const f=()=>window.__res?r():setTimeout(f,1000);f()}); JSON.stringify(window.__res)`.
   Vem a duração, os momentos de corte e o tamanho de cada tomada. O detector acha corte seco; fusão, câmera mexendo e troca de peça com a câmera parada quase não aparecem. Confira na folha.
2. **Legenda e áudio:** `await __solara.legenda('<id>')` e `__solara.audio()`.
3. **Folha de quadros:** `await __solara.folha()` (12 quadros espalhados) ou com os tempos que importam (logo antes e logo depois de cada corte, o primeiro segundo e o fim). Depois, `computer` → `screenshot`.
4. **Fonte e texto de perto:** `await __solara.folha([t1, t2], 2, 600)` com dois quadros que tenham texto, e `computer` → `zoom` em `[0, 0, 800, 600]`. O zoom só recorta; para ver a letra grande, o quadro tem de ser desenhado grande.
5. **Guardar:** o screenshot sai num arquivo da pasta de resultados da conversa (o caminho vem na resposta da ferramenta). Copie para `vault/Madame Solara/Referências/quadros/AAAA-MM-DD-<perfil>-<assunto>.jpg` (PNG: converta para JPG).

Vídeo com mais de 60 s: o ajudante usa passos maiores; se mesmo assim demorar, pule os cortes e olhe só a folha. Vídeo longo raramente é a melhor referência.

## Passo 4. A ficha de cada Reels
Preencha a ficha do `modelo-nota.md` para cada Reels aprovado. Os campos que mais importam agora são os quatro problemas da Solara:
- **Transição:** corte seco, corte escondido no movimento (mão passa na frente, peça cobre a câmera, giro), fusão, ou tomada única. Diga **como o corte casa com o movimento**.
- **Enquadramento:** onde está a câmera (de cima, de frente, na altura da peça), se fica parada, se a peça está no centro, quanto da tela ela ocupa e se o centro se mantém entre os cortes.
- **Fonte:** qual parece (as do próprio Instagram: Clássico, Moderno, Máquina de escrever, Forte, Elegante, Literatura, Pôster etc.), peso, tamanho em relação à tela, caixa alta ou baixa.
- **Legibilidade sem cartão nem gradiente:** cor, contorno, sombra, posição (sobre área escura ou lisa da cena), tamanho, quanto tempo fica.

Seja concreto e conte: "3 cortes em 23 s, todos quando a mão sai do quadro", "texto branco pequeno, 2 linhas, no centro, sombra leve".

## Passo 5. A Receita para a Solara
No fim da nota, transforme o que se repetiu em decisões para o próximo Reels. Uma linha por item, com o porquê vindo das fichas:
- **Fonte:** 1 ou 2 fontes concretas de licença livre (Google Fonts), com o peso. Equivalentes livres das fontes do Instagram (fonte: Kapwing): Clássico → Instrument Sans; Moderno → Gabarito; Máquina de escrever → Courier Prime; Forte → Racing Sans One; Elegante → Antic Didone; Literatura → Cormorant; Pôster → Gravitas One; Squeeze → Fjalla One; Signature → Marck Script; Bubble → Coiny.
- **Cores do texto** e como ficam legíveis sem cartão e sem gradiente.
- **Jeito de cortar** (quantos cortes, onde esconder o corte).
- **Jeito de enquadrar e centralizar** (câmera parada, de cima ou de frente; a peça no mesmo ponto em todas as tomadas).
- **Duração e gancho do primeiro segundo.**
- **O que não adotar**, e por quê (urgência, preço como gancho, pessoa gerada por IA, celebridade).

O que pode e o que não pode mudar:
- Nos **Reels**, a fonte e algumas cores podem sair do visual da marca (exceção autorizada pela Stephanie em 2026-11-30, anotada em "Gosto da Stephanie").
- Continuam valendo: o **logo oficial** (arquivos de `madame-solara/identidade-visual/logos-e-elementos/`, nunca redesenhado), **emoji no estilo do iPhone**, e as regras de texto da marca: sem urgência ("corre", "últimas unidades"), sem prometer troca, nada inventado (preço, prazo, número de vendas), sem telefone, sem "exclusiva" ou "autoral", sem travessão.
- Ideias que dependem de material novo (vídeo no provador, cliente real, modelo): diga que precisam de filmagem da Stephanie e anote em "Pendências da Solara".

## Passo 6. Entregar
1. Salve a nota em `vault/Madame Solara/Referências/AAAA-MM-DD-<tema>.md` (crie a pasta se não existir).
2. Atualize `perfis.md` com os perfis novos que renderam.
3. Ideias para depois vão em `vault/Madame Solara/Pendências da Solara.md` (lista única), não na nota.
4. Para a Stephanie: mostre 2 ou 3 folhas de quadros das referências mais fortes e diga, em frases curtas, as 3 lições e a receita. Sem números demais na conversa; os números ficam na nota.

## Desculpa × Realidade
| Desculpa para pular uma regra | Realidade |
|---|---|
| "Esse Reels tem 7 milhões, entra na lista." | Número alto sem comparar com os seguidores e com a mediana do perfil não prova nada. O da Frankies com 7,3 mi era a Jennie (celebridade): não ensina nada para uma loja pequena. |
| "Fazer login mostraria mais coisa." | A regra é sem login. O que é público (Popular, áudio, perfil, Reels) basta para 8 a 10 referências. |
| "Copio a frase dela, é só adaptar uma palavra." | Frase, arte e música são de quem fez. A receita descreve o jeito; a frase da Solara é nova. |
| "Descrevo o vídeo pela legenda, não preciso ver as cenas." | Os problemas da Solara (fonte, cortes, centro) só aparecem nos quadros. Sem folha de quadros não há ficha. |
| "Vou guardar o vídeo para ver depois." | Só folhas de quadros pequenas e só na pasta que não vai para o GitHub. O link basta. |
| "O fundo é IA, mas o enquadramento é ótimo." | Pode citar o enquadramento, avisando que é IA. Pessoa gerada por IA não entra em peça da Solara. |
| "Marca grande sempre tem a melhor referência." | Para o caso da Solara, quem mais ensinou foram lojas pequenas com celular e câmera parada (180× e 106× os seguidores). |

## Sinais de alerta
- O dono do Reels (no `og:description`) é outro perfil: é colaboração, e as views não são do perfil que você está olhando.
- Legenda com "#publi", "clique em COMPRAR", "comenta EU QUERO" ou preço como chamada: o número pode vir do anúncio ou do sorteio.
- Muitas referências do mesmo perfil ou só marcas grandes.
- A receita pede algo que quebra regra da marca (urgência, troca, telefone) só porque "funcionou lá".
- A ficha não diz nada sobre fonte, cortes, centro e legibilidade.
- Arquivo de imagem de outro perfil fora de `Referências/quadros/`.

## Conferência final (só marque com a prova na mão)
- [ ] Cada Reels da nota tem link, views, seguidores e a conta (× seguidores ou × mediana) feita a partir do que a página mostrou.
- [ ] Abri a folha de quadros de cada Reels aprovado e escrevi a ficha olhando para ela.
- [ ] Os descartados estão listados com o motivo.
- [ ] A Receita responde aos problemas que motivaram a pesquisa, com fonte de licença livre, cor, corte, enquadramento e legibilidade.
- [ ] Nenhuma frase, arte ou música copiada; nenhum telefone, nome de cliente ou dado pessoal na nota.
- [ ] As imagens estão só em `Referências/quadros/` e o `git check-ignore` confirma que a pasta não vai para o GitHub.
- [ ] `perfis.md` atualizado; ideias para depois anotadas em "Pendências da Solara".
