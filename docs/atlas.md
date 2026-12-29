# Atlas Familiar

Uma página feita a partir do arquivo da família. Ela lê os mesmos registros que o `ga.py` confere e não guarda nada por conta própria. Mudou o arquivo? Gere de novo.

## Usar
| Quero | Comando |
|---|---|
| Começar um arquivo | `atlas.py comecar ARQUIVO` |
| Ver tudo, só eu | `atlas.py gerar ARQUIVO` |
| Mandar para a família | `atlas.py gerar ARQUIVO --para familia --unico` |
| Mandar para celular, com imagens menores | `atlas.py gerar ARQUIVO --para familia --leve` |
| Versão pública | `atlas.py gerar ARQUIVO --para publico` |
| Refazer a página de entrada | `atlas.py readme ARQUIVO` |

O resultado fica em `ARQUIVO/atlas/`, uma pasta por versão. Com `--unico`, sai um arquivo só, com as imagens dentro. Passou de 10 MB, o programa avisa e diz quais documentos pesam mais. `--leve` faz o arquivo único com cópias menores das imagens; os originais não mudam. Precisa do Playwright (`pip install playwright && playwright install chromium`). SVG, GIF, PDF, áudio e vídeo vão no tamanho original.

## Compartilhar
| Jeito | Bom para | Cuidado |
|---|---|---|
| Arquivo único, por mensagem ou e-mail | poucas pessoas, sem internet | quem recebe pode repassar; no celular, veja abaixo |
| Pasta inteira, em pendrive ou nuvem com acesso só para convidados | muitas fotos | mande a pasta toda e baixe antes de abrir: a prévia da nuvem não roda a página |
| Hospedagem com senha | família grande, no celular | quem hospeda cuida da senha: o Atlas não tem uma |
| GitHub Pages | versão pública | **fica aberto para qualquer pessoa na internet** |

**GitHub Pages não é privado.** O site fica aberto mesmo quando o repositório é privado. A exceção é o plano Enterprise com o acesso ao site restrito. Endereço difícil de adivinhar não é senha. Ponha lá só o que saiu com `--para publico`.

**Abriu em branco no celular?** A prévia de arquivos do celular, do e-mail ou do mensageiro costuma não rodar JavaScript, e o Atlas é desenhado por ele. A página mostra um aviso com o que fazer: salvar o arquivo e abrir num navegador. No iPhone isso pode não ser possível sem um navegador que abra arquivos; aí use hospedagem com senha ou o computador.

## Quem vê o quê
O corte acontece ao gerar. O que ficou de fora não está escondido na página: não está nela.

| Registro sem marca | Pesquisador | Família | Público |
|---|---|---|---|
| Pessoas falecidas, acontecimentos, evidências, fontes, histórias aprovadas | sim | sim | não |
| Documentos e fotos, hipóteses, contradições, perguntas | sim | não | não |
| Buscas feitas, notas do pesquisador, rascunhos | sim | nunca | nunca |
| Pessoa viva | nome e ligações | nome e ligações | nunca |

Para mudar, ponha `"acesso": "publico"`, `"familia"` ou `"pesquisador"` no registro. Buscas e notas não mudam. Num capítulo do livro, escreva na linha da situação: `> Situação: pronto. Pessoas: P0001. Acesso: publico.`

Registro que cita uma pessoa viva pelo nome completo também sai, mesmo marcado. Vale também para o que está escrito dentro de arquivo de texto. O programa lista o que cortou. Leia as páginas antes de mandar: apelido ele não reconhece, e o que está dentro de PDF, imagem, áudio ou Word ele não lê.

## Aparência
Fica em `atlas.json`, na raiz do arquivo da família. Tudo é opcional.
```json
{
  "titulo": "Família Jatobá Curió",
  "subtitulo": "Um carpinteiro e um barqueiro.",
  "apresentacao": "Um parágrafo de boas-vindas.",
  "origem": "Aldeia do Cedro Torto",
  "sobrenomes": ["Jatobá", "Curió"],
  "partida": "P0003",
  "capa": "D0008",
  "cores": {"papel": "#fbfcfa", "tinta": "#1b2a41", "margem": "#b8322a"},
  "periodos": [{"nome": "Império", "de": 1822, "ate": 1888}]
}
```
A capa é um documento registrado, para ter origem e autoria. Cor que atrapalha a leitura é recusada. Sem `periodos`, valem os do Brasil.

## Lugares e trajetórias
O texto em `lugar` continua valendo. Quem quer mapa cria a ficha em `places`, com latitude, longitude, nomes antigos e a que município pertencia.
- `aproximado: true` desenha o ponto vazado.
- Mudança: acontecimento com `lugar_de` e `lugar`. O traço sai interrompido, porque o caminho não se conhece.
- `rota` lista as paradas que o documento diz. Só aí, e com `fato_documentado`, o traço fica cheio.

O nome do lugar abre a ficha dele, com a foto de data mais próxima do acontecimento. Para isso, a foto precisa de `lugar`, `data` e um `tipo` como `fotografia`. As outras ficam ao lado. Marque `ilustrativa: true` quando não for registro da família.

