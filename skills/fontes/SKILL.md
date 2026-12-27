---
name: fontes
description: Acha, cadastra e revisita fontes documentais como cartórios, arquivos, igrejas e jornais. Use quando perguntarem onde procurar um documento, qual cartório atende um lugar, ou quando aparecer um site novo.
---

| Pedido | Comando ou texto |
|---|---|
| Onde procurar | `python3 scripts/fontes.py buscar --uf SP --municipio Santos --tipo obito` |
| Cartórios de um município | `python3 scripts/fontes.py cartorios --municipio Santos --uf SP` |
| Site novo | [descoberta-de-fontes.md](../../workflows/descoberta-de-fontes.md) |
| Revisitar | [verificacao-de-fontes.md](../../workflows/verificacao-de-fontes.md) |
| Quem da família se beneficia | `python3 scripts/fontes.py aproveitar PUB0001 ARQUIVO` |

Diga sempre se o site **pesquisa**, só **recebe pedido** ou é só **informativo**. O que não foi testado é "não verificada".
