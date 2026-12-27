# Estrutura do livro

```
family-book/
  outline.md        plano, ordem e situação de cada capítulo
  chapters/         um arquivo por capítulo: 010-nome.md, 020-nome.md
  people-index.md   índice de nomes
  places-index.md   índice de lugares
  appendices/       documentos transcritos, linha do tempo, mapas
```

Os números vão de dez em dez para caber capítulo novo no meio. Versões ficam no histórico do Git do arquivo privado.

| Tipo de capítulo | Pergunta que ele responde | Mínimo para existir |
|---|---|---|
| Biografia | Que vida foi essa? | três evidências de épocas diferentes |
| Geração | O que mudou entre pais e filhos? | duas biografias |
| Núcleo familiar | Como era esta casa? | casal e filhos com prova |
| Migração | De onde, para onde, por que caminho? | dois lugares provados com data |
| Profissão | Como se vivia deste ofício? | ofício documentado e fonte histórica |
| Cidade ou região | Como era o lugar quando eles estavam lá? | presença provada e fonte histórica |
| Mistério | O que não sabemos, e o que já tentamos? | hipótese com prós e contras |

Linha do tempo: sai de `timelines/events.jsonl`, por `ga.py indices`. Mapa: só pontos com data provada; linha tracejada quando o caminho é suposto, com legenda. Apêndice: transcrição, imagem se puder publicar, e citação.
