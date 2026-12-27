# Instalação

## Baixar e começar
```
git clone https://github.com/ottocanabrava/genealogia-aberta
cd genealogia-aberta
python3 scripts/ga.py iniciar ../private-family-archive
python3 scripts/ga.py validar tests/example-archive
```
O arquivo da família nasce **ao lado**, não dentro.

## No Claude Code
Abra a pasta: o [CLAUDE.md](../CLAUDE.md) já orienta. Para usar de qualquer pasta, como plugin:
```
/plugin marketplace add ottocanabrava/genealogia-aberta
/plugin install genealogia-aberta@genealogia-aberta
```

## Sem Claude
Tudo é texto e programa de linha de comando. Leia a [metodologia](../methodology/README.md) e use os [modelos](../templates).

## Testes
```
python3 -m unittest discover -s tests
```
Sem Playwright, os testes do navegador são pulados. O resto roda igual.
