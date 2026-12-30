#!/usr/bin/env python3
"""Genealogia Aberta: guarda, confere e reaproveita uma pesquisa de família.

O arquivo da família fica em OUTRA pasta. Este programa recebe o caminho dela.

  ga.py iniciar ARQUIVO                      cria um arquivo de família vazio
  ga.py registrar ARQUIVO TABELA             lê um registro em JSON e guarda com número novo
  ga.py validar ARQUIVO                      confere campos, ligações, datas, provas e arquivos
  ga.py homonimos ARQUIVO [--nome "..."]     mostra quem pode ser repetido ou homônimo
  ga.py ja-pesquisei ARQUIVO "TERMO" [--onde "..."]   evita repetir busca
  ga.py reavaliar ARQUIVO                    lista as buscas que vale a pena refazer
  ga.py retomar ARQUIVO ["nome ou P0001"]    mostra o que ficou em aberto e o próximo passo
  ga.py pontes ARQUIVO ["nome ou P0001"]     grupos sem ligação provada e as pistas entre eles
  ga.py duvidas ARQUIVO                      lista as leituras em dúvida nas transcrições
  ga.py ordem LISTA                          lista "número, data" de um livro: o que sai da ordem
  ga.py mudancas ANTES DEPOIS                o que uma correção de texto mudou em nome, data ou número
  ga.py indices ARQUIVO                      refaz os índices em indexes/
  ga.py backup ARQUIVO                       cópia compactada em backups/
  ga.py privacidade REPO [--arquivo ARQUIVO] procura dado de família no repo e no histórico Git

Python 3.9 ou mais novo, sem instalar nada.
"""
import argparse
import datetime
import difflib
import hashlib
import json
import re
import subprocess
import sys
import tarfile
import unicodedata
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TABELAS = {
    "people": "people/people.jsonl",
    "relationships": "relationships/relationships.jsonl",
    "sources": "sources/sources.jsonl",
    "documents": "documents/documents.jsonl",
    "evidence": "evidence/evidence.jsonl",
    "searches": "research-log/searches.jsonl",
    "hypotheses": "hypotheses/hypotheses.jsonl",
    "clues": "hypotheses/clues.jsonl",
    "conflicts": "conflicts/conflicts.jsonl",
    "questions": "unresolved-questions/questions.jsonl",
    "events": "timelines/events.jsonl",
    "places": "places/places.jsonl",
    "narratives": "narratives/narratives.jsonl",
}
OPCIONAIS = {"places", "narratives"}  # arquivos criados antes do Atlas não têm estas tabelas
PASTAS = [
    "family-tree", "people", "relationships", "sources", "documents/originals", "photographs", "evidence",
    "research-log", "hypotheses", "conflicts", "unresolved-questions", "historical-context", "timelines",
    "migration-records", "interviews", "places", "narratives", "family-book/chapters", "indexes", "reports", "logs", "backups",
]
ESQUEMAS = {t: json.loads((RAIZ / "schemas" / f"{t}.json").read_text("utf-8")) for t in TABELAS}
TIPOS = {"string": str, "array": list, "object": dict, "boolean": bool, "number": (int, float)}
IMAGENS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".svg"}  # as que o navegador mostra
MIDIA = {".ged", ".gedcom", ".pdf", ".jpg", ".jpeg", ".png", ".heic", ".tif", ".tiff", ".mp3", ".m4a", ".wav", ".mp4", ".webarchive"}


# ---------- leitura e escrita ----------

def ler(arq):
    """Devolve {tabela: [registros]} e os erros de leitura."""
    dados, erros = {}, []
    for t, caminho in TABELAS.items():
        dados[t] = []
        p = Path(arq) / caminho
        if not p.exists():
            if t not in OPCIONAIS:
                erros.append(f"falta {caminho}")
            continue
        for n, linha in enumerate(p.read_text("utf-8").splitlines(), 1):
            if linha.strip():
                try:
                    dados[t].append(json.loads(linha))
                except json.JSONDecodeError as e:
                    erros.append(f"{caminho}:{n}: JSON inválido ({e.msg})")
    return dados, erros


def anexar(arq, tabela, registro):
    destino = Path(arq) / TABELAS[tabela]
    destino.parent.mkdir(exist_ok=True)
    with open(destino, "a", encoding="utf-8") as f:
        f.write(json.dumps(registro, ensure_ascii=False) + "\n")


def iniciar(arq):
    arq = Path(arq).resolve()
    if arq == RAIZ or RAIZ in arq.parents:
        raise SystemExit("O arquivo da família não pode ficar dentro do projeto público. Escolha outra pasta.")
    if arq.exists() and any(arq.iterdir()):
        raise SystemExit(f"{arq} já existe e não está vazia. Nada foi mudado.")
    for p in PASTAS:
        (arq / p).mkdir(parents=True, exist_ok=True)
        (arq / p / ".gitkeep").touch()
    for c in TABELAS.values():
        (arq / c).touch()


# ---------- nomes ----------

def limpo(texto):
    t = unicodedata.normalize("NFD", texto.lower())
    return re.sub(r"[^a-z0-9]+", " ", "".join(c for c in t if unicodedata.category(c) != "Mn")).strip()


def chave(nome):
    """Forma única para grafias antigas: Thereza Mello e Teresa Melo dão o mesmo."""
    p = [x for x in limpo(nome).split() if x not in {"de", "da", "do", "das", "dos", "e", "y"}]
    t = " ".join(p)
    for a, b in (("ph", "f"), ("th", "t"), ("y", "i"), ("ct", "t"), ("pt", "t"), ("gn", "n"), ("mn", "n"), ("z", "s"), ("ch", "x"), ("k", "c"), ("w", "v")):
        t = t.replace(a, b)
    return re.sub(r"([a-z])\1", r"\1", t)


def ano(data):
    m = re.search(r"\d{4}", data or "")
    return int(m[0]) if m else None


def nascimento(p):
    return ano(p.get("nascimento", {}).get("data"))


