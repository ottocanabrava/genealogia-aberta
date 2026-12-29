# Projeto de referência

A base deste projeto é a experiência do autor, que pesquisa a própria família há alguns anos. Para organizar e publicar, ele estudou o [Genealogia Brasil](https://github.com/jotage0410/genealogia-brasil), de jotage0410 e colaboradores, licença MIT ([cópia da licença](LICENSE-genealogia-brasil)). Versão estudada: commit `2ed477a`, revista em `06c8649`.

A família inventada que mostra o Atlas, com jornal, foto de época e naufrágio em disputa, fica em [tests/example-archive](../tests/example-archive/README.md).

## O que veio de lá
| Parte | Uso aqui |
|---|---|
| Seis programas em `scripts/`: `grafias.py`, `buscar_texto.py`, `pdf_texto.py` (com `ocr_mac.swift`), `processo.py`, `matricula.py`, `indice_apeb.py` | copiados, com o crédito no alto do arquivo |
| Lista de fontes | 80 fontes do catálogo, marcadas `"origin": "genealogia-brasil"`, com a ficha refeita. As que vieram em 29/12/2026 estão como `nao_verificada` |
| Métodos de busca, leitura e recursos regionais | reescritos nos [guias](../research-guides/README.md) |
| Regras: gente viva não se pesquisa, zero não é ausência, a imagem vale mais que o índice | mantidas na [metodologia](../methodology/README.md) |

## O que foi adaptado
| Lá | Aqui |
|---|---|
| Uma pasta da família dentro do repositório, ignorada pelo Git | dois projetos separados; o público nem conhece o caminho do privado |
| Tabelas em texto | registros com número, esquema e conferência automática |
| Níveis de certeza em palavras | oito níveis fixos, exigidos em cada relação |
| Lista de fontes em Markdown | dados com ficha completa, e a página é gerada |

## O que ficou de fora
- A lista de nomes e o programa que a cuida (`nomes.py`, `arquivos.py`): o arquivo privado e o `ga.py` fazem esse papel.
- O envio de novidades (`novidades.py`) e a árvore em HTML: ótimos lá, sem uso aqui por enquanto. Use o projeto original.

## Lacunas que tentamos cobrir
Padrão de prova formal, revisão independente, histórico de buscas com fila de reavaliação, separação de homônimos, catálogo por lugar, inventário de cartórios, regras para livro e automação com autorização.

Achou uma fonte ou um método novo? Conte lá também.
