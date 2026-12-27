# Descoberta de fontes

Achou um site com registros? Ele só ajuda a próxima pesquisa se ficar no [catálogo](../sources/README.md).

1. **Já existe?** `fontes.py buscar` pelo lugar e pelo tipo. O cadastro também recusa nome ou endereço repetido.
2. **É o endereço legítimo?** Confira se a instituição, o tribunal ou a prefeitura aponta para ele. Site que cobra para "emitir certidão" em nome de cartório costuma ser intermediário: não entra.
3. **Que papéis tem?** Tipos, lugares e anos, com as palavras do próprio site.
4. **Teste o que é permitido:** uma busca, com um nome histórico e público. Não preencha dado da família só para testar.
5. **Em que situação está?**

| `service` | Quer dizer |
|---|---|
| `pesquisa` | dá para procurar e achar o registro no site |
| `folhear` | mostra as imagens, sem busca por nome |
| `pedido` | só recebe pedido de busca ou certidão |
| `institucional` | só informação e contato |

   Botão escrito "busca" que abre um formulário de pedido é `pedido`.

6. **Anote as condições:** cadastro, preço, verificação humana, termos de uso, se aceita programa.
7. **Guarde a ficha:** `fontes.py cadastrar < ficha.json`. Campos em [catalog.json](../schemas/catalog.json). O que você não sabe é `desconhecido`. Nunca suponha.
8. **Ligue** às fontes parentes pelo campo `related`, dos dois lados.
9. **Date:** `discovered` é o dia em que achou; `last_verified`, o dia em que alguém leu a página ou usou a consulta; `last_checked`, o dia em que o programa viu se o endereço responde.
10. **Quem se beneficia?** `fontes.py aproveitar PUB0001 ARQUIVO`. Conte à pessoa e ponha na fila de pesquisas.

Depois, `fontes.py paginas` refaz a lista.

## Cartório por cartório
Comece por `fontes.py cartorios --municipio NOME --uf UF`. A lista oficial dá código, nome e endereço. Para cada um que importa à sua pesquisa, ache o site próprio e faça os passos acima, com o código em `registry_code`. Sem site próprio, use a central do estado ou a nacional.

Não ponha no catálogo nome de oficial, telefone nem e-mail.