### Lugar em disputa
Serve para o ponto que alguém supõe ou que as fontes contam diferente, inclusive no mar.
```json
{"id": "G0007", "nome": "Naufrágio do Quimera", "lat": -25.1, "lon": -46.2, "certeza": "contestado", "conflito": "C0002"}
{"id": "C0002", "assunto": "Onde afundou", "situacao": "aberto",
 "versoes": ["Em mar aberto, segundo o jornal", "Ao sul da barra, segundo a Capitania"],
 "detalhes": [{"fontes": ["F0013"], "evidencias": ["E0014"], "lugar": "Naufrágio do Quimera"}, {"fontes": ["F0014"]}]}
```
- `certeza` é `possivel` (losango com ?) ou `contestado` (losango com ≠). `aproximado` continua sendo outra coisa: o lugar é certo, o ponto é que não é exato.
- `detalhes` segue a ordem de `versoes`. O Atlas mostra todas lado a lado e não escolhe.
- Só dê `lat` e `lon` se a fonte der a posição. Versão sem coordenada fica no texto, com o aviso de que falta a posição.
- Até um lugar em disputa, só aparece rota que o documento conta.

## Recorte de jornal
No registro do documento, marque o pedaço da página:
```json
"recorte": {"esquerda": 0.05, "topo": 0.15, "direita": 0.63, "base": 0.36, "borda": "rasgada", "alt": "Notícia com o título O Naufragio do Quimera", "envelhecido": true}
```
- As medidas vão de 0 a 1, a partir do canto de cima, à esquerda. Deixe o texto inteiro dentro da área: a borda é desenhada do lado de fora dela.
- `borda`: `rasgada` ou `tesoura`. `alt` é obrigatório. `envelhecido` é opcional.
- É efeito de tela. O arquivo original não muda, e tocar no recorte abre a página inteira.
- Dois recortes da mesma página são dois documentos com o mesmo arquivo. **Se um deles for reservado, o outro também não sai**, porque a página inteira mostraria os dois.
- Vale para imagem. Página em PDF precisa virar imagem antes; guarde o PDF também.

## Árvore em leque
Na árvore, toque em **Ver em leque**: a pessoa no centro e quatro gerações de antepassados em meio círculo, o pai à esquerda da mãe. Lugar vazio é o que falta achar. Contorno tracejado é ligação não confirmada ou com outra versão.

## Lembranças e correções
Na versão da família e na do pesquisador, a página de cada pessoa falecida tem **Contar uma lembrança ou corrigir algo**. O parente escreve, o Atlas monta o texto e ele manda pelo aplicativo que quiser. Nada é enviado sozinho e a página não muda. Na versão pública o botão não aparece. Para guardar o que chegar, veja [história oral](../research-guides/historia-oral.md#mensagem-que-chega-pelo-atlas).

## Montar uma história
1. `atlas.py sugerir ARQUIVO` lista histórias que os registros já sustentam: uma vida, um lugar, uma mudança, um ofício, um sobrenome.
2. `atlas.py sugerir ARQUIVO --gravar "pessoa:P0002"` guarda um rascunho. Ele usa as palavras dos registros, aponta a prova de cada etapa, junta os papéis da mesma fonte e da mesma gente e abre uma etapa de lacuna quando passam mais de 15 anos sem papel.
3. Reescreva, com as [regras editoriais](../editorial/regras.md): `atlas.py etapas ARQUIVO N0001 --etapa 2 --titulo "..." --texto "..."`.
4. Mude a ordem com `--ordem 2,1,3`. Quem não entra na lista sai da história.
5. Aprove: `--aprovar 1,2` ou `--aprovar todas`. Etapa reescrita perde a aprovação.
6. `atlas.py aprovar ARQUIVO N0001` libera a história para a versão da família.

Cada etapa tem uma voz: `documentado`, `relato`, `contexto`, `interpretacao` ou `lacuna`. `ga.py validar` recusa etapa documentada sem evidência e contexto sem fonte.

Etapa com mais de uma imagem tem botões para passar entre elas. A primeira da lista em `documentos` aparece primeiro.

## Mostrar para a família
Abra a história e toque em **Tela cheia**. As setas do teclado avançam e voltam. **Avançar sozinho** passa as etapas e tem pausa. Se alguém sair no meio, a abertura oferece continuar. **Ler tudo** abre o texto corrido, pronto para imprimir ou salvar em PDF.

## Por dentro
| Arquivo | Faz |
|---|---|
| `scripts/atlas.py` | lê, corta pelo acesso, junta tudo numa página |
| `atlas/atlas.js` | desenha as páginas; o endereço guarda a pessoa, o lugar e os filtros |
| `atlas/atlas.css` | papel, letra, margem |
| `atlas/mundo.json` | contorno dos países, reduzido do Natural Earth 1:50 milhões |

**Por que sem React nem biblioteca de mapa:** a página precisa abrir daqui a dez anos, num computador sem internet, sem instalar nada. Mapa com imagem de satélite também contaria a um servidor de fora que lugares a família olha. O preço é um mapa simples: litoral e fronteira, sem rua. O botão do OpenStreetMap abre o resto, se a pessoa quiser.

**Segurança:** todo texto do arquivo entra escapado, e a página é proibida de buscar qualquer coisa na internet.

**Árvore grande:** só o ramo aberto é desenhado. Testado com 3.000 pessoas inventadas.