def morte(p):
    return ano(p.get("morte", {}).get("data"))


def parentes(dados):
    r = defaultdict(set)
    for x in dados["relationships"]:
        r[x["de"]].add((x["tipo"], "para", x["para"]))
        r[x["para"]].add((x["tipo"], "de", x["de"]))
    return r


def homonimos(dados, nome=None):
    """Pares de fichas com o mesmo nome. Só aponta: quem decide é a prova."""
    grupos, par = defaultdict(dict), parentes(dados)
    for p in dados["people"]:
        for n in [p["nome"], *p.get("variantes", [])]:
            grupos[chave(n)][p["id"]] = p
    if nome:
        grupos = {chave(nome): grupos.get(chave(nome), {})}
        return [(p, None, "mesmo nome no arquivo") for g in grupos.values() for p in g.values()]
    vistos, saida = set(), []
    for g in grupos.values():
        ids = sorted(g)
        for i, a in enumerate(ids):
            for b in ids[i + 1:]:
                if (a, b) in vistos:
                    continue
                vistos.add((a, b))
                na, nb = nascimento(g[a]), nascimento(g[b])
                if par[a] & par[b]:
                    motivo = "mesmo nome e parente em comum: provável ficha repetida"
                elif na and nb and abs(na - nb) > 10:
                    motivo = f"nascimentos distantes ({na} e {nb}): prováveis homônimos"
                else:
                    motivo = "mesmo nome, sem dado que separe: manter separados até haver prova"
                saida.append((g[a], g[b], motivo))
    return saida


# ---------- leitura de manuscrito ----------

def duvidas(dados):
    """Cada marca com "?" nas transcrições, como [Curió/Cunha?], com a linha em que está."""
    return [f"{d['id']} | {d.get('arquivo', '')} | {marca} | {linha.strip()}"
            for d in dados["documents"] for linha in (d.get("transcricao") or "").splitlines()
            for marca in re.findall(r"\[[^\]\n]*\?\]", linha)]


def ordem(texto):
    """Linhas "número, data" (1890, 1890-09 ou 1890-09-12), na ordem do livro."""
    avisos, antes = [], None
    for linha in filter(str.strip, texto.splitlines()):
        m = re.fullmatch(r"\s*(\d+)\s*[,;]\s*(\d{4}(?:-\d\d){0,2})\s*", linha)
        if not m:
            avisos.append(f"não li: {linha.strip()}")
            continue
        n, data = int(m[1]), m[2]
        if antes:
            n0, d0 = antes
            curta = min(len(d0), len(data))  # só compara o que as duas datas dizem
            if data[:curta] < d0[:curta]:
                avisos.append(f"a data volta: {n0} ({d0}) e depois {n} ({data}). Confira as duas na imagem")
            if n != n0 + 1 and not (n == 1 and data[:4] > d0[:4]):
                avisos.append(f"o número pula ou repete: {n0} e depois {n}")
        antes = n, data
    return avisos


def mudancas(antes, depois):
    """Trocas que mexem em número, palavra com maiúscula ou marca de dúvida. Pontuação não conta."""
    a, b = ([x for p in t.split() if (x := p.strip(".,;:!?()\"'"))] for t in (antes, depois))
    trocas = []
    for op, i, j, k, m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        pares = zip(a[i:j], b[k:m]) if j - i == m - k else [(" ".join(a[i:j]), " ".join(b[k:m]))]
        trocas += [(x, y) for x, y in pares if any(c.isdigit() or c.isupper() or c in "[]" for c in x + y)]
    return trocas


# ---------- pontes entre famílias ----------

PROVADO = {"fato_documentado", "relato_familiar", "evidencia_indireta", "inferencia"}
PERTO = 30  # anos entre dois registros no mesmo lugar para contar como pista


def grupos(dados):
    """Pessoas ligadas por prova, relato ou dedução. Hipótese não junta ninguém."""
    viz = {p["id"]: set() for p in dados["people"]}
    for r in dados["relationships"]:
        if r["nivel"] in PROVADO and r["de"] in viz and r["para"] in viz:
            viz[r["de"]].add(r["para"])
            viz[r["para"]].add(r["de"])
    vistos, saida = set(), []
    for i in sorted(viz):
        if i in vistos:
            continue
        grupo, fila = [], [i]
        vistos.add(i)
        while fila:
            x = fila.pop()
            grupo.append(x)
            novos = viz[x] - vistos
            vistos |= novos
            fila += novos
        saida.append(sorted(grupo))
    return sorted(saida, key=lambda g: (-len(g), g[0]))


