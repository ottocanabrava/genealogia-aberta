# Genealogia Aberta

Framework aberto para pesquisa genealógica, investigação documental, análise de fontes e preservação da história familiar.

Serve para quem está começando e para o caso difícil: diz onde procurar, como saber se o papel prova o que parece provar, e como guardar tudo sem se perder.

## Como isto começou
Quando comecei a pesquisar a minha família, há alguns anos, eu não sabia nada. Me empolguei com o FamilySearch e fui subindo a árvore, até travar. E agora?

Na minha família não tinha muita história contada sobre o passado, como em outras. Então tive que aprender quebrando a cabeça:

- **O lugar mudava de nome.** Gastei horas procurando no lugar errado, porque na época a cidade se chamava outra coisa e os papéis estavam no arquivo de outra igreja.
- **Nem tudo está no índice.** Passei muitas horas caçando, página por página, registro que ninguém tinha indexado.
- **Até o órgão do censo era outro.** Antes do IBGE, era a Diretoria Geral de Estatística. Sem saber disso, eu nem sabia o que procurar.
- **Ler era difícil.** Letra de escrivão antigo se aprende aos poucos.
- **Ligar funciona.** Em cidade pequena, um telefonema ou um e-mail para o cartório já pode trazer informação. Tem muita gente solícita.
- **Contar puxa lembrança.** Quando a família lê a história, alguém diz: "nossa, bem que falavam disso". De um antepassado marinheiro, só se sabia por cima que ele tinha sumido com um navio na Segunda Guerra. Um ou outro conhecia a história, ninguém sabia a extensão. De outro parente, os jornais antigos traziam um enredo inteiro de golpes que a família nem imaginava.
- **Ninguém pesquisa sozinho.** Achei parentes porque alguém, em outro lugar, leu um papel e cadastrou a família. Hoje faço o mesmo.

Por isso este projeto não para na árvore. Ele também organiza o que se descobre numa história que a família consegue ler.

Gastei mais horas do que precisava, mas aprendi muito. Quando vi que o jotage0410 tinha publicado o [Genealogia Brasil](https://github.com/jotage0410/genealogia-brasil), pensei: vou colocar aqui também como eu tenho feito. Tomara que poupe umas cabeçadas a você.

## Colabore também
É um hobby muito legal, e vive de colaboração. Quando você já estiver lendo bem, ajude a indexar: tem um aplicativo do FamilySearch para isso, rápido, quase um jogo. E, se achar um documento de gente que ainda não está lá, cadastre a família e diga de onde veio. Alguém vai achar um parente por sua causa. O [guia para colaborar](research-guides/colaborar.md) mostra como.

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
Seis programas de apoio e parte do catálogo de fontes vieram do [Genealogia Brasil](https://github.com/jotage0410/genealogia-brasil), de jotage0410 e colaboradores. O que é de lá e o que mudou está em [reference-project](reference-project/README.md). Licença [MIT](LICENSE).
