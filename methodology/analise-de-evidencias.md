# Análise de evidências

## Três perguntas separadas
| Pergunta | Opções | Campo |
|---|---|---|
| Que tipo de **fonte** é? | `original`, `derivada` (cópia, índice, transcrição), `autoral` (livro, árvore, artigo) | `sources.natureza` |
| Quem deu a **informação** sabia? | `primaria` (presenciou), `secundaria` (ouviu dizer), `indeterminada` | `evidence.informacao` |
| Que **evidência** ela dá para esta pergunta? | `direta` (responde), `indireta` (precisa juntar), `negativa` (faltar também diz) | `evidence.tipo` |

O mesmo papel muda de peso conforme a pergunta. Um óbito é informação primária sobre a morte e secundária sobre os pais do morto: quem declarou talvez nem os conheceu.

## O que foi lido
`imagem`, `transcricao_automatica`, `indice`, `livro` ou `nao_lido`. Data ou nome que decide uma conclusão se lê na imagem.

## Armadilhas
- Padrinho lido como pai: o índice lista todo mundo do batismo.
- O índice junta dois assentos vizinhos e inventa um casal.
- Sobrenome esquisito que só aparece uma vez costuma ser erro de leitura.
- Dia do registro tomado por dia do fato.
- Edital de casamento tomado por casamento.
- "Filho legítimo" impresso no formulário vale menos que escrito à mão.

- Data do testamento tomada por data da morte.
- Idade, lugar ou parente sem dizer quem informou: é `indeterminada`. Quem escreveu o papel não é, só por isso, quem sabia.

## Quando não achar vira evidência
Não achar é só uma busca negativa. Para valer como evidência `negativa`, responda sim a tudo:
1. A pessoa deveria aparecer ali, naquele lugar e naquele ano?
2. O registro foi feito e sobreviveu, sem folha nem livro faltando?
3. Foram vistas todas as grafias e as freguesias vizinhas?

Um não, e ela continua sendo só uma busca que não achou.

## Resolver contradição
1. Escreva as versões lado a lado em `conflicts/`.
2. Para cada uma: quem informou, quanto tempo depois, com que interesse.
3. São a mesma pessoa? Muita contradição é homônimo.
4. As fontes são independentes ou uma copiou a outra? Teste: este papel existiria se o outro nunca tivesse sido feito? Mesmo informante conta uma vez só.
5. Que papel desempata? Vira pergunta ou busca.
6. Resolveu: escreva o porquê. Não resolveu: fica `aberto`, e as duas versões aparecem no livro.

A versão mais bonita não ganha pontos por isso.
