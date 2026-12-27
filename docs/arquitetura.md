# Arquitetura

Dois projetos que não se misturam.

| | Público: `genealogia-aberta` | Privado: `private-family-archive` |
|---|---|---|
| Tem | método, agentes, catálogo, programas, exemplos inventados | pessoas, documentos, buscas, livro |
| Sabe do outro? | não | sim, usa os programas de fora |
| Pode ser publicado? | sim | nunca |

A separação não depende de `.gitignore`: são pastas irmãs, com históricos separados. O `ga.py iniciar` se recusa a criar um arquivo dentro do público. O `ga.py privacidade` procura no público, inclusive no histórico do Git, nomes e números do arquivo privado.

## Dados
Texto simples: um registro por linha, em JSON, conferido por [esquemas](../schemas). Dá para ler sem programa nenhum, comparar versões e consertar à mão.

| Letra | Registro | Letra | Registro |
|---|---|---|---|
| P | pessoa | H | hipótese |
| R | relação | C | conflito |
| F | fonte usada | Q | pergunta |
| D | documento | L | pista de história |
| E | evidência | T | acontecimento |
| S | busca | G | lugar |
| N | história em etapas | PUB | fonte do catálogo público |

A corrente é: documento ou fonte → evidência → relação. `ga.py validar` recusa fato sem evidência e evidência sem fonte.

## Programas
| Programa | Faz | Precisa |
|---|---|---|
| `ga.py` | arquivo da família: criar, registrar, conferir, índices, cópia, privacidade | Python 3.9 |
| `atlas.py` | [Atlas](atlas.md): página da família, entrada, histórias | Python 3.9 e um navegador |
| `fontes.py` | catálogo e cartórios | Python 3.9 |
| `navegador.py` | automação, opcional | Playwright |
| `grafias.py`, `buscar_texto.py`, `pdf_texto.py`, `processo.py`, `matricula.py`, `indice_apeb.py` | apoio, vindos do [projeto de referência](../reference-project/README.md) | Python 3.9; o PDF pede `pdftotext` |
