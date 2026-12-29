#!/usr/bin/env python3
"""Catálogo de fontes: onde achar cada papel, por lugar, tipo e instituição.

  fontes.py buscar [--uf SP] [--municipio Santos] [--tipo obito] [--instituicao cartorio] [--servico pesquisa]
  fontes.py cartorios --municipio Santos [--uf SP]    cartórios de registro civil do município
  fontes.py cadastrar                                 lê uma ficha em JSON e guarda com número novo
  fontes.py revisar [--dias 90]                       testa os endereços mais antigos e mostra o que mudou
  fontes.py aproveitar PUB0001 ARQUIVO                quem da família pode se beneficiar da fonte
  fontes.py paginas                                   refaz sources/README.md

Python 3.9 ou mais novo, sem instalar nada.
"""
import argparse
import csv
import datetime
import json
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse

import ga

CATALOGO = ga.RAIZ / "sources/catalog.jsonl"
CARTORIOS = ga.RAIZ / "sources/registry-offices.csv"
ESQUEMA = json.loads((ga.RAIZ / "schemas/catalog.json").read_text("utf-8"))
AGENTE = "Mozilla/5.0 (compatible; genealogia-aberta; conferencia de catalogo)"
SERVICO = {"pesquisa": "pesquisa no site", "folhear": "imagens para folhear, sem busca por nome", "pedido": "só recebe pedido", "institucional": "só informação e contato"}
SITUACAO = {"verificada_funcional": "funciona", "verificada_restrita": "funciona, com restrição", "parcialmente_funcional": "funciona em parte",
            "nao_verificada": "não verificada", "indisponivel": "fora do ar", "descontinuada": "encerrada"}
CATEGORIA = {
    "registros_civis_religiosos": "Registros civis e religiosos", "judiciais_cartoriais": "Documentos judiciais e cartoriais",
    "imigracao_deslocamentos": "Imigração e deslocamentos", "imprensa_publicacoes": "Imprensa e publicações históricas",
    "livros_academicos": "Livros e pesquisa acadêmica", "profissionais_militares": "Registros profissionais e militares",
    "historia_maritima": "História marítima", "geografia_historica": "Geografia histórica", "historia_oral": "História oral",
}
TIPOS = ESQUEMA["properties"]["record_types"]["items"]["enum"]


def carregar(arq=None):
    return [json.loads(l) for l in Path(arq or CATALOGO).read_text("utf-8").splitlines() if l.strip()]


def salvar(fontes, arq=None):
    Path(arq or CATALOGO).write_text("".join(json.dumps(f, ensure_ascii=False) + "\n" for f in fontes), "utf-8")


def endereco(url):
    p = urlparse(url or "")
    return (p.hostname or "").removeprefix("www.") + p.path.rstrip("/") + ("?" + p.query if p.query else "")


def buscar(fontes, uf=None, municipio=None, tipo=None, instituicao=None, servico=None):
    """Fonte nacional também serve para um estado: vem depois das locais."""
    achadas = []
    for f in fontes:
        if tipo and tipo not in f["record_types"] or instituicao and instituicao != f["institution_type"] or servico and servico != f["service"]:
            continue
        geral = not f["state"] and (not f["country"] or "Brasil" in f["country"])
        if municipio:
            aqui = ga.limpo(municipio) in map(ga.limpo, f["municipality"])
            # sem município na ficha, a fonte vale para o estado todo
            if not (aqui or not f["municipality"] and (geral or uf and uf in f["state"])):
                continue
            achadas.append((0 if aqui else 2 if geral else 1, f))
        elif uf:
            if not (geral or uf in f["state"]):
                continue
            achadas.append((2 if geral else 1, f))
        else:
            achadas.append((1, f))
    return [f for _, f in sorted(achadas, key=lambda x: x[0])]


def cartorios(municipio, uf=None):
    with open(CARTORIOS, encoding="utf-8", newline="") as g:
        return [c for c in csv.DictReader(g) if ga.limpo(c["municipio"]) == ga.limpo(municipio) and (not uf or c["uf"] == uf)]