def pontes(dados, quem=None):
    """Linhas com as pistas entre grupos. Só aponta onde procurar: não conclui parentesco."""
    gente = {p["id"]: p for p in dados["people"]}
    lista = grupos(dados)
    de_quem = {i: n for n, g in enumerate(lista) for i in g}
    alvo = set()
    if quem:
        ids = {quem} if quem in gente else {p["id"] for p, _, _ in homonimos(dados, quem)}
        alvo = {de_quem[i] for i in ids}
        if not alvo:
            return [f"Ninguém no arquivo com '{quem}'."]
    pistas = defaultdict(lambda: defaultdict(set))  # (grupo, grupo) -> tipo de pista -> itens

    def anota(a, b, tipo, item):
        if a != b and (not alvo or alvo & {a, b}):
            pistas[tuple(sorted((a, b)))][tipo].add(item)

    for r in dados["relationships"]:
        if r["nivel"] == "hipotese" and r["de"] in de_quem and r["para"] in de_quem:
            anota(de_quem[r["de"]], de_quem[r["para"]], 1, f"{r['id']} ({r.get('justificativa', 'sem motivo anotado')})")
    junto = defaultdict(set)  # pessoa -> grupos com quem divide papel
    lugares = defaultdict(lambda: defaultdict(set))  # lugar -> grupo -> anos
    for x in [*dados["evidence"], *(e for e in dados["events"] if e.get("tipo") != "contexto")]:
        presentes = [i for i in x.get("pessoas", []) if i in de_quem and not gente[i]["vivo"]]
        gs = {de_quem[i] for i in presentes}
        for i in presentes:
            junto[i] |= gs
        for a in gs:
            for b in gs:
                if a < b:
                    anota(a, b, 0, x["id"])
            if x.get("lugar") and ano(x.get("data")):
                lugares[x["lugar"]][a].add(ano(x["data"]))
    for i, gs in junto.items():
        for a in gs:
            for b in gs:
                if a < b and de_quem[i] not in (a, b):
                    anota(a, b, 2, f"{i} {gente[i]['nome']}")
    nomes_lugar = {g["id"]: g["nome"] for g in dados["places"]}
    for lugar, por in lugares.items():
        for a in por:
            for b in por:
                if a < b and any(abs(x - y) <= PERTO for x in por[a] for y in por[b]):
                    anota(a, b, 3, nomes_lugar.get(lugar, lugar))
    sobrenomes = defaultdict(dict)  # forma única -> grupo -> como se escreve
    for p in dados["people"]:
        if p["vivo"]:
            continue
        for n in [p["nome"], *p.get("variantes", [])]:
            for s in n.split()[1:]:
                if limpo(s) not in {"de", "da", "do", "das", "dos", "e", "y", "filho", "junior", "neto", "sobrinho"}:
                    sobrenomes[chave(s)].setdefault(de_quem[p["id"]], s)
    for por in sobrenomes.values():
        for a in por:
            for b in por:
                if a < b:
                    anota(a, b, 4, por[a])

    if not pistas:
        return [f"{len(lista)} grupos sem ligação provada entre si. Nenhuma pista em comum ainda."]
    rotulos = ("mesmo papel", "hipótese", "aparece em papéis dos dois", f"mesmo lugar, até {PERTO} anos de diferença", "sobrenome")
    peso = (16, 8, 4, 2, 1)
    ordem = sorted(pistas, key=lambda par: (-sum(peso[t] for t in pistas[par]), par))
    saida = [f"{len(lista)} grupos sem ligação provada entre si. Pista não é parentesco."]
    for a, b in ordem[:20]:
        saida.append("")
        for n in (a, b):
            g = lista[n]
            saida.append(f"G{n + 1} ({len(g)}): " + ", ".join(f"{i} {gente[i]['nome']}" for i in g[:4]) + (" e outros" if len(g) > 4 else ""))
        saida += [f"  {rotulos[t]}: {'; '.join(sorted(pistas[a, b][t]))}" for t in sorted(pistas[a, b])]
    if len(ordem) > 20:
        saida += ["", f"Mais {len(ordem) - 20} pares com pistas mais fracas. Peça por uma pessoa para ver os dela."]
    return saida


# ---------- conferência ----------

def confere_campos(reg, esq, onde):
    erros = [f"{onde}: falta '{c}'" for c in esq.get("required", []) if c not in reg]
    for k, val in reg.items():
        regra = esq.get("properties", {}).get(k)
        if regra is None:
            if esq.get("additionalProperties") is False:
                erros.append(f"{onde}: campo desconhecido '{k}'")
            continue
        erros += confere_valor(val, regra, f"{onde}.{k}")
    return erros


def confere_valor(val, regra, onde):
    if not isinstance(val, TIPOS[regra["type"]]):
        return [f"{onde}: devia ser {regra['type']}"]
    if "enum" in regra and val not in regra["enum"]:
        return [f"{onde}: '{val}' não está em {regra['enum']}"]
    if "pattern" in regra and not re.search(regra["pattern"], val):
        return [f"{onde}: '{val}' fora do formato"]
    if regra["type"] == "array":
        return [e for i, v in enumerate(val) for e in confere_valor(v, regra["items"], f"{onde}[{i}]")]
    if regra["type"] == "object" and "properties" in regra:
        return confere_campos(val, regra, onde)
    return []


