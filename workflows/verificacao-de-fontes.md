# Verificação de fontes

Site muda de endereço, abre coleção nova e fecha. Faça a cada três meses, ou antes de depender de uma fonte.

1. `fontes.py revisar --dias 90` testa os endereços mais antigos, devagar, e mostra só o que mudou.
2. O programa **não** muda a situação da fonte. Responder não quer dizer que a pesquisa funciona. Erro 403 pode ser só recusa a programa.
3. Para cada linha mostrada, abra a página e acerte `status`, `official_url` e `last_verified`.

| `status` | Quando |
|---|---|
| `verificada_funcional` | alguém leu ou usou, e funciona |
| `verificada_restrita` | funciona, mas pede conta, pagamento, verificação humana ou recusa programa |
| `parcialmente_funcional` | parte funciona |
| `nao_verificada` | ninguém testou a pesquisa, mesmo que o endereço abra |
| `indisponivel` | fora do ar no dia |
| `descontinuada` | encerrada; a ficha fica, com o substituto em `related` |

4. Coleção cresceu? Anote `colecao_atualizada_em` nas buscas antigas. O `ga.py reavaliar` devolve essas buscas à fila.
5. `fontes.py paginas`.
