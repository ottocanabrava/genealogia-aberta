---
name: atlas
description: Gera o Atlas Familiar, a página de entrada do arquivo e as histórias em etapas. Use quando pedirem para ver a árvore, o mapa ou a linha do tempo, montar uma narrativa, apresentar ou mandar a história para a família.
---

1. Leia o [guia do Atlas](../../docs/atlas.md). Arquivo novo: `python3 scripts/atlas.py comecar ARQUIVO`, só com o que a pessoa já sabe.
2. Ver: `python3 scripts/atlas.py gerar ARQUIVO`. Diga onde está o `index.html`.
3. História: `sugerir`, escolha com a pessoa, `--gravar`. Reescreva cada etapa como [biógrafo](../../agents/biografo.md), com as [regras editoriais](../../editorial/regras.md). Contexto da época vem do [pesquisador contextual](../../agents/pesquisador-contextual.md) e leva fonte.
4. Mostre as etapas e as lacunas. **Só a pessoa aprova.** Não rode `--aprovar` nem `aprovar` sem o sim dela.
5. Mandar para alguém: gere com `--para familia` ou `--para publico`, mostre o que ficou de fora e peça que ela leia antes. Não mude `acesso` por conta própria.

Nunca invente foto, rosto, rota ou acontecimento. Imagem ilustrativa leva `ilustrativa: true`. Não publique nem hospede sem o sim explícito.
