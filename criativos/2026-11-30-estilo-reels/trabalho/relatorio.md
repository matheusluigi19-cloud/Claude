SITUAÇÃO: PRÉVIA PRONTA

**Os começos dos 2 Reels escolhidos estão refeitos, cada um num estilo do cardápio, com os roteiros da v2.** O teste 2 ("Regras da madame") ficou de fora e voltou exatamente como estava na v2.

| Reels | Estilo | Quadros | Rascunho em vídeo |
|---|---|---|---|
| "Você pediu uma peça... Sim, madame." | 7.4, frase em arco para cima | `criativos/2026-11-30-reels-como-chega/_previa/previa-v3.jpg` | `criativos/2026-11-30-reels-como-chega/_previa/reels-rascunho-v3.mp4` (10,6 s) |
| Recado de Natal | 6.2, rabisco à mão em azul do mar | `criativos/2026-11-30-reels-presente/_previa/previa-v3.jpg` | `criativos/2026-11-30-reels-presente/_previa/reels-rascunho-v3.mp4` (7,8 s) |

**Perguntar à Stephanie, uma coisa por vez:**
1. "Refiz o começo dos 2 vídeos que você escolheu, com o mesmo roteiro: sem fundo atrás das frases, letra mais cheia, cortes suaves e a ecobag sempre no centro. Aprova para eu fazer os finais?"
2. Depois: "Algum dos dois vai ter narração, uma voz lendo as frases? Ou os dois ficam só com a música que você escolher no Instagram?"

O detalhe de cada um (cena por cena, o que falta) está no `trabalho/relatorio.md` de cada pasta.

## O que mudou no acabamento (as 4 reclamações dela na v2)
| Ela reclamou | Como ficou |
|---|---|
| gradiente e cartão atrás do texto | nenhum fundo: letra escura (cacau ou azul fundo) direto na parede clara, acima da ecobag |
| fonte fina e engessada | Libre Caslon Condensed em peso 600 (arco) e Caveat em negrito (à mão), no lugar da Italiana |
| cortes bruscos | fusão de 0,4 s entre as tomadas, sem escurecer, sempre no fim de um gesto |
| vídeo descentralizado | o vídeo é estabilizado num quadro fixo: a ecobag fica no centro e do mesmo tamanho do começo ao fim |

## Escolhas dela, anotadas
- Curvas do PDF: 7.4 e 7.6. Cardápio aprovado: 2.2 (minúsculo), 6.2, 7.1, 7.4, 7.6, 8.3 e 13.1. Anotado no guia `trabalho/estilo-reels.md`.
- Roteiros: só os 2 de que ela gostou ("Recada de natal e Você pedir uma peça"). Já estava anotado em "Gosto da Stephanie".
- Pedido de cortes suaves: virou regra no guia, no `ferramentas/reels/estilos.md` e na skill `reels-solara` (fusão curta de 0,3 a 0,5 s sem escurecer, no lugar do "corte seco" que estava escrito antes).

## O que mudou no kit, na skill e no checklist
- `ferramentas/reels/estilos.md`: acabamento fixo, cardápio aprovado (com o HTML de cada estilo), rodízio e "Onde cada estilo já foi usado" (agora só os 2 testes).
- `ferramentas/reels/modelo/assets/estilos.css`, fontes e emojis do iPhone; `ferramentas/reels/desenhos.py` (seta em onda, círculo, risco, brilhos, frase em arco e em onda, faixas); o modelo e o `novo-reels.py` já trazem tudo.
- **Ferramenta nova:** `ferramentas/reels/montar-base.py`. Monta o vídeo de base com a câmera travada, o mesmo recorte e a mesma escala em todas as tomadas, fusão curta entre elas, câmera lenta quando pedir e borrão no telefone da ecobag. Citada no `estilos.md` e na skill.
- Skill `reels-solara`: aponta para o cardápio, o acabamento fixo, o rodízio e a ferramenta nova.
- `ferramentas/checklist-marca.md`: seção da exceção dos Reels.

## O que conferi
- Abri os quadros de cada cena e quadros no meio das fusões: a ecobag não pula; texto e emojis sem encostar nas alças nem no QR code; nada nos 250 px de cima nem nos 340 px de baixo.
- Telefone da ecobag: recortes ampliados dos dois rascunhos em vários instantes; nenhum número dá para ler. Sem rosto nos trechos usados.
- Texto sem urgência, preço, troca, travessão ou WhatsApp.
- Rascunhos no ffprobe: 1080 × 1920, 30 fps, 10,63 s e 7,83 s, iguais à duração do projeto.

## Atenção
- Os avisos da chefe ("espere antes de começar os testes") chegaram depois que eu já tinha montado os 3. Refiz os 2 escolhidos com os roteiros da v2 e devolvi o teste 2 ao estado da v2 (página, vídeos, relatório e script, iguais aos de antes).
- O sincronizador do Obsidian enviou ao GitHub, sozinho, versões intermediárias destes arquivos (ele sobe o vault a cada 10 minutos). Eu não enviei nada.
- Recado de Natal: o 😅 veio do roteiro da v2; se ela quiser só emojis do tema, troco por 🌊.
- Nos dois vídeos, a etiqueta da peça (com a marca do tecido) aparece quando a peça sai do saquinho. É a peça real; não borrei.
- Finais (fecho com logo e "Você é o seu padrão!"), capas, legendas e os MP4 finais vêm depois da aprovação.
- Não mexi no `DESIGN.md` nem na skill `referencias-solara`.
