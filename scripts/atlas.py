#!/usr/bin/env python3
"""Atlas Familiar: transforma o arquivo da família em páginas para explorar.

  atlas.py comecar ARQUIVO [--nome "Silva" --sobrenomes "Silva, Souza" --pessoa "..." --arvore a.ged --capa foto.jpg]
  atlas.py gerar ARQUIVO [--para pesquisador|familia|publico] [--unico | --leve] [--saida PASTA]
  atlas.py readme ARQUIVO                       refaz a porta de entrada do arquivo
  atlas.py sugerir ARQUIVO [--gravar CHAVE]     histórias que os registros já sustentam
  atlas.py etapas ARQUIVO N0001 [--ordem 2,1,3] [--aprovar todas|1,2] [--etapa 2 --titulo "..." --texto "..."]
  atlas.py aprovar ARQUIVO N0001                libera a história com as etapas aprovadas

Nada é publicado. O resultado abre no navegador, sem internet e sem servidor.
"""
import argparse
import base64
import datetime
import html
import json
import mimetypes
import os
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote

import ga

MOLDE = ga.RAIZ / "atlas"
ALCANCE = {"publico": 0, "familia": 1, "pesquisador": 2}
# Até onde vai um registro sem o campo "acesso". No público, só entra o que foi marcado.
PADRAO = {"people": "familia", "relationships": "publico", "events": "familia", "evidence": "familia", "sources": "familia",
          "places": "publico", "narratives": "familia", "documents": "pesquisador", "hypotheses": "pesquisador",
          "conflicts": "pesquisador", "questions": "pesquisador", "clues": "pesquisador", "searches": "pesquisador"}
INTERNOS = {"notas", "ids", "ramo", "nomes_originais", "duplicatas", "justificativa", "contra", "falta", "analise"}
CORES = {"papel": "#fbfcfa", "tinta": "#1b2a41", "margem": "#b8322a"}
PERIODOS = [
    {"nome": "Brasil Colônia", "de": 1500, "ate": 1821}, {"nome": "Império", "de": 1822, "ate": 1888},
    {"nome": "Primeira República", "de": 1889, "ate": 1929}, {"nome": "Era Vargas", "de": 1930, "ate": 1945},
    {"nome": "República de 1946", "de": 1946, "ate": 1963}, {"nome": "Ditadura militar", "de": 1964, "ate": 1984},
    {"nome": "Nova República", "de": 1985, "ate": 2100},
]
CONFIG = {"titulo": str, "subtitulo": str, "apresentacao": str, "origem": str, "sobrenomes": list, "partida": str, "capa": str, "cores": dict, "periodos": list}
IMAGENS = ga.IMAGENS
PESADO = 10_000_000  # bytes. Acima disso, celular simples demora ou desiste
EM_TEXTO = {".txt", ".md", ".csv", ".json", ".xml", ".html", ".htm", ".svg", ".ged", ".gedcom"}
FIRME = {"fato_documentado", "relato_familiar", "evidencia_indireta", "inferencia"}


# ---------- configuração ----------