def cadastrar(ficha, arq=None):
    fontes, hoje = carregar(arq), datetime.date.today().isoformat()
    for f in fontes:
        mesmos = {endereco(f.get(k)) for k in ("official_url", "search_url")} - {""}
        if ga.limpo(f["name"]) == ga.limpo(ficha.get("name", "")) or endereco(ficha.get("search_url") or ficha.get("official_url")) in mesmos:
            raise SystemExit(f"Já existe: {f['source_id']} {f['name']}. Atualize a ficha dela.")
    ficha = {"source_id": f"PUB{max((int(f['source_id'][3:]) for f in fontes), default=0) + 1:04}", **{k: v for k, v in ficha.items() if k != "source_id"}}
    ficha.setdefault("discovered", hoje)
    erros = ga.confere_campos(ficha, ESQUEMA, "ficha")
    if ficha.get("status", "").startswith("verificada") and "last_verified" not in ficha:
        erros.append("ficha: situação verificada pede last_verified, o dia em que alguém leu a página")
    if erros:
        raise SystemExit("\n".join(erros))
    salvar([*fontes, ficha], arq)
    return ficha["source_id"]


def testar(url):
    """Só diz se o endereço responde. Não prova que a pesquisa funciona."""
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": AGENTE}), timeout=20) as r:
            antes, depois = urlparse(url).hostname, urlparse(r.url).hostname
            return "abriu" if antes == depois else f"abriu em outro endereço: {depois}"
    except urllib.error.HTTPError as e:
        return f"respondeu erro {e.code}"
    except (OSError, ValueError) as e:
        return f"não respondeu ({type(e).__name__})"


def revisar(fontes, dias=90, hoje=None, teste=testar, pausa=1.0):
    """Testa o que está há mais de `dias` sem teste. A situação só muda pela mão de quem ler a página."""
    hoje = hoje or datetime.date.today()
    limite, mudou = (hoje - datetime.timedelta(days=dias)).isoformat(), []
    for f in fontes:
        url = f.get("search_url") or f.get("official_url")
        if not url or f["status"] == "descontinuada" or f.get("last_checked", "") > limite:
            continue
        novo, velho = teste(url), f.get("check_result", "")
        f["last_checked"], f["check_result"] = hoje.isoformat(), novo
        if novo != "abriu" and novo != velho or novo == "abriu" and f["status"] == "indisponivel":
            mudou.append((f, novo))
        time.sleep(pausa)
    return mudou


def cidades(lugar):
    """Tira país e estado de "distrito, município, estado, país": São Paulo estado não é São Paulo cidade."""
    partes = [ga.limpo(x) for x in lugar.split(",")]
    pais = partes[-1] in ("brasil", "brazil", "portugal")
    partes = partes[:-1] if pais else partes
    return partes[:-1] if pais or len(partes) > 1 else partes


def aproveitar(fonte, dados):
    """Pessoas mortas ligadas ao município da fonte. É sugestão de busca, não prova."""
    lugares = {ga.limpo(x) for x in fonte["municipality"]}
    saida = []
    for p in dados["people"]:
        onde = {c for k in ("nascimento", "morte") for c in cidades(p.get(k, {}).get("lugar", ""))}
        if not p["vivo"] and lugares & onde:
            feitas = [s["id"] for s in dados["searches"] if p["id"] in s.get("pessoas", []) and ga.limpo(fonte["name"]) == ga.limpo(s["onde"])]
            saida.append((p, feitas))
    return saida


def linha(f):
    url = f.get("search_url") or f.get("official_url")
    lugar = ", ".join(f["municipality"] or f["state"] or f["country"]) or "vários países"
    sn = {"sim": "sim", "nao": "não", "parcial": "em parte", "desconhecido": "?"}
    nome = f"[{f['name']}]({url})" if url else f["name"]
    return f"| {f['source_id']} | {nome} | {lugar} | {f['historical_coverage']} | {SERVICO[f['service']]} | {sn[f['search_by_name']]} | {sn[f['registration_required']]} | {sn[f['payment_required']]} | {SITUACAO[f['status']]} |"


