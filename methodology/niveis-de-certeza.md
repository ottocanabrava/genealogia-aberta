# Níveis de certeza

Cada ligação e cada acontecimento leva um destes níveis, no campo `nivel`.

| Nível | Use quando | Exemplo inventado |
|---|---|---|
| `fato_documentado` | Li o papel, ele diz isso, e a evidência está ligada | O casamento diz "Bento, filho de Simão Jatobá" |
| `relato_familiar` | Um parente que conviveu contou | A neta conta que a avó se chamava Rita |
| `evidencia_indireta` | Papéis apontam, nenhum afirma por inteiro; ou só o índice foi lido | O índice do casamento dá os pais, a imagem não foi vista |
| `inferencia` | Dedução minha a partir de dados firmes | Se Ana é filha de João e irmã de Pedro, João é pai de Pedro |
| `hipotese` | Explicação possível, com teste definido | Os dois Bentos talvez sejam um só |
| `contraditoria` | As fontes dizem coisas diferentes e não foi resolvido | Dois registros dão pais diferentes |
| `nao_confirmada` | Está em algum lugar, ninguém conferiu | Veio da árvore coletiva |
| `desconhecida` | Não se sabe. Deixe o campo vazio e abra uma pergunta | Pai não citado |

## Regras
1. `fato_documentado` sem evidência ligada é erro: `ga.py validar` recusa.
2. Só pessoas sobem o nível, com evidência nova e justificativa escrita. Nada sobe por repetição.
3. Se o papel cala, o campo fica vazio. Pai omitido em vários registros também é informação.
4. No texto do livro, o nível aparece na frase: "o registro diz", "a família conta", "é possível que".
