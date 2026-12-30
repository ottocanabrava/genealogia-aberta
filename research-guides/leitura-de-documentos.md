# Leitura de documentos antigos

Resumo do método do [Genealogia Brasil](../reference-project/README.md), com pequenos ajustes.

1. Veja o livro: lugar, ano, tipo. O título no site pode estar errado.
2. Leia dois ou três assentos vizinhos para aprender a letra e a fórmula.
3. Amplie em faixas de quatro ou cinco linhas.
4. Transcreva com a grafia do papel, sem corrigir nem abrir abreviatura. Use sempre as mesmas marcas, da tabela abaixo.
5. Só depois compare com o nome que você esperava. Esperar o nome faz ler o nome.
6. Leia até as assinaturas: a correção vem no fim.

| Marca na transcrição | Quando |
|---|---|
| `[ilegível]` | não dá para ler |
| `[Curió?]`, `[Curió/Cunha?]` | leitura em dúvida, ou duas possíveis |
| `[riscado: João]` | está riscado, mas se lê |
| `[entrelinha: Maria]`, `[margem: casou em 1921]` | escrito depois, fora da linha |
| `[à mão: legítima]` | preenchido em formulário impresso |
| `[em branco]` | o campo existe e ninguém preencheu |
| `[rasgado]`, `[carimbo: ...]` | o papel falta, ou há carimbo |
| `[...]` | você pulou um trecho; não é o mesmo que ilegível |

As `palavras_exatas` da evidência saem dessa transcrição, letra por letra. O `ga.py validar` compara as duas e avisa quando não batem. Bater prova que a frase está lá, não que a pessoa é a certa.

| No papel | Quer dizer |
|---|---|
| leg.º | legítimo, pais casados |
| filho natural | pais não casados |
| exposto | criança deixada em casa alheia |
| 7br.º, 8br.º, 9br.º, Xbr.º | setembro, outubro, novembro, dezembro |
| m.mo, d.º | mesmo, dito |
| digo | correção: vale o que vem depois |
| a rogo de | assinou por quem não sabia escrever |

Dispensa de casamento: "segundo grau igual" são primos-irmãos; "terceiro grau igual", filhos de primos-irmãos.

Tabela e data que decide se leem na foto, nunca no texto automático. O original não se edita: recorte e contraste vão para `documents/working-copies/`.

## Dúvida que a família pode resolver
Quem conhece a família reconhece um sobrenome local, um apelido ou uma fazenda que o leitor de fora erra. Pergunte quando a dúvida muda nome, data, lugar, filiação ou parentesco.

1. Mostre o recorte ampliado, com a linha inteira em volta, e diga o número da imagem.
2. Se houver, mostre outro trecho do mesmo escrivão, com a mesma letra numa palavra que se lê bem.
3. Pergunte "o que você lê aqui?" **antes** de dizer a sua leitura. Quem ouve um nome passa a ver o nome.
4. A resposta é uma leitura, não uma prova. Anote quem leu e quando, nas `notas` do documento. Se divergir, a marca `[Curió/Cunha?]` fica até outro papel decidir.

O recorte é cópia de trabalho: vai para `documents/working-copies/` no arquivo privado, e o original não muda. Sem a imagem em mãos (site com login), peça à pessoa que baixe a página.

## Se ninguém pode responder agora
Deixe a marca na `transcricao` do documento (`[Curió/Cunha?]`) e siga sem tratar o nome como certo: busque pelas duas grafias. `ga.py duvidas ARQUIVO` lista o que está em aberto, para resolver de uma vez.

## Três cuidados com a leitura
- Duas IAs que leem igual valem no máximo "provável": as duas podem errar junto. Só uma pessoa ou outro papel decide.
- No livro, cada data fica entre as vizinhas e o número segue. Copie `número, data` numa lista e rode `ga.py ordem lista.txt`. O aviso é uma pergunta: há registro tardio e escrivão que conta errado.
- Ao "limpar" uma transcrição ou um OCR, nome, data e número não mudam sozinhos. `ga.py mudancas antes.txt depois.txt` mostra o que mudou.

As duas conferências vêm de ideias do [ethical-genealogy-agent-kit](https://github.com/starl3xx/ethical-genealogy-agent-kit), de starl3xx (MIT).

## Livro sem índice
1. Olhe a capa, o termo de abertura e o total de imagens. Procure índice no começo ou no fim.
2. Veja em que ordem está: data, letra do nome, freguesia. Às vezes a ordem recomeça no meio.
3. Se for por data, abra imagens espaçadas até cercar o ano. Depois leia o trecho em sequência, com margens e folhas soltas.
4. Anote número da imagem e número da folha separados: quase nunca coincidem.
5. Registre a busca com `imagens_vistas`, inclusive se parar no meio. Na próxima vez, comece da seguinte.
6. Só chame de negativo se o trecho foi lido inteiro. Folha faltando ou ilegível vai em `limitacoes`.

Na letra difícil, peça a outra pessoa que leia **sem saber o nome que você espera**. Leituras diferentes ficam como dúvida.


Cada grafia nova lida num papel entra em `variantes` na ficha da pessoa, na mesma hora, mesmo que pareça só questão de época (Thereza, Teresa). Vale para nome, sobrenome e nome de casada; apelido vai em `apelidos`. O papel onde apareceu fica registrado na evidência, em `palavras_exatas`. Com a grafia anotada, `ga.py reavaliar` aponta as buscas que ainda não a tentaram.

## Datar uma foto
1. Digitalize frente e verso. Se precisar anotar, lápis macio na borda do verso, nunca caneta.
2. Anote formato, suporte e cartão: tamanho, cantos, cor, borda, marca do papel.
3. Estúdio e endereço no cartão: procure em almanaques e jornais em que anos funcionou ali. Costuma ser a pista mais precisa.
4. Roupa e penteado dão só uma faixa. Gente do interior ou mais velha podia vestir moda antiga.
5. Veja se é cópia de foto mais velha. Aí o cartão data a cópia, não a cena.

Registre como faixa de anos, com o motivo, e como `inferencia`. Idade aparente não identifica ninguém.

## Foto antiga restaurada
A foto como veio é o original. A restaurada é uma cópia de trabalho: `classe: copia_de_trabalho`, com o programa, a data e o que mudou em `notas`. Limpar risco e mancha, pode. Refazer rosto, roupa, letreiro ou fundo que não se vê é invenção: se alguém fez, marque `ilustrativa: true` e não use para reconhecer ninguém.