def paginas(fontes):
    cab = "| Nº | Fonte | Onde | Período | O que o site faz | Busca por nome | Cadastro | Pago | Situação |\n|---|---|---|---|---|---|---|---|---|"
    t = ["# Catálogo de fontes", "", "Feito por `fontes.py paginas` a partir de [catalog.jsonl](catalog.jsonl). Não edite à mão. A ficha completa de cada fonte, com restrições e notas, está lá.", "",
         f"{len(fontes)} fontes. Os cartórios de registro civil do país estão em [registry-offices.csv](registry-offices.csv): use `fontes.py cartorios --municipio NOME`.", "",
         "\"Não verificada\" quer dizer que ninguém testou a pesquisa. O endereço pode até abrir. \"?\" é o que não se sabe.", "",
         "## Atalhos", "", "| Procuro | Use |", "|---|---|"]
    for tipo in TIPOS:
        locais = [f for f in fontes if tipo in f["record_types"] and f["service"] == "pesquisa" and f["status"] != "indisponivel" and tipo != "outros"]
        if locais:
            t.append(f"| {tipo} | " + ", ".join(f["source_id"] for f in locais) + " |")
    ufs = defaultdict(list)
    for f in fontes:
        for u in f["state"]:
            ufs[u].append(f["source_id"])
    t += ["", "| Estado | Fontes próprias |", "|---|---|"] + [f"| {u} | {', '.join(ids)} |" for u, ids in sorted(ufs.items())]
    inst = defaultdict(list)
    for f in fontes:
        inst[f["institution_type"]].append(f["source_id"])
    t += ["", "| Instituição | Fontes |", "|---|---|"] + [f"| {i.replace('_', ' ')} | {', '.join(ids)} |" for i, ids in sorted(inst.items())]
    for c, titulo in [*CATEGORIA.items(), (None, "A classificar")]:
        # cada fonte aparece uma vez, na categoria principal; sem categoria, fica no fim
        grupo = [linha(f) for f in fontes if (f["source_type"] or [None])[0] == c]
        if c or grupo:
            t += ["", f"## {titulo}", "", cab] + grupo
    return "\n".join(t) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("buscar")
    b.add_argument("--tipo", choices=TIPOS)
    b.add_argument("--instituicao", choices=ESQUEMA["properties"]["institution_type"]["enum"])
    b.add_argument("--servico", choices=SERVICO)
    c = sub.add_parser("cartorios")
    for p, obrigatorio in ((b, False), (c, True)):
        p.add_argument("--municipio", required=obrigatorio)
        p.add_argument("--uf", type=str.upper)
    sub.add_parser("cadastrar")
    sub.add_parser("revisar").add_argument("--dias", type=int, default=90)
    a = sub.add_parser("aproveitar")
    a.add_argument("fonte")
    a.add_argument("arquivo")
    sub.add_parser("paginas")
    a = ap.parse_args(argv)

    if a.cmd == "buscar":
        for f in buscar(carregar(), a.uf, a.municipio, a.tipo, a.instituicao, a.servico):
            print(f"{f['source_id']} | {f['name']} | {SERVICO[f['service']]} | {SITUACAO[f['status']]} | {f.get('search_url') or f.get('official_url', '')}")
    elif a.cmd == "cartorios":
        for x in cartorios(a.municipio, a.uf):
            print(f"CNS {x['cns']} | {x['nome']} | {x['uf']} | {x['endereco']}")
    elif a.cmd == "cadastrar":
        print(cadastrar(json.load(sys.stdin)), "guardada. Rode fontes.py paginas.")
    elif a.cmd == "revisar":
        fontes = carregar()
        for f, r in revisar(fontes, a.dias):
            print(f"{f['source_id']} | {f['name']} | {r}. Leia a página e acerte a ficha.")
        salvar(fontes)
    elif a.cmd == "aproveitar":
        dados, erros = ga.ler(a.arquivo)
        fonte = next((f for f in carregar() if f["source_id"] == a.fonte), None)
        if erros or not fonte:
            raise SystemExit("\n".join(erros) or f"{a.fonte} não existe")
        for p, feitas in aproveitar(fonte, dados):
            print(f"{p['id']} {p['nome']}" + (f" | já pesquisado: {', '.join(feitas)}" if feitas else ""))
    else:
        (ga.RAIZ / "sources/README.md").write_text(paginas(carregar()), "utf-8")
        print("sources/README.md refeito.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
