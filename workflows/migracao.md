# Fluxo de migração

Nenhuma pesquisa nova até o passo 8 passar.

1. **Inventário.** Liste tudo com tamanho e hash, inclusive o que parece lixo.
2. **Arquivo novo.** `ga.py iniciar PASTA`, fora de qualquer repositório público.
3. **Copie, não mova.** Originais em `documents/originals/`, com nome `AAAA-MM-DD_o-que-e.ext`. O nome antigo vai para `nomes_originais`.
4. **Duplicidades.** Hash igual: guarde uma cópia e anote os nomes das outras em `duplicatas`. Mesmo papel com hash diferente: guarde as duas.
5. **Sem data ou sem dono:** nome começa com `sem-data_`, a lacuna vai em `notas` e vira pergunta.
6. **Dados.** Árvore em GEDCOM: `python3 scripts/gedcom.py ARQUIVO arvore.ged`, num arquivo novo. Entra como `nao_confirmada`. Nenhum nível sobe por estar bonito na árvore.
7. **Pesquisas antigas.** Cada busca lembrada vira registro. Sem os termos exatos, use `detalhe: resumo`.
8. **Confira.** `ga.py validar` com zero erros; contagens batem com a origem por um segundo caminho; `ga.py privacidade` limpo no público; cópia de segurança aberta e testada.
9. **Relatório** com o que veio, o que não veio e por quê.

A origem só é apagada pela pessoa, depois de conferir a cópia.
