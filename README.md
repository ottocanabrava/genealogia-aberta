# Genealogia Aberta

Framework aberto para pesquisa genealógica, investigação documental, análise de fontes e preservação da história familiar.

Serve para quem está começando e para o caso difícil: diz onde procurar, como saber se o papel prova o que parece provar, e como guardar tudo sem se perder.

## Por que este projeto existe
Eu pesquiso a história da minha família há alguns anos. Muito do que está aqui vem dessa experiência e das cabeçadas que dei no caminho.

Aí encontrei o [Genealogia Brasil](https://github.com/jotage0410/genealogia-brasil), do jotage0410, e pensei: vou colocar aqui também como eu tenho feito. O projeto dele foi a inspiração e o ponto de partida. Este é o meu jeito de pesquisar, organizado para outras pessoas usarem e adaptarem.

## Três ideias
1. **Cada parentesco tem uma prova, ou diz que não tem.** Fato, inferência e hipótese nunca se misturam.
2. **Busca que não achou nada também se anota.** Senão alguém refaz. E zero não prova que não existe.
3. **A sua família não fica aqui.** O método é público. O arquivo é seu, em outra pasta.

## Comece
```
git clone https://github.com/ottocanabrava/genealogia-aberta
cd genealogia-aberta
python3 scripts/ga.py iniciar ../private-family-archive
python3 scripts/fontes.py buscar --uf SP --municipio Santos --tipo obito
```
Com o Claude Code, abra a pasta e diga: "quero pesquisar minha família". Veja a [instalação](docs/instalacao.md).

## O que tem
| Pasta | O quê |
|---|---|
| [methodology](methodology/README.md) | padrão de prova, níveis de certeza, homônimos |
| [research-guides](research-guides/README.md) | como procurar cada tipo de papel |
| [sources](sources/README.md) | catálogo de fontes e os cartórios do país |
| [workflows](workflows/README.md) | investigação em 19 passos, migração, revisão |
| [agents](agents) e [skills](skills) | oito papéis e seis rotinas para o Claude |
| [editorial](editorial/README.md) e [templates](templates) | livro da família, sem inventar |
| [scripts](scripts) e [schemas](schemas) | programas e formato dos dados |
| [docs](docs/arquitetura.md) | arquitetura, [automação](docs/automacao.md), [limitações](docs/limitacoes.md) |
| [tests/example-archive](tests/example-archive) | arquivo de uma família inventada, para ver como fica |

## Créditos
Inspirado no [Genealogia Brasil](https://github.com/jotage0410/genealogia-brasil), de jotage0410 e colaboradores. O que veio de lá está em [reference-project](reference-project/README.md). Licença [MIT](LICENSE).