def referencias(tabela, reg, esq=None):
    for k, regra in (esq or ESQUEMAS[tabela])["properties"].items():
        item = regra.get("items", {})
        alvo = regra.get("x-ref") or item.get("x-ref")
        if alvo and k in reg:
            for v in reg[k] if isinstance(reg[k], list) else [reg[k]]:
                yield k, alvo, v
        elif "properties" in item:
            for i, parte in enumerate(reg.get(k, []), 1):
                yield from ((f"{k}[{i}].{c}", a, v) for c, a, v in referencias(tabela, parte, item))


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def validar(arq):
    arq = Path(arq)
    dados, erros = ler(arq)
    avisos, ids = [], {t: set() for t in TABELAS}
    for t, regs in dados.items():
        for r in regs:
            onde = f"{t}/{r.get('id', '?')}"
            erros += confere_campos(r, ESQUEMAS[t], onde)
            if r.get("id") in ids[t]:
                erros.append(f"{onde}: número repetido")
            ids[t].add(r.get("id"))
    if erros:  # campo fora do formato: seguir as ligações quebraria
        return erros, avisos
    for t, regs in dados.items():
        for r in regs:
            erros += [f"{t}/{r['id']}.{k}: {v} não existe em {a}" for k, a, v in referencias(t, r) if v not in ids[a]]
    if erros:  # sem estrutura certa, as contas abaixo não valem
        return erros, avisos

    gente = {p["id"]: p for p in dados["people"]}
    for p in gente.values():
        n, m = nascimento(p), morte(p)
        if n and m and m < n:
            erros.append(f"people/{p['id']}: morreu antes de nascer")
        if n and m and m - n > 115:
            avisos.append(f"people/{p['id']}: viveu {m - n} anos")
        if p["vivo"] and ("morte" in p or "nascimento" in p):
            erros.append(f"people/{p['id']}: pessoa viva com data ou lugar. Guarde só nome e ligações")

    pais = defaultdict(list)
    for r in dados["relationships"]:
        a, b, onde = gente[r["de"]], gente[r["para"]], f"relationships/{r['id']}"
        if a is b:
            erros.append(f"{onde}: a pessoa está ligada a ela mesma")
        if r["nivel"] == "fato_documentado" and not r.get("evidencias"):
            erros.append(f"{onde}: fato documentado sem evidência")
        if r["nivel"] != "fato_documentado" and not (r.get("justificativa") or r.get("evidencias")):
            avisos.append(f"{onde}: sem justificativa")
        if r["tipo"] == "conjuge":
            continue
        pais[r["para"]].append(r)
        na, nb, ma = nascimento(a), nascimento(b), morte(a)
        if na and nb and nb - na < 12:
            erros.append(f"{onde}: {r['tipo']} com {nb - na} anos no nascimento do filho")
        if na and nb and nb - na > (55 if r["tipo"] == "mae" else 80):
            avisos.append(f"{onde}: {r['tipo']} com {nb - na} anos no nascimento do filho")
        if ma and nb and nb > ma + (1 if r["tipo"] == "pai" else 0):
            erros.append(f"{onde}: filho nascido depois da morte de {r['tipo']}")
    for f, rs in pais.items():
        for tipo in ("pai", "mae"):
            firmes = [r for r in rs if r["tipo"] == tipo and r["nivel"] not in ("hipotese", "contraditoria")]
            if len(firmes) > 1:
                erros.append(f"people/{f}: mais de um registro de {tipo} ({', '.join(r['id'] for r in firmes)}). Use nível contraditoria ou resolva")

    estado = {}
    for inicio in list(pais):  # ninguém pode ser antepassado de si mesmo
        pilha = [(inicio, False)]
        while pilha:
            x, saindo = pilha.pop()
            if saindo:
                estado[x] = 2
            elif estado.get(x) is None:
                estado[x] = 1
                pilha.append((x, True))
                pilha += [(r["de"], False) for r in pais.get(x, []) if estado.get(r["de"]) != 2]
            elif estado[x] == 1:
                erros.append(f"people/{x}: é antepassado de si mesmo")

    telas = {d["id"] for d in dados["documents"] if d.get("classe") == "captura_de_tela"}
    for e in dados["events"]:
        prova = e.get("evidencias") or (e.get("tipo") == "contexto" and e.get("fontes"))
        if e["nivel"] == "fato_documentado" and not prova:
            erros.append(f"events/{e['id']}: fato documentado sem evidência")
    nomes = {}
    for g in dados["places"]:
        if ("lat" in g) != ("lon" in g) or not (-90 <= g.get("lat", 0) <= 90 and -180 <= g.get("lon", 0) <= 180):
            erros.append(f"places/{g['id']}: latitude e longitude vão juntas, em graus")
        for n in {limpo(n) for n in [g["nome"], *g.get("variantes", [])]}:
            if n in nomes:
                erros.append(f"places/{g['id']}: '{n}' já é nome de {nomes[n]}")
            nomes[n] = g["id"]
        if g.get("certeza") == "contestado" and not g.get("conflito"):
            avisos.append(f"places/{g['id']}: contestado, mas sem o conflito que mostra as versões")
        if g.get("conflito") and not g.get("certeza"):
            erros.append(f"places/{g['id']}: tem conflito, mas não diz a certeza (possivel ou contestado)")
    for c in dados["conflicts"]:
        if "detalhes" in c and len(c["detalhes"]) != len(c["versoes"]):
            erros.append(f"conflicts/{c['id']}: {len(c['versoes'])} versões e {len(c['detalhes'])} detalhes. Vai um para cada, na mesma ordem")
    precisa = {"documentado": "evidencias", "relato": "evidencias", "contexto": "fontes"}
    for h in dados["narratives"]:
        for i, x in enumerate(h["etapas"], 1):
            campo = precisa.get(x["voz"])
            if campo and not x.get(campo):
                erros.append(f"narratives/{h['id']}: etapa {i}, voz {x['voz']}, sem {campo}")
    papeis = {d["id"]: d for d in dados["documents"]}
    for e in dados["evidence"]:
        papel = papeis.get(e.get("documento"), {})
        lidos = [papel.get("transcricao"), papel.get("ocr") if e["lido"] == "transcricao_automatica" else None]
        lidos = [" ".join(x.split()) for x in lidos if x]
        trechos = [" ".join(x.split()) for x in re.split(r"\[\.\.\.\]|\[…\]", e.get("palavras_exatas", ""))]
        if lidos and not any(all(x in texto for x in trechos) for texto in lidos):
            avisos.append(f"evidence/{e['id']}: palavras_exatas não estão na transcrição de {e['documento']}. Volte à imagem")
        if not (e.get("fonte") or e.get("documento")):
            erros.append(f"evidence/{e['id']}: sem fonte nem documento")
        if e.get("documento") in telas and e.get("lido") != "indice":
            erros.append(f"evidence/{e['id']}: tela de resultado não vale como documento lido. Use lido: indice")
    for s in dados["searches"]:
        onde = f"searches/{s['id']}"
        if not [t for t in s["termos"] if t.strip()]:
            erros.append(f"{onde}: busca sem os termos usados")
        if s["resultado"] == "encontrado" and not (s.get("achado") or s.get("evidencias")):
            erros.append(f"{onde}: diz que achou, mas não diz o quê")
        if s["resultado"] == "negativo" and not (s.get("controle") or s.get("limitacoes")):
            avisos.append(f"{onde}: negativo sem controle nem limitação anotada")
        if s.get("execucao") and not (arq / s["execucao"]).is_file():
            erros.append(f"{onde}: registro da automação não encontrado ({s['execucao']})")
        for p in s.get("pessoas", []):
            if gente[p]["vivo"]:
                erros.append(f"{onde}: busca sobre pessoa viva ({p})")

    registrados, por_hash = set(), {}
    for d in dados["documents"]:
        p, onde = arq / d["arquivo"], f"documents/{d['id']}"
        registrados.add(d["arquivo"])
        if arq.resolve() not in p.resolve().parents:
            erros.append(f"{onde}: arquivo fora do acervo")
        elif not p.is_file():
            erros.append(f"{onde}: arquivo não encontrado ({d['arquivo']})")
        elif sha(p) != d["sha256"]:
            erros.append(f"{onde}: o original mudou ({d['arquivo']})")
        if r := d.get("recorte"):
            if not (0 <= r["esquerda"] < r["direita"] <= 1 and 0 <= r["topo"] < r["base"] <= 1):
                erros.append(f"{onde}: área do recorte inválida. Esquerda antes da direita, topo antes da base, de 0 a 1")
            if not r["alt"].strip():
                erros.append(f"{onde}: recorte sem texto alternativo")
            if p.suffix.lower() not in IMAGENS:
                erros.append(f"{onde}: recorte só vale para imagem ({', '.join(sorted(IMAGENS))})")
        elif d["sha256"] in por_hash:  # vários recortes podem sair da mesma página
            avisos.append(f"{onde}: cópia idêntica de {por_hash[d['sha256']]}")
        por_hash.setdefault(d["sha256"], d["id"])
    for base in ("documents/originals", "photographs"):
        for p in sorted((arq / base).rglob("*")):
            rel = p.relative_to(arq).as_posix()
            if p.is_file() and p.name != ".gitkeep" and rel not in registrados:
                avisos.append(f"{rel}: sem registro em documents")

    prefixo = {ESQUEMAS[t]["x-prefixo"]: t for t in TABELAS}
    for cap in sorted((arq / "family-book").rglob("*.md")):
        texto, rel = cap.read_text("utf-8"), cap.relative_to(arq)
        citados = re.findall(r"\[([A-Z])(\d{4,})\]", texto)
        erros += [f"{rel}: cita {a}{n}, que não existe" for a, n in citados if a not in prefixo or a + n not in ids[prefixo[a]]]
        if "chapters" in rel.parts and not any(a in "EDF" for a, _ in citados):
            erros.append(f"{rel}: capítulo sem nenhuma evidência citada")
    return erros, avisos


