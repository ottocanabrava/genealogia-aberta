---
name: arquivo
description: Cria e cuida do arquivo privado da família. Use para começar um arquivo, guardar documentos, importar um acervo antigo, refazer índices, conferir erros ou fazer cópia de segurança.
---

O arquivo da família fica **fora** deste repositório.

| Pedido | Comando ou texto |
|---|---|
| Começar | `python3 scripts/atlas.py comecar ../private-family-archive` |
| Trazer acervo antigo | [migracao.md](../../workflows/migracao.md) |
| Guardar um registro | `python3 scripts/ga.py registrar ARQUIVO people < ficha.json` |
| Importar árvore GEDCOM | `python3 scripts/gedcom.py ARQUIVO arvore.ged` |
| Retomar de onde parou | `python3 scripts/ga.py retomar ARQUIVO "Nome"` |
| Ver famílias que podem se ligar | `python3 scripts/ga.py pontes ARQUIVO "Nome"` |
| Ver leituras em dúvida | `python3 scripts/ga.py duvidas ARQUIVO` |
| Conferir | `python3 scripts/ga.py validar ARQUIVO` |
| Rotina do mês | [manutencao.md](../../workflows/manutencao.md) |

Trabalhe como [arquivista](../../agents/arquivista.md). Original não se edita, não se renomeia e não se apaga.
