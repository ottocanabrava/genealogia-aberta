<img src="docs/imagens/capa.png" alt="Genealogia Aberta. Cada parentesco tem uma prova, ou diz que não tem." width="100%">

# Genealogia Aberta

**Framework aberto para pesquisa genealógica, investigação documental, análise de fontes e preservação da história familiar.**

[Começar](#comece) · [Ver o Atlas](#o-atlas-familiar) · [Como se pesquisa](#como-se-pesquisa) · [Privacidade](#privacidade) · [Colaborar](#colabore-também) · [English](README.en.md)

Você tem um sobrenome, uma foto sem nome no verso, uma avó que mudava de assunto. Aqui está o caminho para chegar aos papéis, saber o que eles provam e contar isso de um jeito que a família queira ler.

<img src="docs/imagens/atlas-historia.png" alt="Tela do Atlas: a história de Rita, com o batismo e o mapa ao lado do texto. Família inventada." width="100%">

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

## O problema
Árvore na internet se copia fácil, e o erro vai junto. O papel fica numa pasta, a busca que não deu em nada ninguém anota, e a história some quando some quem contava. Três ideias seguram isso:

1. **Cada parentesco tem uma prova, ou diz que não tem.** Fato, inferência e hipótese nunca se misturam.
2. **Busca que não achou nada também se anota.** Senão alguém refaz. E zero não prova que não existe.
3. **A sua família não fica aqui.** O método é público. O arquivo é seu, em outra pasta.

## O Atlas Familiar
O arquivo vira um lugar para passear. Comece por uma pessoa, uma cidade, um ano, um papel ou um sobrenome, e vá seguindo. Abre no navegador com dois cliques, sem internet, no computador, no tablet e no celular.

| | |
|---|---|
| <img src="docs/imagens/atlas-arvore.png" alt="Árvore com Rita no centro, os pais acima e a filha abaixo"> **Árvore** que abre um ramo de cada vez. Traço cheio tem prova; pontilhado é hipótese. | <img src="docs/imagens/atlas-trajetoria.png" alt="Mapa da viagem de Simão, de Portugal ao Brasil"> **Mapa** com a trajetória de cada um. Caminho que ninguém provou aparece tracejado. |
| <img src="docs/imagens/atlas-tempo.png" alt="O ano de 1900: quem estava vivo e o que aconteceu"> **Tempo**: escolha um ano e veja quem estava vivo e o que acontecia. | <img src="docs/imagens/atlas-abertura.png" alt="Abertura do Atlas da família inventada"> **Histórias** em etapas, com o documento ao lado, para mostrar na televisão num domingo. |

Toque em "Documentado" ou "Hipótese" em qualquer tela e aparece de onde veio a informação.

Para ver com a família inventada:
```
python3 scripts/atlas.py gerar tests/example-archive
```
Como funciona, como montar uma história e como mandar para os parentes: [guia do Atlas](docs/atlas.md).

## Comece
Precisa só do Python 3.9 ou mais novo.
```
git clone https://github.com/ottocanabrava/genealogia-aberta
cd genealogia-aberta
python3 scripts/atlas.py comecar ../private-family-archive
```
Ele pergunta o nome da família, os sobrenomes e por quem começar. Pode pular o que não souber. No fim, a pasta já tem uma página de entrada e o Atlas.

Depois, ache onde procurar:
```
python3 scripts/fontes.py buscar --uf SP --municipio Santos --tipo obito
```
Com o Claude Code, abra a pasta e diga: "quero pesquisar minha família". Sem ele, tudo funciona igual pela linha de comando. Veja a [instalação](docs/instalacao.md).

## Como se pesquisa
Primeiro organizar, depois investigar, por fim contar. O método segue o [padrão de prova genealógica](methodology/padrao-de-prova.md) e cabe em perguntas: que papel responderia a isto? Quem informou estava lá? O que pesa contra?

- **[Metodologia](methodology/README.md):** níveis de certeza, homônimos, contradições.
- **[Guias de pesquisa](research-guides/README.md):** cartório, igreja, jornal, imigração, letra antiga, escravizados e libertos.
- **[Investigação em 19 passos](workflows/investigacao.md)** e os outros [fluxos](workflows/README.md).
- **[Histórico de buscas](methodology/registro-de-pesquisas.md):** o programa avisa se você já procurou aquilo e quando vale tentar de novo.

### Oito agentes, cada um no seu papel
Para quem usa o Claude. O coordenador divide o trabalho; o documental e o contextual procuram; os dois auditores conferem árvore e fontes; o revisor tenta derrubar a conclusão sem saber qual era; o arquivista guarda; o biógrafo escreve sem inventar. Estão em [agents](agents), e as sete rotinas em [skills](skills).

### Onde procurar
O [catálogo](sources/README.md) tem 101 fontes e a lista oficial dos cartórios de registro civil do país, com o que foi testado e o que não foi.

### Automação, se quiser
O [Playwright](docs/automacao.md) repete buscas em sites que permitem. É opcional e para em CAPTCHA, senha e pagamento: isso é com você.

## O que tem em cada pasta
| Pasta | O quê |
|---|---|
| [methodology](methodology/README.md) e [research-guides](research-guides/README.md) | como provar e onde olhar |
| [sources](sources/README.md) | catálogo de fontes e cartórios |
| [workflows](workflows/README.md), [agents](agents) e [skills](skills) | quem faz o quê, em que ordem |
| [editorial](editorial/README.md) e [templates](templates) | livro da família, sem inventar |
| [atlas](atlas) | a página do Atlas: desenho, letras e mapa |
| [scripts](scripts) e [schemas](schemas) | programas e formato dos dados |
| [docs](docs/arquitetura.md) | [arquitetura](docs/arquitetura.md), [Atlas](docs/atlas.md), [identidade visual](docs/identidade.md), [limitações](docs/limitacoes.md) |
| [tests/example-archive](tests/example-archive) | arquivo de uma família inventada, para ver como fica |

## Privacidade
O arquivo da família mora em outra pasta, e nenhum programa daqui publica nada. De quem está vivo, guarda-se só o nome e as ligações. O Atlas sai em três versões: a sua, a da família e a pública. Na da família, documento só entra se você marcar. Na pública, nada entra sem marca, e pessoa viva não entra nunca. O programa tem limites, e eles estão [escritos](docs/limitacoes.md).

## Colabore também
É um hobby muito legal, e vive de colaboração. Quando você já estiver lendo bem, ajude a indexar: tem um aplicativo do FamilySearch para isso, rápido, quase um jogo. E, se achar um documento de gente que ainda não está lá, cadastre a família e diga de onde veio. Alguém vai achar um parente por sua causa. O [guia para colaborar](research-guides/colaborar.md) mostra como.

Para mexer no projeto, veja [como contribuir](CONTRIBUTING.md). Só com dados inventados.

## Créditos
Seis programas de apoio e parte do catálogo de fontes vieram do [Genealogia Brasil](https://github.com/jotage0410/genealogia-brasil), de jotage0410 e colaboradores. O que é de lá e o que mudou está em [reference-project](reference-project/README.md). Licença [MIT](LICENSE).
Algumas ideias de método (marcas de transcrição, conferência das palavras exatas, teste da busca negativa) foram inspiradas no [Open-Genealogy](https://github.com/DigitalArchivst/Open-Genealogy), de Steve Little. Nenhum texto de lá foi copiado: a licença é outra, sem uso comercial.
As letras são [Alegreya e Alegreya Sans](atlas/fontes/OFL.txt), da Huerta Tipográfica, com licença OFL. O contorno do mapa vem do [Natural Earth](https://www.naturalearthdata.com), em domínio público.
