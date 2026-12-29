# Registro de pesquisas

Toda busca é anotada em `research-log/searches.jsonl`, achando ou não. É o que evita refazer o mesmo trabalho.

## O que "negativo" quer dizer
> Não foi localizado, com estes termos, nesta coleção, neste dia.

Não quer dizer que o documento não existe. Por isso há quatro resultados:

| Resultado | Quando |
|---|---|
| `encontrado` | Achou algo que serve; diga o quê |
| `negativo` | A busca funcionou e não trouxe nada |
| `inconclusivo` | Trouxe coisa demais, homônimos, ou texto ruim |
| `falhou` | O site não respondeu, bloqueou, não abriu. **Não conta como pesquisado** |

## Campos
| No arquivo | O que é |
|---|---|
| `pessoas`, `objetivo` | Quem e o que se queria achar |
| `data` | Dia da busca |
| `colecao_atualizada_em`, `colecao_indexada_em` | Dia em que a coleção mudou, se o site disser. Ficam separados do dia da busca |
| `lugar`, `periodo` | Onde e quando o documento teria sido feito |
| `onde`, `colecao`, `tipo_documento` | Instituição ou site, fundo, e que papel se procurava |
| `termos`, `variacoes`, `filtros` | O que foi digitado, exatamente |
| `resultado`, `achado`, `evidencias` | O que deu |
| `imagens_vistas` | Em livro folheado: quais imagens foram lidas, como `1-40, 85-92` |
| `controle` | Teste com um nome que se sabe que está lá. Sem ele, o zero vale pouco |
| `limitacoes`, `restricoes` | Texto ruim, anos faltando, imagem fechada |
| `observacoes`, `proximos` | O resto, e para onde ir depois |
| `rever_em`, `rever_porque` | Quando refazer e por quê |
| `detalhe` | `resumo` quando a anotação veio de um relatório antigo, sem os termos exatos |

## Antes de buscar
`ga.py ja-pesquisei ARQUIVO "Nome" --onde "Hemeroteca"`. O programa recusa registrar busca idêntica sem motivo em `observacoes`.

## Voltar ao trabalho
`ga.py retomar ARQUIVO "Nome"` junta perguntas, hipóteses, contradições, buscas e o próximo passo daquela pessoa. Sem nome, mostra o arquivo todo.

## Quando refazer
`ga.py reavaliar ARQUIVO` monta a fila, com o motivo de cada uma:

| Aconteceu | Como o programa sabe |
|---|---|
| A coleção ganhou documentos ou índice | `colecao_atualizada_em` ou `colecao_indexada_em` depois da busca |
| Surgiu grafia ou sobrenome novo | `variantes` da pessoa que não foram tentadas naquele lugar |
| A busca falhou | `resultado: falhou` |
| Lugar mais preciso, período maior, hipótese nova, documento novo | Quem descobre põe `rever_em` e `rever_porque` na busca antiga |