def luz(cor):
    c = [int(cor[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = (x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(a, b):
    x, y = sorted((luz(a), luz(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def configuracao(arq):
    p = Path(arq) / "atlas.json"
    try:
        c = json.loads(p.read_text("utf-8")) if p.exists() else {}
    except json.JSONDecodeError as e:
        raise SystemExit(f"atlas.json: JSON inválido na linha {e.lineno} ({e.msg})")
    if not isinstance(c, dict):
        raise SystemExit("atlas.json: devia ser um objeto, entre chaves")
    for k, v in c.items():
        if k not in CONFIG:
            raise SystemExit(f"atlas.json: campo desconhecido '{k}'. Use: {', '.join(CONFIG)}")
        if not isinstance(v, CONFIG[k]):
            raise SystemExit(f"atlas.json: '{k}' devia ser {CONFIG[k].__name__}")
    for k, v in c.get("cores", {}).items():
        if k not in CORES or not re.fullmatch(r"#[0-9a-fA-F]{6}", str(v)):
            raise SystemExit(f"atlas.json: cor '{k}' inválida. Use papel, tinta ou margem, no formato #1b2a41")
    for x in c.get("periodos", []):
        if not (isinstance(x, dict) and isinstance(x.get("nome"), str) and isinstance(x.get("de"), int) and isinstance(x.get("ate"), int)):
            raise SystemExit('atlas.json: cada período é {"nome": "...", "de": 1889, "ate": 1929}')
    if not all(isinstance(s, str) for s in c.get("sobrenomes", [])):
        raise SystemExit("atlas.json: sobrenomes é uma lista de textos")
    c["cores"] = {**CORES, **c.get("cores", {})}
    for k in ("tinta", "margem"):
        if contraste(c["cores"][k], c["cores"]["papel"]) < 4.5:
            raise SystemExit(f"atlas.json: a cor '{k}' fica ilegível sobre o papel. Escolha uma mais contrastante")
    return c


def carregar(arq):
    erros, _ = ga.validar(arq)
    if erros:
        raise SystemExit("Corrija o arquivo antes (ga.py validar):\n" + "\n".join(erros[:20]))
    return ga.ler(arq)[0]


# ---------- quem pode ver o quê ----------

def tida_como_viva(p, hoje=None):
    """Regra da metodologia: menos de 110 anos sem morte registrada conta como viva."""
    n = ga.nascimento(p)
    return p["vivo"] or bool(n and "morte" not in p and (hoje or datetime.date.today()).year - n < 110)


def poda(reg, esq, ids):
    """Tira do registro as ligações para o que ficou de fora."""
    for k, regra in esq["properties"].items():
        item = regra.get("items", {})
        if k not in reg:
            continue
        if "x-ref" in regra and reg[k] not in ids[regra["x-ref"]]:
            del reg[k]
        elif "x-ref" in item:
            reg[k] = [v for v in reg[k] if v in ids[item["x-ref"]]]
        elif "properties" in item:
            for parte in reg[k]:
                poda(parte, item, ids)


def ligadas(reg, tabela):
    return {v for _, a, v in ga.referencias(tabela, reg) if a == "people"}


def recortar(dados, para):
    """Devolve só o que este público pode ver, e a lista do que ficou de fora."""
    if para == "pesquisador":
        return json.loads(json.dumps(dados)), []
    dados, fora = json.loads(json.dumps(dados)), []
    vivas = {p["id"] for p in dados["people"] if tida_como_viva(p)}
    cabe = lambda r, t: ALCANCE[r.get("acesso", PADRAO[t])] <= ALCANCE[para]
    gente = [p for p in dados["people"] if cabe(p, "people") and not (para == "publico" and p["id"] in vivas)]
    a_vista = {p["id"] for p in gente}
    reservadas = vivas | {p["id"] for p in dados["people"]} - a_vista
    chamam = lambda i: {n for n in map(ga.limpo, [pessoa[i]["nome"], *pessoa[i].get("variantes", [])]) if len(n.split()) > 1}
    pessoa = {p["id"]: p for p in dados["people"]}
    nomes_vivos = {n for i in vivas for n in chamam(i)}
    nomes_guardados = {n for i in reservadas - vivas for n in chamam(i)}

    def cita_reservada(texto, pessoas=()):
        """Homônimo de morto reservado não barra o registro que já aponta para a pessoa certa. Nome de vivo barra sempre."""
        certos = {n for i in pessoas if i in a_vista for n in chamam(i)}
        plano = f" {ga.limpo(texto)} "
        return any(f" {n} " in plano for n in nomes_vivos | (nomes_guardados - certos))

    saida = {t: [] for t in ga.TABELAS}
    saida["people"] = [{k: p[k] for k in ("id", "nome", "sexo") if k in p} | {"vivo": True} if p["id"] in vivas else p for p in gente]
    for t in ga.TABELAS:
        if t == "people":
            continue
        for r in dados[t]:
            if t == "relationships":
                if cabe(r, t) and {r["de"], r["para"]} <= a_vista:
                    saida[t].append(r)
                continue
            if t == "narratives":
                if r["situacao"] != "aprovada" or not cabe(r, t):
                    continue
                r["etapas"] = [x for x in r["etapas"] if x["aprovada"] and not set(x.get("pessoas", [])) & reservadas and not cita_reservada(json.dumps(x, ensure_ascii=False), x.get("pessoas", []))]
                if not r["etapas"]:
                    continue
            limpo = {k: v for k, v in r.items() if k not in INTERNOS}
            if cabe(r, t) and not ligadas(r, t) & reservadas and not cita_reservada(json.dumps(limpo, ensure_ascii=False), ligadas(r, t)):
                saida[t].append(r)
            elif cabe(r, t) or t == "documents":
                fora.append(f"{t}/{r['id']}")
    # o recorte abre a página inteira: se outro registro da mesma página é reservado, ela não sai
    guardadas = {r["sha256"]: r["id"] for r in dados["documents"] if r not in saida["documents"]}
    fora += [f"documents/{r['id']} (a página também mostra {guardadas[r['sha256']]}, reservado)" for r in saida["documents"] if r["sha256"] in guardadas]
    saida["documents"] = [r for r in saida["documents"] if r["sha256"] not in guardadas]
    for t, regs in saida.items():
        saida[t] = [{k: v for k, v in r.items() if k not in INTERNOS} for r in regs]
    ids = {t: {r["id"] for r in regs} for t, regs in saida.items()}
    for t, regs in saida.items():
        for r in regs:
            poda(r, ga.ESQUEMAS[t], ids)
    saida["_cita_reservada"] = cita_reservada
    return saida, fora


# ---------- preparo dos dados ----------

def preparar_lugares(d):
    """Troca o nome do lugar pelo número da ficha. Lugar sem ficha ganha uma provisória."""
    por_nome = {ga.limpo(n): g["id"] for g in d["places"] for n in [g["nome"], *g.get("variantes", [])]}
    usados = set()

    def numero(nome):
        c = ga.limpo(nome)
        if c not in por_nome:
            por_nome[c] = "l-" + c.replace(" ", "-")
            d["places"].append({"id": por_nome[c], "nome": nome})
        usados.add(por_nome[c])
        return por_nome[c]

    def troca(r):
        for k in ("lugar", "lugar_de"):
            if r.get(k):
                r[k + "_nome"], r[k] = r[k], numero(r[k])
        if r.get("rota"):
            r["rota"] = [numero(x) for x in r["rota"]]

    for t in ("events", "documents"):
        for r in d[t]:
            troca(r)
    for x in [x for h in d["narratives"] for x in h["etapas"]] + [x for c in d["conflicts"] for x in c.get("detalhes", [])]:
        troca(x)
    for p in d["people"]:
        for campo in ("nascimento", "morte"):
            if campo in p:
                troca(p[campo])
    d["places"] = [g for g in d["places"] if g["id"] in usados or any(ga.limpo(g["nome"]) == ga.limpo(o.get("municipio", "")) for o in d["places"] if o["id"] in usados)]


def nascimentos_e_mortes(d):
    """Vida e morte da ficha entram na linha do tempo quando não há acontecimento próprio."""
    tem = {(e.get("tipo"), p) for e in d["events"] for p in e.get("pessoas", [])}
    for p in d["people"]:
        for campo, tipo, texto in (("nascimento", "nascimento", "Nascimento"), ("morte", "obito", "Morte")):
            v = p.get(campo, {})
            if v.get("data") and (tipo, p["id"]) not in tem:
                d["events"].append({"id": f"{p['id']}-{tipo}", "tipo": tipo, "descricao": f"{texto} de {p['nome']}", "pessoas": [p["id"]],
                                    "nivel": "nao_confirmada", **{k: v[k] for k in ("data", "lugar", "lugar_nome") if k in v}})


def geracoes(d, partida):
    """Número da geração a partir de quem é a partida; a mais antiga conhecida é a 1."""
    viz = defaultdict(list)
    for r in d["relationships"]:
        if r["nivel"] in FIRME:
            passo = 0 if r["tipo"] == "conjuge" else 1
            viz[r["de"]].append((r["para"], passo))
            viz[r["para"]].append((r["de"], -passo))
    nivel, fila = {partida: 0}, [partida]
    for x in fila:
        for y, passo in viz[x]:
            if y not in nivel:
                nivel[y] = nivel[x] + passo
                fila.append(y)
    menor = min(nivel.values())
    return {p: n - menor + 1 for p, n in nivel.items()}


def sobrenomes_de(nome, pesquisados):
    p = [x for x in nome.split() if ga.limpo(x) not in {"de", "da", "do", "das", "dos", "e", "junior", "filho", "neto", "neta", "sobrinho"}]
    por = {ga.chave(s): s for s in pesquisados}
    # sobrenome composto conta quando aparece inteiro no nome
    achados = [s for c, s in por.items() if c and f" {c} " in f" {ga.chave(nome)} "]
    if len(p) > 1 and ga.chave(p[-1]) not in {ga.chave(a) for a in achados}:
        achados.append(p[-1])
    return achados


# ---------- textos em Markdown ----------

def linha_md(t, ids):
    t = html.escape(t)
    t = re.sub(r"\[([A-Z]\d{4,})\]", lambda m: f'<a class="ref" href="#/registro/{m[1]}">{m[1]}</a>' if m[1] in ids else "", t)
    t = re.sub(r"!?\[([^\]]+)\]\((https?://[^\s)]+)\)", r'<a href="\2" rel="noreferrer">\1</a>', t)
    t = re.sub(r"!?\[([^\]]+)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", t)


def md(texto, ids):
    """Markdown do livro: título, parágrafo, lista, citação e tabela. O resto vira texto."""
    saida = []
    for bloco in re.split(r"\n\s*\n", re.sub(r"(?m)^(#{1,6} .*)$", r"\n\1\n", texto)):
        linhas = [l.rstrip() for l in bloco.strip().splitlines()]
        if not linhas:
            continue
        if m := re.match(r"(#{1,6}) (.*)", linhas[0]):
            n = min(len(m[1]) + 1, 6)
            saida.append(f"<h{n}>{linha_md(m[2], ids)}</h{n}>")
        elif all(l.startswith("|") for l in linhas) and len(linhas) > 1:
            cel = [[linha_md(c.strip(), ids) for c in l.strip("|").split("|")] for l in linhas if not re.fullmatch(r"[|\s:-]+", l)]
            corpo = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>" for l in cel[1:])
            saida.append('<div class="rola"><table><thead><tr>' + "".join(f"<th>{c}</th>" for c in cel[0]) + f"</tr></thead><tbody>{corpo}</tbody></table></div>")
        elif all(re.match(r"[-*] ", l) for l in linhas):
            saida.append("<ul>" + "".join(f"<li>{linha_md(l[2:], ids)}</li>" for l in linhas) + "</ul>")
        elif all(l.startswith(">") for l in linhas):
            saida.append("<blockquote>" + linha_md(" ".join(l.lstrip("> ") for l in linhas), ids) + "</blockquote>")
        else:
            saida.append("<p>" + linha_md(" ".join(linhas), ids) + "</p>")
    return "\n".join(saida)


def biografias(arq, d, para):
    """Capítulos de family-book/chapters. A linha 'Situação' diz de quem falam e se estão prontos."""
    ids, vistas = {r["id"] for t in ga.TABELAS for r in d[t]}, {p["id"] for p in d["people"]}
    saida, fora = [], []
    for c in sorted((Path(arq) / "family-book/chapters").glob("*.md")):
        texto = c.read_text("utf-8")
        cab = re.search(r"(?m)^> Situação:(.*)$", texto)
        cab = cab[1] if cab else ""
        situacao = (re.match(r"\s*([\w ]+)", cab) or ["", "rascunho"])[1].strip()
        pessoas = re.findall(r"P\d{4,}", (re.search(r"Pessoas?:([^.]*)", cab) or ["", ""])[1])
        acesso = (re.search(r"Acesso:\s*(pesquisador|familia|publico)", cab) or ["", "familia"])[1]
        if para != "pesquisador":
            if situacao != "pronto" or ALCANCE[acesso] > ALCANCE[para]:
                continue
            if not set(pessoas) <= vistas or d["_cita_reservada"](texto, pessoas):
                fora.append(c.name)
                continue
        titulo = re.search(r"(?m)^# (.+)$", texto)
        corpo = re.sub(r"(?m)^> Situação:.*$\n?", "", re.sub(r"(?m)\A\s*# .+$\n?", "", texto))
        saida.append({"id": c.stem, "titulo": titulo[1] if titulo else c.stem, "situacao": situacao, "pessoas": pessoas, "html": md(corpo, ids)})
    return saida, fora


# ---------- imagens e arquivos ----------

def texto_do_arquivo(p):
    b = p.read_bytes()
    try:
        return b.decode("utf-8-sig")
    except UnicodeDecodeError:
        return b.decode("latin-1")


def tem_metadados(p):
    with open(p, "rb") as f:
        return p.suffix.lower() in {".jpg", ".jpeg"} and b"Exif\0\0" in f.read(1 << 17)


def dados_uri(p):
    return f"data:{mimetypes.guess_type(p.name)[0] or 'application/octet-stream'};base64,{base64.b64encode(p.read_bytes()).decode()}"


def reduzir(lados):
    """{arquivo: maior lado} vira {arquivo: imagem menor}. O original só é lido. Quem reduz é o navegador do Playwright."""
    try:
        from playwright.sync_api import Error, sync_playwright
    except ImportError:
        raise SystemExit("A versão leve precisa do Playwright: pip install playwright && playwright install chromium")
    menores = {}
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        pagina = nav.new_page()
        for p, lado in lados.items():
            uri = dados_uri(p)
            try:
                novo = pagina.evaluate("""async ([uri, lado]) => {
                    const i = await createImageBitmap(await (await fetch(uri)).blob()), k = Math.min(1, lado / Math.max(i.width, i.height));
                    const c = Object.assign(document.createElement("canvas"), { width: Math.round(i.width * k), height: Math.round(i.height * k) }), t = c.getContext("2d");
                    t.fillStyle = "#fff"; t.fillRect(0, 0, c.width, c.height); t.drawImage(i, 0, 0, c.width, c.height);
                    return c.toDataURL("image/jpeg", .8); }""", [uri, lado])
            except Error:  # imagem que o navegador não abre vai como está
                continue
            if len(novo) < len(uri):
                menores[p] = novo
        nav.close()
    return menores


def levar_arquivos(arq, d, originais, saida, para, unico, leve=False):
    """Pesquisador vê o original no lugar. Para os outros vai uma cópia, com nome neutro."""
    avisos, ficam, menores, dentro = [], [], {}, {}
    if leve:
        lados = {}
        for doc in d["documents"]:
            p, r = Path(arq) / originais[doc["id"]]["arquivo"], doc.get("recorte")
            if p.suffix.lower() in IMAGENS - {".svg", ".gif"}:  # o recorte precisa continuar legível: a página dele encolhe menos
                lados[p] = max(lados.get(p, 0), 1600 / max(r["direita"] - r["esquerda"], r["base"] - r["topo"]) if r else 1600)
        menores = reduzir(lados) if lados else {}
    for doc in d["documents"]:
        p = Path(arq) / originais[doc["id"]]["arquivo"]
        ext = p.suffix.lower()
        if para != "pesquisador" and tem_metadados(p):
            if para == "publico":
                avisos.append(f"{doc['id']} ficou de fora: a foto traz metadados da câmera, talvez com o local. Marque como pública uma cópia sem eles")
                continue
            avisos.append(f"{doc['id']}: a foto leva metadados da câmera, talvez com o local")
        doc["formato"] = "imagem" if ext in IMAGENS else "pdf" if ext == ".pdf" else "texto" if ext in {".txt", ".md"} else "outro"
        if doc["formato"] == "texto":
            doc["conteudo"] = texto_do_arquivo(p)[:20000]
        if unico and p in dentro:  # dois recortes da mesma página: a imagem entra uma vez só
            doc["url_de"] = dentro[p]
        elif unico:
            dentro[p] = doc["id"]
            doc["url"] = menores.get(p) or dados_uri(p)
        elif para == "pesquisador":
            doc["url"] = quote(Path(os.path.relpath(p.resolve(), saida)).as_posix())
        else:
            (saida / "midia").mkdir(exist_ok=True)
            shutil.copyfile(p, saida / "midia" / f"{doc['id']}{ext}")
            doc["url"] = f"midia/{doc['id']}{ext}"
        for k in ("arquivo", "sha256"):
            if para != "pesquisador":
                doc.pop(k, None)
        ficam.append(doc)
    d["documents"] = ficam
    return avisos


# ---------- gerar ----------

def montar(arq, para):
    dados, conf = carregar(arq), configuracao(arq)
    d, fora = recortar(dados, para)
    if para != "pesquisador":  # a ficha pode estar limpa e o arquivo, não
        caminho = {x["id"]: Path(arq) / x["arquivo"] for x in dados["documents"]}
        citam = {x["id"] for x in d["documents"] if caminho[x["id"]].suffix.lower() in EM_TEXTO and d["_cita_reservada"](texto_do_arquivo(caminho[x["id"]]), x.get("pessoas", []))}
        d["documents"] = [x for x in d["documents"] if x["id"] not in citam]
        fora += [f"documents/{i}" for i in sorted(citam)]
    d["bios"], bios_fora = biografias(arq, d, para)
    cita = d.pop("_cita_reservada", lambda _: False)
    for k in ("titulo", "subtitulo", "apresentacao", "origem"):
        if cita(conf.get(k, "")):
            fora.append(f"atlas.json: {conf.pop(k) and k}")
    ids = {p["id"] for p in d["people"]}
    if conf.get("partida") not in ids:
        ligacoes = defaultdict(int)
        for r in d["relationships"]:
            ligacoes[r["de"]] += 1
            ligacoes[r["para"]] += 1
        conf["partida"] = max(sorted(ids), key=lambda i: ligacoes[i], default=None)
    if conf.get("capa") not in {x["id"] for x in d["documents"]}:
        conf.pop("capa", None)
    preparar_lugares(d)
    nascimentos_e_mortes(d)
    ger = geracoes(d, conf["partida"]) if conf["partida"] else {}
    for p in d["people"]:
        p["sobrenomes"] = sobrenomes_de(p["nome"], conf.get("sobrenomes", []))
        if p["id"] in ger:
            p["geracao"] = ger[p["id"]]
    conf.setdefault("titulo", "Arquivo da família " + " e ".join(conf["sobrenomes"][:2]) if conf.get("sobrenomes") else "Arquivo da família")
    conf.setdefault("periodos", PERIODOS)
    return {"config": conf, "para": para, "gerado_em": datetime.date.today().isoformat(), **d}, dados, fora + bios_fora


def gerar(arq, para="pesquisador", saida=None, unico=False, leve=False):
    unico = unico or leve
    arq = Path(arq).resolve()
    padrao = arq / "atlas" / para
    saida = Path(saida).resolve() if saida else padrao
    if ga.RAIZ in [saida, *saida.parents] and ga.RAIZ not in arq.parents:
        raise SystemExit("O Atlas da família não pode ser gerado dentro do projeto público. Escolha outra pasta.")
    if saida != padrao and saida.exists() and any(saida.iterdir()) and not (saida / ".atlas-familiar").exists():
        raise SystemExit(f"{saida} já tem outras coisas. Escolha uma pasta vazia.")
    d, dados, fora = montar(arq, para)
    if (saida / ".atlas-familiar").exists():  # cópia antiga pode ter o que hoje é reservado
        shutil.rmtree(saida / "midia", ignore_errors=True)
    saida.mkdir(parents=True, exist_ok=True)
    (saida / ".atlas-familiar").touch()
    avisos = levar_arquivos(arq, d, {x["id"]: x for x in dados["documents"]}, saida, para, unico, leve)
    css = (MOLDE / "atlas.css").read_text("utf-8")
    css = re.sub(r"url\((fontes/[\w-]+\.woff2)\)", lambda m: f"url({dados_uri(MOLDE / m[1])})", css)
    c = d["config"]["cores"]
    css += f":root{{--papel:{c['papel']};--tinta:{c['tinta']};--margem:{c['margem']}}}"
    seguro = lambda t: t.replace("<", "\\u003c")  # nenhum texto do arquivo fecha a etiqueta script
    partes = {"titulo": html.escape(d["config"]["titulo"]), "css": css, "js": (MOLDE / "atlas.js").read_text("utf-8"),
              "mundo": (MOLDE / "mundo.json").read_text("utf-8"), "dados": seguro(json.dumps(d, ensure_ascii=False))}
    pagina = re.sub(r"\{\{(\w+)\}\}", lambda m: partes[m[1]], (MOLDE / "molde.html").read_text("utf-8"))
    (saida / "index.html").write_text(pagina, "utf-8")
    peso = (saida / "index.html").stat().st_size
    if unico and peso > PESADO:
        maiores = sorted((x for x in d["documents"] if x.get("url")), key=lambda x: -len(x["url"]))[:3]
        avisos.append(f"O arquivo tem {peso / 1e6:.0f} MB, pesado para celular. Os maiores: {', '.join(x['id'] for x in maiores)}. " + ("Deixe algum deles fora desta versão, ou mande a pasta." if leve else "Use --leve para reduzir as imagens; os originais não mudam."))
    return saida / "index.html", fora, avisos


# ---------- README da família ----------

INICIO, FIM = "<!-- atlas:inicio, refeito por atlas.py readme -->", "<!-- atlas:fim -->"


def capa_svg(titulo, sub, cores):
    linhas, atual = [], ""
    for w in titulo.split():
        if len(atual + " " + w) > 26 and atual:
            linhas.append(atual)
            atual = w
        else:
            atual = f"{atual} {w}".strip()
    linhas = [*linhas, atual][:3]
    pauta = "".join(f'<path d="M0 {y}H1200" stroke="{cores["tinta"]}" stroke-opacity=".13"/>' for y in range(40, 400, 40))
    textos = "".join(f'<text x="190" y="{150 + i * 80}" font-size="68" font-weight="600">{html.escape(l)}</text>' for i, l in enumerate(linhas))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 400" role="img" aria-label="{html.escape(titulo)}">'
            f'<rect width="1200" height="400" fill="{cores["papel"]}"/>{pauta}<path d="M150 0V400" stroke="{cores["margem"]}" stroke-width="3"/>'
            f'<g fill="{cores["tinta"]}" font-family="Alegreya, Palatino, Georgia, serif">{textos}'
            f'<text x="190" y="{160 + len(linhas) * 80}" font-size="28" font-style="italic">{html.escape(sub[:80])}</text></g></svg>')


def lista(itens):
    itens = list(itens)
    return itens[0] if len(itens) == 1 else ", ".join(itens[:-1]) + " e " + itens[-1]


def texto_md(t):
    return re.sub(r"([\[\]<>|*_`])", r"\\\1", t)


def readme(arq):
    """Só mostra o que existe. O que falta não vira campo vazio."""
    arq = Path(arq)
    destino, atual = arq / "README.md", ""
    if destino.exists():
        atual = destino.read_text("utf-8")
        if INICIO not in atual or FIM not in atual:
            raise SystemExit(f"{destino} foi escrito à mão e não será trocado. Para receber a entrada do Atlas, ponha nele estas duas linhas, onde quiser:\n{INICIO}\n{FIM}")
    d, dados, _ = montar(arq, "familia")
    c = d["config"]
    doc_capa = next((x for x in dados["documents"] if x["id"] == c.get("capa")), None)
    ga.indices(arq)
    sub = c.get("subtitulo", "Uma investigação sobre nossas origens, trajetórias e histórias.")
    if doc_capa and Path(doc_capa["arquivo"]).suffix.lower() in IMAGENS:
        capa = quote(doc_capa["arquivo"])
    else:
        capa = "indexes/capa.svg"
        (arq / capa).write_text(capa_svg(c["titulo"], sub, c["cores"]), "utf-8")
    L = [f'<img src="{html.escape(capa)}" alt="Capa: {html.escape(c["titulo"])}" width="100%">', "", f"# {texto_md(c['titulo'])}", "", f"*{texto_md(sub)}*", ""]
    L += [texto_md(c.get("apresentacao", "Entre documentos, fotografias, registros e memórias, reunimos os vestígios de diferentes gerações para reconstruir a história desta família.")), ""]
    anos = [a for a in (ga.ano(e["data"]) for e in d["events"] if e.get("pessoas")) if a]
    ger = {p["geracao"] for p in d["people"] if "geracao" in p}
    frases = []
    if c.get("sobrenomes"):
        frases.append(f"Seguimos {'o sobrenome' if len(c['sobrenomes']) == 1 else 'os sobrenomes'} **{texto_md(lista(c['sobrenomes']))}**.")
    if c.get("origem"):
        frases.append(f"As origens conhecidas ficam em {texto_md(c['origem'])}.")
    if anos and min(anos) != max(anos):
        frases.append(f"Os registros vão de **{min(anos)} a {max(anos)}**" + (f" e passam por {len(ger)} gerações." if len(ger) > 1 else "."))
    ref = next((p for p in d["people"] if p["id"] == c["partida"]), None)
    if ref and not ref["vivo"]:
        frases.append(f"O ponto de partida é **{texto_md(ref['nome'])}**.")
    if frases:
        L += [" ".join(frases), ""]
    portas = ["- **[Atlas Familiar](atlas/familia/index.html)**: árvore, mapa, linha do tempo e histórias. Baixe a pasta e abra o arquivo no navegador; no GitHub ele aparece como código."]
    if d["people"]:
        portas.append("- [Quem é quem](indexes/pessoas.md), com a [cronologia](indexes/cronologia.md) e os [lugares](indexes/lugares.md)")
    if d["documents"]:
        portas.append("- [Documentos e fotografias](indexes/documentos.md)")
    portas += [f"- História guiada: **{texto_md(h['titulo'])}**, no Atlas" for h in d["narratives"]]
    portas += [f"- Para ler: [{texto_md(b['titulo'])}](family-book/chapters/{quote(b['id'])}.md)" for b in d["bios"]]
    L += ["## Por onde entrar", "", *portas, ""]
    abertas = [q["pergunta"] for q in d["questions"] if q.get("situacao", "aberta") == "aberta"][:5]
    if abertas:
        L += ["## O que ainda procuramos", "", *[f"- {texto_md(q)}" for q in abertas], ""]
    L += ["---", "", "Este arquivo é da família. Antes de repassar, veja com quem.", ""]
    bloco = INICIO + "\n" + "\n".join(L) + FIM
    novo = atual[:atual.index(INICIO)] + bloco + atual[atual.index(FIM) + len(FIM):] if atual else bloco + "\n"
    destino.write_text(novo, "utf-8")
    return destino


# ---------- começar ----------

def comecar(arq, nome=None, sobrenomes=None, pessoa=None, arvore=None, capa=None):
    arq = Path(arq)
    for f in (arvore, capa):
        if f and not Path(f).is_file():
            raise SystemExit(f"Não achei {f}. Nada foi criado.")
    if capa and Path(capa).suffix.lower() not in IMAGENS:
        raise SystemExit(f"A capa precisa ser imagem: {', '.join(sorted(IMAGENS))}. Nada foi criado.")
    ga.iniciar(arq)
    conf = {}
    if sobrenomes:
        conf["sobrenomes"] = [s.strip() for s in sobrenomes.split(",") if s.strip()]
    if nome:
        conf["titulo"] = nome if ga.limpo(nome).startswith(("arquivo", "familia")) else f"Arquivo da família {nome}"

    def guardar(origem, pasta, **campos):
        destino = arq / pasta / Path(origem).name
        shutil.copyfile(origem, destino)
        return ga.registrar(arq, "documents", {"arquivo": destino.relative_to(arq).as_posix(), "sha256": ga.sha(destino), **campos})

    if pessoa:  # sem saber se a pessoa vive, o arquivo a protege como viva
        conf["partida"] = ga.registrar(arq, "people", {"nome": pessoa, "vivo": True})
    if capa:
        conf["capa"] = guardar(capa, "photographs", titulo="Imagem de capa", tipo="fotografia", acesso="familia")
    if arvore:
        guardar(arvore, "documents/originals", titulo="Árvore recebida, ainda não importada", tipo="arvore")
        ga.registrar(arq, "questions", {"pergunta": "O que da árvore recebida se confirma?", "quem": "pesquisa", "caminho": "fluxo de migração, em workflows/migracao.md", "prioridade": "alta", "situacao": "aberta"})
    (arq / "atlas.json").write_text(json.dumps(conf, ensure_ascii=False, indent=2) + "\n", "utf-8")
    pagina, _, _ = gerar(arq)
    gerar(arq, "familia")
    readme(arq)
    return pagina


# ---------- histórias ----------

MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()


def data_br(data):
    antes = {"~": "por volta de ", "<": "antes de ", ">": "depois de "}.get(data[0], "")
    a, *resto = data.lstrip("~<>").split("-")
    m = f"{MESES[int(resto[0]) - 1]} de {a}" if resto and 1 <= int(resto[0]) <= 12 else a
    return antes + (f"{int(resto[1])} de {m}" if len(resto) > 1 else m)


def sugestoes(dados):
    """{chave: (título, acontecimentos)}. Só com acontecimento que tem prova ligada."""
    gente = {p["id"]: p for p in dados["people"]}
    provados = [e for e in dados["events"] if e.get("evidencias") and e["nivel"] in FIRME and e.get("pessoas") and not any(tida_como_viva(gente[p]) for p in e["pessoas"])]
    ficha = {ga.limpo(n): g["nome"] for g in dados["places"] for n in [g["nome"], *g.get("variantes", [])]}
    grupos = defaultdict(list)
    for e in provados:
        if e.get("lugar"):
            grupos["lugar", ficha.get(ga.limpo(e["lugar"]), e["lugar"])].append(e)
        for p in e["pessoas"]:
            grupos["pessoa", p].append(e)
        for o in {o for p in e["pessoas"] for o in gente[p].get("profissoes", [])}:
            grupos["oficio", o].append(e)
        for s in {s for p in e["pessoas"] for s in sobrenomes_de(gente[p]["nome"], [])}:
            grupos["sobrenome", s].append(e)
        if e.get("tipo") == "migracao" and e.get("lugar") and e.get("lugar_de"):
            grupos["migracao", e["id"]] = [x for x in provados if set(x["pessoas"]) & set(e["pessoas"])]
    saida = {}
    for (tipo, alvo), evs in grupos.items():
        if len(evs) < (2 if tipo == "migracao" else 3):
            continue
        if tipo == "migracao":
            e = next(x for x in evs if x["id"] == alvo)
            titulo = f"De {e['lugar_de']} a {e['lugar']}"
        else:
            titulo = {"lugar": f"Nossa família e a história de {alvo}", "pessoa": f"A vida de {gente.get(alvo, {}).get('nome')}",
                      "oficio": f"O ofício de {alvo} na família", "sobrenome": f"Os {alvo}, pelos documentos"}[tipo]
        saida[f"{tipo}:{alvo}"] = (titulo, sorted(evs, key=lambda e: e["data"].lstrip("~<>")))
    return saida


def rascunho(dados, chave):
    """Uma etapa por acontecimento, com as palavras do registro. Lacuna longa vira etapa própria."""
    todas = sugestoes(dados)
    if chave not in todas:
        raise SystemExit("Não há essa sugestão. Rode atlas.py sugerir e copie a chave.")
    titulo, evs = todas[chave]
    prova = {e["id"]: e for e in dados["evidence"]}
    papel = {x["id"]: x for x in dados["documents"]}
    relato = {f["id"] for f in dados["sources"] if f.get("tipo") == "entrevista"}
    etapas, ultimo = [], None
    for e in evs:
        a = ga.ano(e["data"])
        if ultimo and a - ultimo > 15:
            etapas.append({"titulo": f"Entre {ultimo} e {a}", "voz": "lacuna", "aprovada": False, "texto": f"Entre {ultimo} e {a}, este arquivo não tem registro ligado a esta história."})
        novo_ano, ultimo = a != ultimo, a
        for c in dados["events"]:
            if novo_ano and c.get("tipo") == "contexto" and c.get("fontes") and ga.ano(c["data"]) == a:
                etapas.append({"titulo": "Enquanto isso", "voz": "contexto", "aprovada": False, "texto": f"{data_br(c['data'])}: {c['descricao']}.", "fontes": c["fontes"]})
        provas = [prova[i] for i in e["evidencias"]]
        dito = next((p["palavras_exatas"] for p in provas if p.get("palavras_exatas")), None)
        x = {"titulo": e["descricao"], "voz": "relato" if all(p.get("fonte") in relato for p in provas) else "documentado", "aprovada": False,
             "texto": f"{data_br(e['data'])}. {e['descricao']}." + (f" O registro diz: “{dito}”." if dito else ""),
             "pessoas": e["pessoas"], "acontecimentos": [e["id"]], "evidencias": e["evidencias"]}
        docs = {p["documento"] for p in provas if p.get("documento")}
        # papel da mesma fonte e da mesma gente também entra, mesmo que a evidência não o aponte; tela de busca, não
        docs |= {i for i, x in papel.items() if x.get("fonte") in {p.get("fonte") for p in provas} - {None} and set(x.get("pessoas", [])) & set(e["pessoas"]) and x.get("classe") != "captura_de_tela"}
        docs = sorted(docs, key=lambda i: ("recorte" not in papel[i], Path(papel[i]["arquivo"]).suffix.lower() not in IMAGENS, i))
        x.update({k: v for k, v in (("lugar", e.get("lugar")), ("documentos", docs)) if v})
        etapas.append(x)
    return {"titulo": titulo, "situacao": "rascunho", "etapas": etapas}


def mudar_historia(arq, numero, mudar):
    """Troca uma linha da tabela, conferida antes e gravada de uma vez."""
    dados = carregar(arq)
    h = next((x for x in dados["narratives"] if x["id"] == numero), None)
    if not h:
        raise SystemExit(f"{numero} não existe em narratives")
    mudar(h)
    erros = ga.confere_campos(h, ga.ESQUEMAS["narratives"], numero)
    if erros:
        raise SystemExit("\n".join(erros))
    p = Path(arq) / ga.TABELAS["narratives"]
    novo = p.with_suffix(".tmp")
    novo.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in dados["narratives"]), "utf-8")
    os.replace(novo, p)
    return h


def numeros(texto, total):
    if texto == "todas":
        return list(range(1, total + 1))
    try:
        n = [int(x) for x in texto.split(",")]
    except ValueError:
        raise SystemExit("Use números separados por vírgula: 2,1,3")
    if len(set(n)) != len(n) or not all(1 <= x <= total for x in n):
        raise SystemExit(f"Etapas vão de 1 a {total}, sem repetir")
    return n


def etapas(arq, numero, ordem=None, aprovar=None, etapa=None, titulo=None, texto=None):
    def mudar(h):
        if etapa:
            x = h["etapas"][numeros(str(etapa), len(h["etapas"]))[0] - 1]
            x.update({k: v for k, v in (("titulo", titulo), ("texto", texto)) if v}, aprovada=False)
        if aprovar:
            for n in numeros(aprovar, len(h["etapas"])):
                h["etapas"][n - 1]["aprovada"] = True
        if ordem:
            h["etapas"] = [h["etapas"][n - 1] for n in numeros(ordem, len(h["etapas"]))]
    return mudar_historia(arq, numero, mudar) if etapa or aprovar or ordem else next((h for h in carregar(arq)["narratives"] if h["id"] == numero), None)


def aprovar(arq, numero):
    def mudar(h):
        if not any(x["aprovada"] for x in h["etapas"]):
            raise SystemExit("Nenhuma etapa aprovada ainda. Use atlas.py etapas ... --aprovar")
        h["situacao"] = "aprovada"
    return mudar_historia(arq, numero, mudar)


# ---------- linha de comando ----------

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    cmd = {n: sub.add_parser(n) for n in ("comecar", "gerar", "readme", "sugerir", "etapas", "aprovar")}
    for p in cmd.values():
        p.add_argument("arquivo")
    for o in ("nome", "sobrenomes", "pessoa", "arvore", "capa"):
        cmd["comecar"].add_argument(f"--{o}")
    cmd["gerar"].add_argument("--para", choices=ALCANCE, default="pesquisador")
    cmd["gerar"].add_argument("--saida")
    cmd["gerar"].add_argument("--unico", action="store_true", help="tudo num arquivo só, imagens inclusive")
    cmd["gerar"].add_argument("--leve", action="store_true", help="arquivo único com imagens reduzidas, para celular (precisa do Playwright)")
    cmd["sugerir"].add_argument("--gravar", metavar="CHAVE")
    for n in ("etapas", "aprovar"):
        cmd[n].add_argument("numero")
    for o in ("ordem", "aprovar", "titulo", "texto"):
        cmd["etapas"].add_argument(f"--{o}")
    cmd["etapas"].add_argument("--etapa", type=int)
    a = ap.parse_args(argv)

    if a.cmd == "comecar":
        op = {k: getattr(a, k) for k in ("nome", "sobrenomes", "pessoa", "arvore", "capa")}
        if not any(op.values()) and sys.stdin.isatty():
            print("Responda o que souber. Enter pula.")
            for k, q in (("nome", "Nome da família"), ("sobrenomes", "Sobrenomes, separados por vírgula"), ("pessoa", "Por quem começar"), ("arvore", "Árvore ou arquivo antigo (caminho)"), ("capa", "Imagem de capa (caminho)")):
                op[k] = input(f"{q}: ").strip() or None
        print(f"Pronto. Abra {comecar(a.arquivo, **op)}")
        if op["pessoa"]:
            print("A pessoa de partida entrou como viva, por proteção. Se já morreu, mude 'vivo' para false em people/people.jsonl.")
    elif a.cmd == "gerar":
        pagina, fora, avisos = gerar(a.arquivo, a.para, a.saida, a.unico, a.leve)
        print(pagina)
        if fora:
            print(f"Ficaram de fora desta versão ({len(fora)}): {', '.join(fora)}")
        print("\n".join(avisos), end="\n" if avisos else "")
        if a.para != "pesquisador":
            print("Leia as páginas antes de mandar para alguém: apelido e nome incompleto de gente viva o programa não reconhece.")
    elif a.cmd == "readme":
        print(readme(a.arquivo))
    elif a.cmd == "sugerir":
        dados = carregar(a.arquivo)
        if a.gravar:
            print(ga.registrar(a.arquivo, "narratives", rascunho(dados, a.gravar)))
        else:
            for chave, (titulo, evs) in sugestoes(dados).items():
                print(f"{chave} | {titulo} | {len(evs)} acontecimentos com prova")
    else:
        h = aprovar(a.arquivo, a.numero) if a.cmd == "aprovar" else etapas(a.arquivo, a.numero, a.ordem, a.aprovar, a.etapa, a.titulo, a.texto)
        if not h:
            raise SystemExit(f"{a.numero} não existe em narratives")
        print(f"{h['id']} {h['titulo']} ({h['situacao']})")
        for i, x in enumerate(h["etapas"], 1):
            print(f"{i}. [{'x' if x['aprovada'] else ' '}] {x['voz']}: {x['titulo']}\n     {x['texto']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
