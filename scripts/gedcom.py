#!/usr/bin/env python3
"""Importa uma árvore em GEDCOM para um arquivo de família vazio.

  gedcom.py ARQUIVO arvore.ged

Tudo entra como 'nao_confirmada': árvore não é prova. De quem pode estar vivo
entram só nome, sexo e ligações. O GEDCOM é guardado sem mudança no arquivo.
"""
import argparse
import datetime
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

import ga

MESES = {m: i for i, m in enumerate("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split(), 1)}
PREFIXOS = {"ABT": "~", "EST": "~", "CAL": "~", "BEF": "<", "AFT": ">"}
JUSTIFICATIVA = "Importado de GEDCOM. Nenhuma prova conferida."


def texto_de(bruto):
    if bruto[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return bruto.decode("utf-16")
    if re.search(rb"1 CHAR ANSEL", bruto):
        raise SystemExit("GEDCOM em ANSEL. Exporte de novo escolhendo UTF-8.")
    try:
        return bruto.decode("utf-8-sig")
    except UnicodeDecodeError:
        return bruto.decode("cp1252", "replace")


def arvore_de_linhas(texto):
    """Cada registro vira {'tag', 'valor', 'id', 'filhos'}."""
    raiz = {"filhos": []}
    pilha = [raiz]
    for linha in texto.splitlines():
        m = re.match(r"\s*(\d+)\s+(@[^@]+@\s+)?(\w+)(?: (.*))?$", linha)
        if not m:
            continue
        nivel = int(m[1])
        no = {"id": (m[2] or "").strip(), "tag": m[3].upper(), "valor": (m[4] or "").strip(), "filhos": []}
        del pilha[nivel + 1:]
        pilha[-1]["filhos"].append(no)
        pilha.append(no)
    return raiz["filhos"]


def todos(no, tag):
    return [f for f in no["filhos"] if f["tag"] == tag]


def valor(no, *tags):
    for tag in tags:
        achados = todos(no, tag)
        if not achados:
            return ""
        no = achados[0]
    return no["valor"]


def data(escrita):
    """'ABT 12 MAR 1890' vira '~1890-03-12'. O que não dá para converter fica em texto."""
    partes, pre = escrita.upper().split(), ""
    if partes and partes[0] in PREFIXOS:
        pre = PREFIXOS[partes.pop(0)]
    m = re.fullmatch(r"(?:(?:(\d{1,2}) )?([A-Z]{3}) )?(\d{4})", " ".join(partes))
    if m and (not m[2] or m[2] in MESES):
        d = m[3] + (f"-{MESES[m[2]]:02}" if m[2] else "") + (f"-{int(m[1]):02}" if m[1] else "")
        return {"data": pre + d}
    anos = re.findall(r"\b\d{4}\b", escrita)
    return {**({"data": "~" + anos[0]} if anos and "@#" not in escrita else {}), **({"texto": escrita} if escrita else {})}


def fato(no, tag):
    achados = todos(no, tag)
    if not achados:
        return {}
    saida = data(valor(achados[0], "DATE"))
    if lugar := valor(achados[0], "PLAC"):
        saida["lugar"] = lugar
    return saida


def nome_de(no):
    return " ".join(no["valor"].replace("/", " ").split())


def converter(texto, hoje=None):
    """Devolve {tabela: [registros]} sem gravar nada."""
    limite = (hoje or datetime.date.today()).year - 110
    registros = arvore_de_linhas(texto)
    indis = {r["id"]: r for r in registros if r["tag"] == "INDI" and r["id"]}
    fams = [r for r in registros if r["tag"] == "FAM"]
    if not indis:
        raise SystemExit("Nenhuma pessoa encontrada. É um arquivo GEDCOM?")

    pais = defaultdict(list)  # filho: [pais]
    antigos = set()  # casou há 110 anos ou mais
    for f in fams:
        casal = [f_["valor"] for t in ("HUSB", "WIFE") for f_ in todos(f, t) if f_["valor"] in indis]
        for c in todos(f, "CHIL"):
            pais[c["valor"]] += casal
        if (a := ga.ano(fato(f, "MARR").get("data"))) and a <= limite:
            antigos.update(casal)
    for i, r in indis.items():
        if (a := ga.ano(fato(r, "BIRT").get("data"))) and a <= limite:
            antigos.add(i)
    fila = list(antigos)
    for i in fila:  # pai de quem é antigo também é
        for p in pais.get(i, []):
            if p not in antigos:
                antigos.add(p)
                fila.append(p)

    saida = {t: [] for t in ga.TABELAS}
    ids, gente = {}, {}
    for n, (i, r) in enumerate(indis.items(), 1):
        nomes = [x for x in map(nome_de, todos(r, "NAME")) if x]
        p = {"id": f"P{n:04}", "nome": nomes[0] if nomes else "Sem nome"}
        if variantes := [x for x in dict.fromkeys(nomes[1:]) if x != p["nome"]]:
            p["variantes"] = variantes
        if apelidos := [x["valor"] for nm in todos(r, "NAME") for x in todos(nm, "NICK") if x["valor"]]:
            p["apelidos"] = apelidos
        if valor(r, "SEX") in ("M", "F"):
            p["sexo"] = valor(r, "SEX")
        p["vivo"] = not (todos(r, "DEAT") or todos(r, "BURI") or i in antigos)
        if not p["vivo"]:
            for campo, tag in (("nascimento", "BIRT"), ("morte", "DEAT")):
                if f := fato(r, tag):
                    p[campo] = f
            if oficios := [x["valor"] for x in todos(r, "OCCU") if x["valor"]]:
                p["profissoes"] = oficios
        p["ids"] = {"gedcom": i.strip("@")}
        saida["people"].append(p)
        ids[i], gente[i] = p["id"], p

    ligacoes = {}
    for f in fams:
        casal = [(t, f_["valor"]) for t in ("HUSB", "WIFE") for f_ in todos(f, t) if f_["valor"] in ids]
        if len(casal) == 2:
            a, b = casal[0][1], casal[1][1]
            ligacoes[("conjuge", ids[a], ids[b])] = JUSTIFICATIVA
            casou = fato(f, "MARR")
            if "data" in casou and not (gente[a]["vivo"] or gente[b]["vivo"]):
                saida["events"].append({"id": f"T{len(saida['events']) + 1:04}", "data": casou["data"], "tipo": "casamento",
                                        "descricao": f"Casamento de {gente[a]['nome']} e {gente[b]['nome']}", "pessoas": [ids[a], ids[b]],
                                        "nivel": "nao_confirmada", **({"lugar": casou["lugar"]} if "lugar" in casou else {})})
        for c in todos(f, "CHIL"):
            filho = c["valor"]
            if filho not in ids:
                continue
            jeito = next((valor(x, "PEDI") for x in todos(indis[filho], "FAMC") if x["valor"] == f["id"]), "").lower()
            nota = JUSTIFICATIVA + (f" O GEDCOM marca o vínculo como '{jeito}'." if jeito not in ("", "birth") else "")
            for slot, p in casal:
                tipo = {"M": "pai", "F": "mae"}.get(gente[p].get("sexo"), "pai" if slot == "HUSB" else "mae")
                ligacoes[(tipo, ids[p], ids[filho])] = nota
    quantos = defaultdict(int)
    for tipo, _, para in ligacoes:
        quantos[(tipo, para)] += 1
    for n, ((tipo, de, para), nota) in enumerate(ligacoes.items(), 1):
        # dois pais ou duas mães para a mesma pessoa: fica em aberto até alguém resolver
        nivel = "contraditoria" if tipo != "conjuge" and quantos[(tipo, para)] > 1 else "nao_confirmada"
        saida["relationships"].append({"id": f"R{n:04}", "tipo": tipo, "de": de, "para": para, "nivel": nivel, "justificativa": nota})
    return saida


def importar(arq, ged, hoje=None):
    arq, ged = Path(arq), Path(ged)
    dados, erros = ga.ler(arq)
    if erros:
        raise SystemExit("\n".join(erros))
    if dados["people"]:  # shortcut: só arquivo vazio; juntar com fichas existentes pede conferir homônimo por homônimo
        raise SystemExit("O arquivo já tem pessoas. Importe numa pasta nova (ga.py iniciar) e compare.")
    bruto = ged.read_bytes()
    novos = converter(texto_de(bruto), hoje)
    destino = arq / "documents/originals" / ged.name
    if destino.exists():
        raise SystemExit(f"{destino} já existe. Nada foi mudado.")
    novos["sources"] = [{"id": f"F{len(dados['sources']) + 1:04}", "titulo": f"Árvore em GEDCOM: {ged.name}", "tipo": "gedcom", "natureza": "autoral"}]
    novos["documents"] = [{"id": f"D{len(dados['documents']) + 1:04}", "arquivo": destino.relative_to(arq).as_posix(), "sha256": ga.sha(ged),
                           "titulo": f"GEDCOM importado: {ged.name}", "fonte": novos["sources"][0]["id"], "classe": "analise"}]
    ruins = [e for t, regs in novos.items() for r in regs for e in ga.confere_campos(r, ga.ESQUEMAS[t], f"{t}/{r['id']}")]
    if ruins:
        raise SystemExit("\n".join(ruins))
    destino.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ged, destino)
    for t, regs in novos.items():
        for r in regs:
            ga.anexar(arq, t, r)
    return novos


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arquivo")
    ap.add_argument("gedcom")
    a = ap.parse_args(argv)
    novos = importar(a.arquivo, a.gedcom)
    vivos = sum(p["vivo"] for p in novos["people"])
    print(f"{len(novos['people'])} pessoas ({vivos} tratadas como vivas), {len(novos['relationships'])} ligações, {len(novos['events'])} casamentos.")
    print("Ficam só no original: notas, fontes citadas, fotos e outros acontecimentos. Agora rode ga.py validar e ga.py homonimos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
