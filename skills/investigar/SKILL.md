---
name: investigar
description: Investiga uma pessoa, um parentesco ou uma história de família seguindo o padrão de prova. Use quando pedirem "pesquise", "quem foi", "ache os pais de", "de onde veio" ou "continue a pesquisa".
---

1. Ache o arquivo privado. Não existe? Use a skill `arquivo`.
2. Siga os 19 passos de [investigacao.md](../../workflows/investigacao.md) como [coordenador](../../agents/coordenador-de-pesquisa.md).
3. Antes de perguntar algo à pessoa, procure no arquivo e na árvore, com grafias.
4. Escolha as fontes pelo catálogo: `python3 scripts/fontes.py buscar`. O buscador geral entra depois.
5. Registre cada busca com `python3 scripts/ga.py registrar ARQUIVO searches`.
6. Passe a conclusão pelo [revisor](../../agents/revisor-independente.md) antes de mudar a árvore.
7. Termine com `ga.py validar` em zero erros e o [relatório](../../templates/relatorio.md).

Gente viva não se pesquisa. CAPTCHA, login e pagamento são da pessoa. Nada de commit, push ou publicação sem o sim dela.
