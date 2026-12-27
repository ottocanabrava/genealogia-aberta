# Atlas Familiar

Uma página feita a partir do arquivo da família. Ela lê os mesmos registros que o `ga.py` confere e não guarda nada por conta própria. Mudou o arquivo? Gere de novo.

## Usar
| Quero | Comando |
|---|---|
| Começar um arquivo | `atlas.py comecar ARQUIVO` |
| Ver tudo, só eu | `atlas.py gerar ARQUIVO` |
| Mandar para a família | `atlas.py gerar ARQUIVO --para familia --unico` |
| Versão pública | `atlas.py gerar ARQUIVO --para publico` |
| Refazer a página de entrada | `atlas.py readme ARQUIVO` |

O resultado fica em `ARQUIVO/atlas/`, uma pasta por versão. Com `--unico`, sai um arquivo só, com as imagens dentro. Se forem muitas fotos, ele fica grande: use a pasta.

Para pôr na internet, qualquer hospedagem de arquivos serve; não há servidor nem banco de dados. **Quem hospeda responde por quem acessa:** o Atlas não tem senha.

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

## Montar uma história
1. `atlas.py sugerir ARQUIVO` lista histórias que os registros já sustentam: uma vida, um lugar, uma mudança, um ofício, um sobrenome.
2. `atlas.py sugerir ARQUIVO --gravar "pessoa:P0002"` guarda um rascunho. Ele usa as palavras dos registros, aponta a prova de cada etapa e abre uma etapa de lacuna quando passam mais de 15 anos sem papel.
3. Reescreva, com as [regras editoriais](../editorial/regras.md): `atlas.py etapas ARQUIVO N0001 --etapa 2 --titulo "..." --texto "..."`.
4. Mude a ordem com `--ordem 2,1,3`. Quem não entra na lista sai da história.
5. Aprove: `--aprovar 1,2` ou `--aprovar todas`. Etapa reescrita perde a aprovação.
6. `atlas.py aprovar ARQUIVO N0001` libera a história para a versão da família.

Cada etapa tem uma voz: `documentado`, `relato`, `contexto`, `interpretacao` ou `lacuna`. `ga.py validar` recusa etapa documentada sem evidência e contexto sem fonte.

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
