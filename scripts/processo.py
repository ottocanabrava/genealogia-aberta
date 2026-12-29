#!/usr/bin/env python3
# Do Genealogia Brasil (jotage0410 e colaboradores), licença MIT. Ver reference-project/README.md
"""Monta e confere o número único de processo (Resolução CNJ 65/2008).

Processo antigo ganhou número novo: NNNNNNN-DD.AAAA.J.TR.OOOO. Com sequência,
ano, tribunal e vara dá para calcular o dígito DD e consultar no site.

Uso:
  python3 processo.py 0003741 2019 2 00 0000      sequência ano J TR vara
  python3 processo.py 0003741-14.2019.2.00.0000   confere um número pronto

J é o ramo da Justiça: 4 federal, 5 do trabalho, 6 eleitoral, 8 estadual.
TR é o tribunal. Na do trabalho é a região; na estadual, o número do estado.
"""
import re
import sys


def _validar_campos(seq, ano, ramo, tribunal, vara):
    valores = [
        ("sequência", int(seq), 0, 9999999),
        ("ano", int(ano), 1000, 9999),
        ("ramo da Justiça", int(ramo), 1, 9),
        ("tribunal", int(tribunal), 0, 99),
        ("vara", int(vara), 0, 9999),
    ]
    for nome, val, minimo, maximo in valores:
        if not (minimo <= val <= maximo):
            raise ValueError(f"{nome} fora da faixa ({minimo} a {maximo}): {val}")
    return tuple(v for _, v, _, _ in valores)


def digito(seq, ano, ramo, tribunal, vara):
    s, a, r, tr, o = _validar_campos(seq, ano, ramo, tribunal, vara)
    corpo = f"{s:07d}{a:04d}{r}{tr:02d}{o:04d}"
    return 98 - int(corpo + "00") % 97


def montar(seq, ano, ramo, tribunal, vara):
    s, a, r, tr, o = _validar_campos(seq, ano, ramo, tribunal, vara)
    dd = digito(s, a, r, tr, o)
    return f"{s:07d}-{dd:02d}.{a:04d}.{r}.{tr:02d}.{o:04d}"


def conferir(numero):
    m = re.fullmatch(r"(\d{7})-?(\d{2})\.?(\d{4})\.?(\d)\.?(\d{2})\.?(\d{4})", numero.strip())
    if not m:
        raise ValueError("o formato é NNNNNNN-DD.AAAA.J.TR.OOOO")
    seq, dd, ano, ramo, tribunal, vara = m.groups()
    return int(dd) == digito(seq, ano, ramo, tribunal, vara), montar(seq, ano, ramo, tribunal, vara)


if __name__ == "__main__":
    a = sys.argv[1:]
    try:
        if len(a) == 5:
            print(montar(*a))
        elif len(a) == 1 and a[0] not in ("-h", "--help"):
            certo, numero = conferir(a[0])
            print("Dígito certo" if certo else f"Dígito errado. O certo seria {numero}")
        else:
            sys.exit(__doc__)
    except ValueError as erro:
        sys.exit(f"Não deu: {erro}")
