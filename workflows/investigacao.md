# Fluxo de investigação

Os 19 passos valem para toda pesquisa. A coluna "Quem" usa os [agentes](../agents).

| # | Passo | Quem | Onde fica |
|---|---|---|---|
| 1 | Escrever a pergunta numa frase | coordenador | `unresolved-questions/` |
| 2 | Consultar o arquivo familiar | coordenador | `indexes/pessoas.md`, `indexes/arvore.md` |
| 3 | Consultar a árvore | coordenador | `relationships/`, `family-tree/` |
| 4 | Ler documentos e evidências que já existem | coordenador | `documents/`, `evidence/` |
| 5 | Consultar as buscas feitas | arquivista | `ga.py ja-pesquisei` e `reavaliar` |
| 6 | Ver hipóteses e contradições | coordenador | `hypotheses/`, `conflicts/` |
| 7 | Dizer o que falta | coordenador | |
| 8 | Escolher a estratégia: que papel responderia? | coordenador | [guias](../research-guides/README.md) |
| 9 | Escolher as fontes | pesquisador documental | [catálogo](../sources/README.md) |
| 10 | Pesquisar | pesquisador documental, contextual | |
| 11 | Registrar todas as buscas, inclusive negativas | quem pesquisou | `ga.py registrar ... searches` |
| 12 | Analisar e cruzar | auditor de fontes | `evidence/`, `conflicts/` |
| 13 | Revisar sem ver a conclusão de quem pesquisou | revisor independente | [revisao-independente.md](revisao-independente.md) |
| 14 | Atualizar a pessoa | arquivista | `people/` |
| 15 | Atualizar relações, **se a prova sustentar** | auditor da árvore | `relationships/` |
| 16 | Registrar o contexto | pesquisador contextual | `historical-context/` |
| 17 | Atualizar a cronologia | arquivista | `timelines/` |
| 18 | Ver se rende história ou capítulo | biógrafo | `hypotheses/clues.jsonl`, `family-book/` |
| 19 | Relatório | coordenador | `reports/` |

No passo 14, anote em `variantes` toda [grafia nova do nome](../research-guides/leitura-de-documentos.md#variações-do-nome) que apareceu.

Os passos 14, 15 e 17 mudam registros: mostre a justificativa, rode `ga.py validar` e deixe zero erros.

## Autonomia
- Não pergunte o que o arquivo já responde. Procure antes, com grafias.
- Não peça licença para tarefa de rotina: buscar, ler, registrar, revisar.
- Falta algo essencial que só a pessoa sabe? Uma pergunta, objetiva, com o motivo.
- **Peça licença sempre para:** commit, push, publicar, mandar mensagem, pagar, criar conta, mexer em árvore coletiva, apagar, unir fichas.
- Código de verificação, senha e pagamento são da pessoa. Site que bloqueia não se contorna: registre `falhou` e siga.

## Devolver
Achou gente que já morreu, com prova, e que não está no FamilySearch? Sugira à pessoa cadastrar, com o texto e a fonte prontos. Veja [colaborar](../research-guides/colaborar.md). Quem cadastra é ela.

## Parar
Pare quando as fontes que mais poderiam mudar a resposta foram vistas, ou quando o que falta só existe em papel. Diga qual dos dois foi.