# ---------- buscas ----------

def bate(a, b):
    a, b = chave(a), chave(b)
    return bool(a and b) and (f" {a} " in f" {b} " or f" {b} " in f" {a} ")


def ja_pesquisei(dados, termo, onde=None):
    return [
        s for s in dados["searches"]
        if any(bate(termo, t) for t in s["termos"] + s.get("variacoes", []))
        and (not onde or limpo(onde) in limpo(s["onde"] + " " + s.get("colecao", "")))
    ]


def reavaliar(dados, hoje=None):
    hoje = hoje or datetime.date.today().isoformat()
    gente, fila = {p["id"]: p for p in dados["people"]}, []
    tentados = defaultdict(set)
    for s in dados["searches"]:
        if s["resultado"] != "falhou":
            tentados[s["onde"]] |= {chave(t) for t in s["termos"] + s.get("variacoes", [])}
    for s in dados["searches"]:
        por = []
        if s["resultado"] == "falhou" and not {chave(t) for t in s["termos"]} <= tentados[s["onde"]]:
            por.append("a busca falhou, não vale como negativa")
        if s.get("rever_em", "9999") <= hoje:
            por.append(s.get("rever_porque") or f"revisão marcada para {s['rever_em']}")
        for campo, txt in (("colecao_atualizada_em", "a coleção foi atualizada"), ("colecao_indexada_em", "saiu índice novo")):
            if s.get(campo, "") > s["data"]:
                por.append(f"{txt} em {s[campo]}, depois da busca")
        if s["resultado"] == "negativo" and s.get("detalhe") != "resumo":
            for p in s.get("pessoas", []):
                novas = [n for n in gente[p].get("variantes", []) if chave(n) not in tentados[s["onde"]]]
                if novas:
                    por.append("grafias ainda não tentadas: " + ", ".join(novas))
        if por:
            fila.append((s, por))
    return fila


def retomar(dados, quem=None, hoje=None):
    """Linhas com o que está em aberto, do arquivo todo ou de uma pessoa."""
    gente = {p["id"]: p for p in dados["people"]}
    ids, saida = set(), []
    if quem:
        ids = {quem} if quem in gente else {p["id"] for p, _, _ in homonimos(dados, quem)}
        if not ids:
            return [f"Ninguém no arquivo com '{quem}'."]
        saida = [f"{i} {gente[i]['nome']}" for i in sorted(ids)]
    meus = lambda t: [r for r in dados[t] if not ids or ids & set(r.get("pessoas", []))]

    def bloco(titulo, linhas):
        if linhas:
            saida.extend(["", titulo, *("  " + x for x in linhas)])

    bloco("Perguntas abertas", [f"{q['id']} {q['pergunta']}" + (f" | caminho: {q['caminho']}" if q.get("caminho") else "")
                                for q in meus("questions") if q.get("situacao") != "respondida"])
    bloco("Hipóteses abertas", [f"{h['id']} {h['texto']} | teste: {h['teste']}" for h in meus("hypotheses") if h["situacao"] == "aberta"])
    bloco("Contradições abertas", [f"{c['id']} {c['assunto']}" for c in meus("conflicts") if c["situacao"] == "aberto"])
    bloco("Pistas abertas", [f"{x['id']} {x['o_que']} | próximo: {x['proximo_passo']}" for x in meus("clues") if x.get("situacao", "aberta") == "aberta"])
    bloco("Ligações em que falta algo", [f"{r['id']} {gente[r['de']]['nome']} ({r['tipo']}) de {gente[r['para']]['nome']}: {r['falta']}"
                                        for r in dados["relationships"] if r.get("falta") and (not ids or ids & {r["de"], r["para"]})])
    buscas = sorted(meus("searches"), key=lambda s: (s["data"], s["id"]), reverse=True)
    bloco("Buscas, da mais nova para a mais antiga", [
        f"{s['id']} {s['data']} {s['onde']} | {s['resultado']}"
        + "".join(f" | {rotulo}: {s[c]}" for c, rotulo in (("imagens_vistas", "imagens vistas"), ("proximos", "próximo")) if s.get(c))
        for s in buscas])
    minhas = {s["id"] for s in buscas}
    bloco("Vale refazer", [f"{s['id']} {s['onde']}: {' / '.join(por)}" for s, por in reavaliar(dados, hoje) if s["id"] in minhas])
    return saida or ["Nada em aberto."]


