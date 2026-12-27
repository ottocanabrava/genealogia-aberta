---
name: automacao
description: Pesquisa em site com navegador automático, com autorização e registro. Use quando pedirem para automatizar buscas repetidas num site, testar muitas grafias ou guardar telas de resultado.
---

Leia [automacao.md](../../docs/automacao.md) antes. É opcional.

1. Veja se vale: poucas buscas ou site irregular pedem navegação assistida.
2. Monte o roteiro pelo [modelo](../../templates/roteiro-de-automacao.json). Leia os termos de uso do site.
3. `python3 scripts/navegador.py plano ROTEIRO ARQUIVO --pessoa P0001` e **mostre a saída inteira** à pessoa.
4. Só depois do sim dela a esse plano: `autorizar ... --frase "as palavras dela"`. Nunca escreva a frase por ela.
5. `pesquisar`. Parou em CAPTCHA, senha ou pagamento? Chame a pessoa. Não tente de novo.
6. Leia os resultados e separe homônimos antes de registrar evidência. Resultado de busca não cria parentesco.
