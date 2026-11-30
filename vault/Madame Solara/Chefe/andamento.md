# Andamento da chefe

## Testes de Reels do unboxing (parados, esperando referências novas)
Pedido (2026-11-30): "Faça alguns testes, coloquei um video na pasta material, teste varias ideias". Vídeo: `Material para criação/IMG_7553.MOV` (unboxing da embalagem Solara, peça marrom).

| Teste | Pasta | Situação |
|---|---|---|
| 1. "Você pediu uma peça... Sim, madame." | `criativos/2026-11-30-reels-como-chega/` | versão 2 recusada |
| 2. "Regras da madame" | `criativos/2026-11-30-reels-detalhes/` | versão 2 recusada |
| 3. Recado de Natal (lista riscada, emoji do iPhone) | `criativos/2026-11-30-reels-presente/` | versão 2 recusada |

Histórico: versão 1 recusada (cartão creme atrás do texto, texto simples). Versão 2: a Stephanie não gostou de nenhum vídeo, "não por conta das ideias ou roteiro em si" (ideias e roteiros agradaram). Reclamou do gradiente atrás do texto, da fonte muito fina e engessada, dos cortes bruscos e malfeitos e de vídeos descentralizados. Para Reels, liberado mudar a fonte e algumas cores (ver "Gosto da Stephanie").

Decisão (2026-11-30): antes de refazer, criar uma skill de pesquisa de referências virais de moda feminina e usar o resultado como base. Ao retomar uma peça: abrir uma etapa nova `reels-solara` com "Leia `<pasta>/trabalho/relatorio.md` e continue esta peça:" + as reclamações acima + as referências novas. As conversas antigas dos três testes foram limpas.

## Em andamento
| Trabalho | Conversa | Situação |
|---|---|---|
| Pesquisa de skills (vídeo, Instagram, foto; depois roteiro) | pesquisa-skills, `local_1fe3fca6-62ad-455f-9272-78180cfadbe9` | pronta (vídeo e roteiro) em `vault/Madame Solara/Pesquisa de skills (2026-11-30).md`; mostrada; as 13 recomendadas foram instaladas em 2026-11-30 ("Instala as recomendadas") e anotadas em "Skills instaladas" |
| Skill de pesquisa de referências virais (`referencias-solara`) + primeiro uso | skill-referencias, `local_b7453196-e1b8-4a33-baed-cc24ae17bd21` | criando; relatório em `vault/Madame Solara/Chefe/relatorio-skill-referencias.md` |

Também em 2026-11-30: a pasta `Material para criação/` saiu da sincronização com o GitHub (o vídeo tem 185 MB, acima do limite).

## Próximos passos (gravado antes de limpar a chefe, 2026-11-30)
1. **Quando a skill-referencias avisar:** ler `vault/Madame Solara/Chefe/relatorio-skill-referencias.md` e a nota de referências em `vault/Madame Solara/Referências/`, abrir as imagens e conferir. Mostrar ao usuário as 3 lições mais fortes e a "Receita para a Solara". Já foi mandado para ela (na fila): a skill tem que buscar no Instagram, no TikTok e no YouTube ("a skill de referencias virais tem que buscar no instagram, tiktok e youtube"), 3 ou 4 referências de cada.
2. **Pergunta em aberto ao usuário:** "Coloco o jeito de assistir vídeos (skill `watch-video`) dentro da pesquisa de referências virais?" Contexto: testado em 2026-11-30, funciona aqui (yt-dlp abriu um Reels público da Usee Sirena sem login; ffmpeg, Python 3.12 e Whisper instalados). Modos transcrição e visual funcionam; o multimodal não (falta a chave do Gemini, cai para o Claude olhando quadros). TikTok e Instagram às vezes pedem login. Se ele disser sim: mandar para a skill-referencias (`local_b7453196-e1b8-4a33-baed-cc24ae17bd21`) incluir a `watch-video` no passo de análise (modo visual), sem precisar da chave.
3. **Depois das referências:** refazer os 3 testes de Reels (tabela acima) em etapas novas `reels-solara`, usando as referências e as skills novas (hyperframes-registry para texto animado, ffmpeg-skill para cortes e enquadramento, beat-sync, skills de roteiro). Depois perguntar qual a Stephanie prefere e se terá narração.

Regra pedida pelo usuário (2026-11-30): a chefe tem que se limpar quando a conversa crescer, sem esperar, e lembrar de tudo pelas notas ("Vc não está dando /clear com a conversa grande, tem que ter a limpeza pra não consumir muito token e vc tem que lembrar de tudo depois").