# ---------- registrar, índices e cópia ----------

def registrar(arq, tabela, reg, distinto=False):
    dados, erros = ler(arq)
    if erros:
        raise SystemExit("\n".join(erros))
    esq = ESQUEMAS[tabela]
    if tabela == "people" and not distinto:
        iguais = homonimos(dados, reg.get("nome", ""))
        if iguais:
            raise SystemExit("Já existe: " + ", ".join(f"{p['id']} {p['nome']}" for p, _, _ in iguais) + ". Se for outra pessoa, use --outra-pessoa e diga em notas o que separa as duas.")
    if tabela == "searches":
        for s in dados["searches"]:
            if s["onde"] == reg.get("onde") and s.get("colecao") == reg.get("colecao") and s.get("periodo") == reg.get("periodo") and s["termos"] == reg.get("termos") and s["resultado"] != "falhou" and s.get("imagens_vistas") == reg.get("imagens_vistas") and not reg.get("observacoes"):
                raise SystemExit(f"Busca idêntica à {s['id']}, de {s['data']}. Para repetir, explique o motivo em 'observacoes'.")
    ultimo = max((int(r["id"][1:]) for r in dados[tabela]), default=0)
    novo = {"id": f"{esq['x-prefixo']}{ultimo + 1:04}", **{k: v for k, v in reg.items() if k != "id"}}
    ids = {t: {r["id"] for r in regs} for t, regs in dados.items()}
    erros = confere_campos(novo, esq, tabela)
    if not erros:
        erros = [f"{k}: {v} não existe em {a}" for k, a, v in referencias(tabela, novo) if v not in ids[a]]
    if erros:
        raise SystemExit("\n".join(erros))
    anexar(arq, tabela, novo)
    return novo["id"]


MARCA = {"fato_documentado": ("doc", "🟢"), "relato_familiar": ("rel", "🔵"), "evidencia_indireta": ("ind", "🟡")}
SEM_PROVA = ("nao", "⚪")


def data_br(d):
    pre = {"~": "cerca de ", "<": "antes de ", ">": "depois de "}.get(d[:1], "")
    return pre + "/".join(reversed(d.lstrip("~<>").split("-")))


def arvore(dados):
    """Árvore de quem tem ramo terminado em ":1": mapas que o GitHub desenha, lista e filhos."""
    gente = {p["id"]: p for p in dados["people"]}
    pais, filhos = defaultdict(list), defaultdict(dict)
    for r in sorted(dados["relationships"], key=lambda r: r["tipo"] != "pai"):
        if r["tipo"] in ("pai", "mae"):
            pais[r["para"]].append((r["de"], r["nivel"]))
            filhos[r["de"]].setdefault(r["para"], r["nivel"])
    marca = lambda nivel: MARCA.get(nivel, SEM_PROVA)

    def rotulo(i):
        p = gente[i]
        if p["vivo"]:
            return p["nome"]
        n, m = (p.get(c, {}).get("texto") or data_br(p.get(c, {}).get("data", "")) for c in ("nascimento", "morte"))
        return p["nome"] + "".join(f", {v} {d}" for v, d in (("n.", n), ("m.", m)) if d)

    def mapa(raiz, fundo):
        L, vistos, fila = ["```mermaid", "flowchart LR"], {raiz}, [(raiz, 0)]
        no = lambda i, c: f'  {i}["{rotulo(i).replace(chr(34), chr(39)).replace(", ", "<br>", 1)}"]:::{c}'
        L.append(no(raiz, "raiz"))
        for i, g in fila:
            for de, nivel in pais[i] if g < fundo else []:
                if de not in vistos:
                    vistos.add(de)
                    fila.append((de, g + 1))
                    L.append(no(de, marca(nivel)[0]))
                L.append(f"  {i} {'-->' if marca(nivel)[0] in ('doc', 'rel') else '-.->'} {de}")
        return L + ["  classDef raiz fill:#fff,stroke:#333,stroke-width:3px,color:#111", "  classDef doc fill:#d3f0d8,stroke:#2b7a3d,color:#111",
                    "  classDef rel fill:#d6e6fa,stroke:#2f5f9e,color:#111", "  classDef ind fill:#fbeeb8,stroke:#94751a,color:#111",
                    "  classDef nao fill:#eee,stroke:#888,stroke-dasharray:4 3,color:#111", "```", ""]

    def lista(i, simbolo, g, caminho):
        yield f"{'  ' * g}- {simbolo} {rotulo(i)} `{i}`"
        for de, nivel in pais[i]:
            if de not in caminho:
                yield from lista(de, marca(nivel)[1], g + 1, caminho | {de})

    def sobe(i, vistos):
        if i not in vistos:
            vistos.append(i)
            for de, _ in pais[i]:
                sobe(de, vistos)
        return vistos

    L = ["A cor diz a prova de que a pessoa é pai ou mãe da anterior: 🟢 documento, 🔵 relato da família, 🟡 prova indireta, ⚪ ainda sem confirmação.", ""]
    raizes = [p["id"] for p in dados["people"] if p.get("ramo", "").endswith(":1")]
    for raiz in raizes:
        L += [f"## {gente[raiz]['nome']}", "", *mapa(raiz, 3)]
        for i in [avo for pai, _ in pais[raiz] for avo, _ in pais[pai] if pais[avo]]:
            L += [f"### A linha de {gente[i]['nome']}", "", *mapa(i, 4)]
        L += ["<details><summary>Lista completa, até onde se chegou</summary>", "", *lista(raiz, "👤", 0, {raiz}), "", "</details>", "",
              "<details><summary>Os filhos de cada um</summary>", ""]
        casais = defaultdict(list)
        for i in sobe(raiz, []):
            casais[frozenset(filhos[i].items())].append(gente[i]["nome"])
        for prole, nomes in casais.items():
            if len(prole) > 1:
                L.append(f"- **{' e '.join(nomes)}**: " + ", ".join(f"{marca(n)[1]} {gente[f]['nome']}" for f, n in sorted(prole)))
        L += ["", "</details>", ""]
    return L if raizes else ["Ninguém tem ramo terminado em `:1`, que marca de quem a árvore parte."]


def indices(arq):
    arq = Path(arq)
    dados, _ = ler(arq)
    gente = {p["id"]: p for p in dados["people"]}
    quem = lambda i: gente[i]["nome"]
    aviso = "Feito por ga.py indices. Não edite à mão.\n\n"

    (arq / "indexes").mkdir(exist_ok=True)

    def grava(nome, titulo, linhas):
        (arq / "indexes" / f"{nome}.md").write_text(f"# {titulo}\n\n{aviso}" + "\n".join(linhas) + "\n", "utf-8")

    conta = defaultdict(lambda: defaultdict(int))
    for t in ("documents", "evidence", "searches"):
        for r in dados[t]:
            for p in r.get("pessoas", []):
                conta[p][t] += 1
    L = ["| Nº | Nome | Nasceu | Morreu | Papéis | Evidências | Buscas |", "|---|---|---|---|---|---|---|"]
    for p in sorted(dados["people"], key=lambda p: limpo(p["nome"])):
        c = conta[p["id"]]
        n, m = ("viva", "") if p["vivo"] else (p.get("nascimento", {}).get("texto") or p.get("nascimento", {}).get("data", "?"), p.get("morte", {}).get("texto") or p.get("morte", {}).get("data", "?"))
        L.append(f"| {p['id']} | {p['nome']} | {n} | {m} | {c['documents'] or ''} | {c['evidence'] or ''} | {c['searches'] or ''} |")
    grava("pessoas", "Pessoas", L)

    L = ["| Nº | Data | O que é | De quem | Lido em | Arquivo |", "|---|---|---|---|---|---|"]
    for d in sorted(dados["documents"], key=lambda d: d.get("data", "9999")):
        L.append(f"| {d['id']} | {d.get('data', '?')} | {d['titulo']} | {', '.join(map(quem, d.get('pessoas', [])))} | {d.get('lido', '?')} | [{Path(d['arquivo']).name}](../{d['arquivo'].replace(' ', '%20')}) |")
    grava("documentos", "Documentos", L)

    L = []
    for onde in sorted({s["onde"] for s in dados["searches"]}):
        L += [f"\n## {onde}", "| Nº | Dia | Termos | Resultado | Rever em |", "|---|---|---|---|---|"]
        for s in (s for s in dados["searches"] if s["onde"] == onde):
            L.append(f"| {s['id']} | {s['data']} | {'; '.join(s['termos'])[:160]} | {s['resultado']} | {s.get('rever_em', '')} |")
    grava("pesquisas", "Onde já se pesquisou", L)

    lugares = defaultdict(set)
    for p in dados["people"]:
        for campo in ("nascimento", "morte"):
            if p.get(campo, {}).get("lugar"):
                lugares[p[campo]["lugar"]].add(p["id"])
    grava("lugares", "Lugares", [f"- **{l}**: " + ", ".join(sorted(map(quem, i))) for l, i in sorted(lugares.items())])
    L = [f"- **{e['data']}** {e['descricao']}" + (f" ({', '.join(map(quem, e['pessoas']))})" if e.get("pessoas") else "") + f" [{e['nivel']}]" + "".join(f" [{x}]" for x in e.get("evidencias", [])) for e in sorted(dados["events"], key=lambda e: e["data"].lstrip("~<>"))]
    grava("cronologia", "Cronologia", L)
    grava("arvore", "Árvore", arvore(dados))


def backup(arq):
    arq = Path(arq).resolve()
    destino = arq / "backups" / f"{arq.name}-{datetime.datetime.now():%Y%m%d-%H%M%S}.tar.gz"
    destino.parent.mkdir(exist_ok=True)  # o Git não guarda pasta vazia
    fora = {"backups", ".git", "atlas"}  # o atlas se refaz a qualquer hora
    with tarfile.open(destino, "x:gz") as t:
        t.add(arq, arq.name, filter=lambda i: None if len(Path(i.name).parts) > 1 and Path(i.name).parts[1] in fora else i)
    return destino


# ---------- privacidade ----------

PADROES = {
    "CPF": re.compile(r"(?<![\d.-])\d{3}\.\d{3}\.\d{3}-\d{2}(?!\d)"),
    "e-mail": re.compile(r"[\w.+-]+@(?!exemplo\.|example\.)[\w-]+\.[\w.]+"),
    "matrícula de certidão": re.compile(r"(?<!\d)(?!0{6})\d{6} ?\d{2} ?55 ?\d{4} ?\d ?\d{5} ?\d{3} ?\d{7}(?!\d)"),
    "telefone": re.compile(r"\(\d{2}\)\s?9?\d{4}-\d{4}"),
    "ficha do FamilySearch": re.compile(r"familysearch\.org/(?:[\w-]+/)?(?:tree/person|ark:)/?\S+"),
}


def conteudos(repo):
    """Nome e conteúdo de cada arquivo do disco (o git ignora o resto) e do histórico."""
    git = lambda *a, **k: subprocess.run(["git", "-C", str(repo), *a], capture_output=True, **k)
    r = git("ls-files", "-co", "--exclude-standard", "-z")
    if r.returncode:
        raise SystemExit(f"{repo} não é um repositório Git")
    for n in filter(None, r.stdout.decode("utf-8").split("\0")):
        if (Path(repo) / n).is_file():
            yield n, (Path(repo) / n).read_bytes()
    for linha in git("rev-list", "--objects", "--all").stdout.decode("utf-8", "replace").splitlines():
        h, _, n = linha.partition(" ")
        if n and git("cat-file", "-t", h).stdout.strip() == b"blob":
            yield f"histórico:{n}", git("cat-file", "blob", h).stdout
    yield "mensagens de commit", git("log", "--all", "--format=%B").stdout


def privacidade(repo, arq=None):
    achados, segredos, iguais = [], {}, {}
    tudo = list(conteudos(repo))
    # As imagens da família inventada: vale o conteúdo registrado no exemplo, não a pasta nem o nome.
    inventadas = {h for n, b in tudo if n.split(":")[-1] == "tests/example-archive/documents/documents.jsonl"
                  for h in re.findall(r'"sha256": ?"([0-9a-f]{64})"', b.decode("utf-8", "replace"))}
    if arq:
        dados, _ = ler(arq)
        for p in dados["people"]:
            for n in [p["nome"], *p.get("variantes", [])]:
                if len(limpo(n).split()) >= 3:
                    segredos[limpo(n)] = p["id"]
            for v in p.get("ids", {}).values():
                segredos[limpo(str(v))] = p["id"]
        for d in dados["documents"]:
            segredos[limpo(Path(d["arquivo"]).name)] = d["id"]
            iguais[d.get("sha256")] = d["id"]
    for nome, bruto in tudo:
        soma = hashlib.sha256(bruto).hexdigest()
        if soma in iguais:
            achados.append(f"{nome}: cópia de um documento do arquivo privado ({iguais[soma]})")
        if Path(nome).suffix.lower() in MIDIA and "docs/" not in nome and soma not in inventadas:
            achados.append(f"{nome}: tipo de arquivo que costuma ser documento de família")
        texto = bruto.decode("utf-8", "replace")
        plano = f" {limpo(nome)} {limpo(texto)} "
        achados += [f"{nome}: dado do arquivo privado ({i})" for s, i in segredos.items() if f" {s} " in plano]
        achados += [f"{nome}: {tipo}" for tipo, rx in PADROES.items() if rx.search(texto)]
    return sorted(set(achados))


# ---------- linha de comando ----------

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    cmd = {n: sub.add_parser(n) for n in ("iniciar", "registrar", "validar", "homonimos", "ja-pesquisei", "reavaliar", "retomar", "pontes", "duvidas", "ordem", "mudancas", "indices", "backup", "privacidade")}
    for n, p in cmd.items():
        p.add_argument({"privacidade": "repo", "ordem": "lista", "mudancas": "antes"}.get(n, "arquivo"))
    cmd["mudancas"].add_argument("depois")
    cmd["registrar"].add_argument("tabela", choices=TABELAS)
    cmd["registrar"].add_argument("--outra-pessoa", action="store_true")
    cmd["homonimos"].add_argument("--nome")
    cmd["ja-pesquisei"].add_argument("termo")
    cmd["ja-pesquisei"].add_argument("--onde")
    cmd["privacidade"].add_argument("--arquivo")
    cmd["retomar"].add_argument("quem", nargs="?")
    cmd["pontes"].add_argument("quem", nargs="?")
    a = ap.parse_args(argv)

    if a.cmd == "iniciar":
        iniciar(a.arquivo)
        print("Criado. Deixe esta pasta fora de qualquer repositório público.")
    elif a.cmd == "registrar":
        print(registrar(a.arquivo, a.tabela, json.load(sys.stdin), a.outra_pessoa))
    elif a.cmd == "validar":
        erros, avisos = validar(a.arquivo)
        print("\n".join([f"ERRO  {e}" for e in erros] + [f"aviso {x}" for x in avisos] + [f"{len(erros)} erros, {len(avisos)} avisos"]))
        return bool(erros)
    elif a.cmd == "ordem":
        print("\n".join(ordem(Path(a.lista).read_text("utf-8"))) or "Nada fora de ordem. Isso não prova que as datas estão certas.")
    elif a.cmd == "mudancas":
        trocas = mudancas(Path(a.antes).read_text("utf-8"), Path(a.depois).read_text("utf-8"))
        print("\n".join(f"{x!r} virou {y!r}" for x, y in trocas) or "Nenhum nome, data ou número mudou.")
    elif a.cmd == "indices":
        indices(a.arquivo)
        print("Índices refeitos.")
    elif a.cmd == "backup":
        print(backup(a.arquivo))
    elif a.cmd == "privacidade":
        achados = privacidade(a.repo, a.arquivo)
        print("\n".join(achados) or "Nada encontrado." + ("" if a.arquivo else " Sem --arquivo, os nomes da família não foram procurados."))
        return bool(achados)
    else:
        dados, erros = ler(a.arquivo)
        if erros:
            raise SystemExit("\n".join(erros))
        if a.cmd == "homonimos":
            for p, q, motivo in homonimos(dados, a.nome):
                print(f"{p['id']} {p['nome']}" + (f" | {q['id']} {q['nome']}" if q else "") + f" | {motivo}")
        elif a.cmd == "pontes":
            print("\n".join(pontes(dados, a.quem)))
        elif a.cmd == "duvidas":
            print("\n".join(duvidas(dados)) or "Nenhuma dúvida marcada.")
        elif a.cmd == "retomar":
            print("\n".join(retomar(dados, a.quem)))
        elif a.cmd == "ja-pesquisei":
            for s in ja_pesquisei(dados, a.termo, a.onde):
                print(f"{s['id']} | {s['data']} | {s['onde']} | {'; '.join(s['termos'])} | {s['resultado']}")
        else:
            for s, por in reavaliar(dados):
                print(f"{s['id']} | {s['onde']} | {'; '.join(s['termos'])} | {' / '.join(por)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
