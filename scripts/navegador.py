#!/usr/bin/env python3
"""Pesquisa em sites com navegador automático. É opcional: tudo se faz à mão também.

  navegador.py plano     ROTEIRO ARQUIVO --pessoa P0001     mostra o que seria feito e o passo a passo à mão (nível 1)
  navegador.py autorizar ROTEIRO ARQUIVO --pessoa P0001     registra o sim da pessoa para esse plano, por 24 horas
  navegador.py pesquisar ROTEIRO ARQUIVO --pessoa P0001     executa o plano autorizado (nível 2)
  navegador.py entrar    PERFIL URL                         abre o navegador para a pessoa fazer login (nível 3)
  navegador.py revogar   ARQUIVO [--perfil PERFIL]          apaga a autorização e a sessão guardada

Nível 3: acrescente --perfil PERFIL ou --cdp http://127.0.0.1:9222 ao plano, à autorização e à pesquisa.
Só "entrar" e "pesquisar" precisam do Playwright: pip install playwright && playwright install chromium

Para sozinho em CAPTCHA, senha, pagamento, erro de acesso e página de outro site.
Não se disfarça, não resolve verificação e não cria parentesco. Veja docs/automacao.md.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import sys
import time
import urllib.request
import urllib.robotparser
from pathlib import Path
from urllib.parse import urlparse

import fontes
import ga

PERFIS = Path(os.environ.get("GA_PERFIS", Path.home() / ".genealogia-aberta/perfis"))
AUTORIZACAO = "logs/automation/autorizacao.json"
ACOES = {"preencher": {"campo", "valor"}, "selecionar": {"campo", "valor"}, "marcar": {"campo"}, "clicar": {"texto"}, "esperar": {"seletor"}, "baixar": {"texto"}}
MAXIMO = 20  # termos por execução
PAUSA = 3  # segundos entre um termo e outro
# Botões que gastam, comprometem ou declaram algo: só a pessoa clica.
COMPROMISSO = re.compile(r"\b(pag(ar|amento|ue)|compr(ar|a|e)|carrinho|finalizar|solicit(ar|e|acao)|ped(ir|ido)|requerer|requerimento|enviar|confirm(ar|o)|assin(ar|e)|declar(o|ar)|aceit(o|ar)|concord(o|ar)|contratar|concluir|emitir|cadastr(ar|e|o)|criar conta|entrar|login|excluir|apagar|pay|buy|order|checkout|submit|accept|sign)\b")
SENSIVEL = re.compile(r"\b(senha|password|cpf|rg|cartao|cvv|codigo de seguranca|token)\b")
BARREIRAS = {
    "verificação humana (CAPTCHA)": "iframe[src*='recaptcha'], iframe[src*='hcaptcha'], iframe[src*='challenges.cloudflare'], .g-recaptcha, .h-captcha, .cf-turnstile, [name='g-recaptcha-response']",
    "pedido de senha": "input[type=password]",
    "pagamento": "input[autocomplete^='cc-'], input[name*='cartao' i], input[name*='card-number' i]",
}


class Parou(Exception):
    """O site pediu a pessoa, ou uma regra de segurança barrou. Nunca se tenta de novo sozinho."""


# ---------- plano e autorização ----------

def ler_roteiro(caminho, catalogo=None):
    r = json.loads(Path(caminho).read_text("utf-8"))
    falta = {"fonte", "url", "hosts", "passos", "resultados", "sem_resultado"} - set(r)
    if falta:
        raise SystemExit(f"Roteiro sem: {', '.join(sorted(falta))}")
    for p in r["passos"]:
        if p.get("acao") not in ACOES or ACOES[p["acao"]] - set(p):
            raise SystemExit(f"Passo inválido: {p}")
        if SENSIVEL.search(ga.limpo(p.get("campo", ""))):
            raise SystemExit(f"O roteiro não preenche dado pessoal nem senha: {p['campo']}")
        if COMPROMISSO.search(ga.limpo(p.get("texto", ""))):
            raise SystemExit(f"\"{p['texto']}\" pode gerar compromisso ou custo. Esse clique é da pessoa.")
    if urlparse(r["url"]).hostname not in r["hosts"]:
        raise SystemExit("O endereço do roteiro não está em hosts.")
    fonte = next((f for f in fontes.carregar(catalogo) if f["source_id"] == r["fonte"]), None)
    if not fonte:
        raise SystemExit(f"{r['fonte']} não está no catálogo. Cadastre a fonte antes.")
    if fonte["automation_possible"] == "nao":
        raise SystemExit(f"{fonte['name']} não aceita automação. Use o comando plano e pesquise à mão.")
    if fonte["automation_possible"] != "sim" and not r.get("termos_de_uso"):
        raise SystemExit("Ninguém verificou se a fonte aceita automação. Leia os termos de uso e escreva em termos_de_uso quem leu, quando e o que dizem.")
    return r, fonte


def montar_plano(r, fonte, dados, arq, pessoa, termos, perfil=None, cdp=None):
    p = next((x for x in dados["people"] if x["id"] == pessoa), None)
    if not p:
        raise SystemExit(f"{pessoa} não existe no arquivo")
    if p["vivo"]:
        raise SystemExit("Pessoa viva não se pesquisa.")
    if perfil and cdp:
        raise SystemExit("Escolha --perfil ou --cdp, não os dois.")
    if perfil and not re.fullmatch(r"[a-z0-9-]{1,40}", perfil):
        raise SystemExit("Nome de perfil: só letras minúsculas, números e hífen.")
    if cdp and urlparse(cdp).hostname not in ("127.0.0.1", "localhost"):
        raise SystemExit("Só se conecta a navegador desta mesma máquina (127.0.0.1). A porta de depuração dá controle total do navegador.")
    termos = list(dict.fromkeys(termos or [p["nome"], *p.get("variantes", [])]))
    if len(termos) > MAXIMO:
        raise SystemExit(f"São {len(termos)} termos. O limite é {MAXIMO} por vez: escolha com --termo.")
    navegador = f"o seu Chrome já aberto, em {cdp}" if cdp else f"Chromium com o perfil separado '{perfil}'" if perfil else "Chromium novo, sem login e sem histórico"
    return {"navegador": navegador, "sites": r["hosts"], "fonte": f"{fonte['source_id']} {fonte['name']}", "pessoa": f"{p['id']} {p['nome']}", "termos": termos,
            "sessao_autenticada": bool(perfil or cdp), "onde_guarda": str(Path(arq).resolve()), "roteiro": r}


def explicar(pl):
    faz = {"preencher": "escrever {valor} em {campo}", "selecionar": "escolher {valor} em {campo}", "marcar": "marcar {campo}", "clicar": "clicar em {texto}", "esperar": "esperar aparecer {seletor}", "baixar": "baixar por {texto}"}
    passos = "\n".join(f"  {i}. " + faz[p["acao"]].format(**{k: f'"{v}"' for k, v in p.items()}).replace("{termo}", "NOME") for i, p in enumerate(pl["roteiro"]["passos"], 1))
    return f"""Navegador: {pl['navegador']}
Sites: {', '.join(pl['sites'])}
Fonte: {pl['fonte']}
Pessoa: {pl['pessoa']}
Dados usados e consultados: estes nomes, e o que o site mostrar sobre eles
  {'; '.join(pl['termos'])}
Usa sessão com login: {'sim, a sua' if pl['sessao_autenticada'] else 'não'}
Guarda em: {pl['onde_guarda']}
Ações, para cada nome, a partir de {pl['roteiro']['url']}:
{passos}
Nunca faz: login, senha, pagamento, pedido de certidão, envio de declaração, CAPTCHA."""


def marca(pl):
    return hashlib.sha256(json.dumps(pl, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def autorizar(arq, pl, frase, agora=None):
    if not frase.strip():
        raise SystemExit("Sem autorização, nada feito.")
    agora = agora or datetime.datetime.now()
    a = Path(arq) / AUTORIZACAO
    a.parent.mkdir(parents=True, exist_ok=True)
    reg = {"plano": marca(pl), "em": agora.isoformat(timespec="seconds"), "vale_ate": (agora + datetime.timedelta(hours=24)).isoformat(timespec="seconds"), "palavras_da_pessoa": frase, "resumo": explicar(pl)}
    a.write_text(json.dumps(reg, ensure_ascii=False, indent=2), "utf-8")
    with open(a.parent / "historico.jsonl", "a", encoding="utf-8") as h:
        h.write(json.dumps(reg, ensure_ascii=False) + "\n")


def autorizado(arq, pl, agora=None):
    a = Path(arq) / AUTORIZACAO
    if not a.is_file():
        return False
    reg = json.loads(a.read_text("utf-8"))
    return reg["plano"] == marca(pl) and (agora or datetime.datetime.now()).isoformat() < reg["vale_ate"]


def revogar(arq, perfil=None):
    (Path(arq) / AUTORIZACAO).unlink(missing_ok=True)
    if perfil:
        if not re.fullmatch(r"[a-z0-9-]{1,40}", perfil):
            raise SystemExit("Nome de perfil inválido.")
        shutil.rmtree(PERFIS / perfil, ignore_errors=True)


def robos_permitem(url):
    base = urlparse(url)
    rp = urllib.robotparser.RobotFileParser()
    try:
        with urllib.request.urlopen(urllib.request.Request(f"{base.scheme}://{base.netloc}/robots.txt", headers={"User-Agent": fontes.AGENTE}), timeout=15) as r:
            rp.parse(r.read().decode("utf-8", "replace").splitlines())
    except urllib.error.HTTPError as e:
        return 400 <= e.code < 500 and e.code not in (401, 403, 429)  # sem robots.txt, sem regra
    except OSError:
        return False
    return rp.can_fetch("genealogia-aberta", url)


# ---------- navegador ----------

def pasta_perfil(perfil):
    PERFIS.mkdir(parents=True, exist_ok=True, mode=0o700)
    p = PERFIS / perfil
    p.mkdir(exist_ok=True, mode=0o700)
    return p


def vigiar(page, hosts, estado):
    """Impede que a aba saia dos sites autorizados."""
    def rota(route):
        q = route.request
        if q.is_navigation_request() and q.frame == page.main_frame and urlparse(q.url).hostname not in hosts:
            estado["fora"] = urlparse(q.url).hostname
            return route.abort()
        return route.continue_()

    page.route("**/*", rota)
    page.on("popup", lambda outra: (estado.update(fora="janela nova"), outra.close()))


def conferir(page, hosts, estado):
    if estado.get("fora"):
        raise Parou(f"o site quis abrir {estado.pop('fora')}, fora do que foi autorizado")
    # redirecionamento não passa pela rota: confere onde a página parou
    if urlparse(page.url).hostname not in hosts:
        raise Parou(f"o site levou para {urlparse(page.url).hostname}, fora do que foi autorizado")
    for nome, seletor in BARREIRAS.items():
        for e in page.locator(seletor).all():
            # o CAPTCHA invisível também conta
            if "CAPTCHA" in nome or e.is_visible():
                raise Parou(f"precisa da pessoa: {nome}")
    if re.search(r"just a moment|attention required|verificacao de seguranca", ga.limpo(page.title())):
        raise Parou("precisa da pessoa: verificação de segurança do site")


def achar(page, passo):
    if "campo" in passo:
        alvo = page.get_by_label(passo["campo"], exact=True).or_(page.get_by_placeholder(passo["campo"], exact=True)).or_(page.locator(f"[name={json.dumps(passo['campo'])}]"))
    else:
        alvo = page.get_by_role("button", name=passo["texto"], exact=True).or_(page.get_by_role("link", name=passo["texto"], exact=True))
    return alvo.first


def passo_a_passo(page, r, termo, estado, continua, destino):
    resp = page.goto(r["url"], wait_until="domcontentloaded")
    if resp and resp.status >= 400:
        raise Parou(f"o site respondeu erro {resp.status}")
    conferir(page, r["hosts"], estado)
    baixados = []
    for p in r["passos"]:
        if not continua():
            raise Parou("autorização retirada")
        valor = p.get("valor", "").replace("{termo}", termo)
        if p["acao"] == "esperar":
            page.locator(p["seletor"]).first.wait_for(timeout=15000)
        elif p["acao"] == "preencher":
            e = achar(page, p)
            if e.get_attribute("type") == "password":
                raise Parou("precisa da pessoa: pedido de senha")
            e.fill(valor)
        elif p["acao"] == "selecionar":
            achar(page, p).select_option(label=valor)
        elif p["acao"] == "marcar":
            achar(page, p).check()
        elif p["acao"] == "clicar":
            achar(page, p).click()
            page.wait_for_load_state("domcontentloaded")
        else:
            baixados += baixar(page, p, destino)
        conferir(page, r["hosts"], estado)
    return baixados


def baixar(page, p, destino):
    saida = []
    alvos = page.get_by_role("link", name=p["texto"], exact=True).or_(page.get_by_role("button", name=p["texto"], exact=True)).all()
    for alvo in alvos[: int(p.get("maximo", 5))]:
        with page.expect_download(timeout=30000) as d:
            alvo.click()
        nome = f"{destino}_{len(list(destino.parent.glob(destino.name + '_*'))) + 1:02}{Path(d.value.suggested_filename).suffix.lower()}"
        d.value.save_as(nome)
        os.chmod(nome, 0o444)  # original não se edita
        saida.append({"arquivo": nome, "url": d.value.url, "nome_no_site": d.value.suggested_filename})
    return saida


def executar(arq, pl, continua=lambda: True, perfil=None, cdp=None, ver=False, pausa=PAUSA):
    """Percorre os termos e grava tudo em research-log/runs/. Não interpreta nem liga pessoas."""
    from playwright.sync_api import Error, sync_playwright

    arq, r, inicio = Path(arq), pl["roteiro"], datetime.datetime.now()
    pasta = arq / "research-log/runs" / f"{inicio:%Y%m%d-%H%M%S-%f}_{r['fonte']}_{pl['pessoa'].split()[0]}"
    pasta.mkdir(parents=True)
    reg = {"inicio": inicio.isoformat(timespec="seconds"), "nivel": 3 if pl["sessao_autenticada"] else 2, **{k: pl[k] for k in ("fonte", "pessoa", "navegador", "sites")}, "roteiro": r, "consultas": []}
    destino = arq / "documents/originals" / f"{inicio:%Y-%m-%d-%H%M%S-%f}_{r['fonte']}_{pl['pessoa'].split()[0]}"
    termos = [(t, False) for t in pl["termos"]]
    if r.get("controle"):  # um nome que com certeza está lá; se não voltar, o zero não vale
        termos.insert(0, (r["controle"], True))

    with sync_playwright() as pw:
        opcoes = {"headless": not ver}
        if os.environ.get("GA_CHROMIUM"):
            opcoes["executable_path"] = os.environ["GA_CHROMIUM"]
        browser = contexto = None
        if cdp:
            browser = pw.chromium.connect_over_cdp(cdp)
            contexto = browser.contexts[0]
        elif perfil:
            contexto = pw.chromium.launch_persistent_context(str(pasta_perfil(perfil)), accept_downloads=True, **opcoes)
        else:
            browser = pw.chromium.launch(**opcoes)
            contexto = browser.new_context(accept_downloads=True)
        page, estado = contexto.new_page(), {}
        try:
            vigiar(page, r["hosts"], estado)
            for n, (termo, controle) in enumerate(termos, 1):
                c = {"termo": termo, "controle": controle, "quando": datetime.datetime.now().isoformat(timespec="seconds"), "resultados": [], "baixados": [], "tela": f"tela-{n:02}.png"}
                reg["consultas"].append(c)
                parar = False
                try:
                    c["baixados"] = passo_a_passo(page, r, termo, estado, continua, destino)
                    c["resultados"] = [re.sub(r"\s+", " ", t).strip()[:500] for t in page.locator(r["resultados"]).all_inner_texts()[:200]]
                    vazio = r["sem_resultado"] in page.locator("body").inner_text()
                    c["estado"] = "com_resultado" if c["resultados"] else "sem_resultado" if vazio else "pagina_inesperada"
                except Parou as e:
                    c["estado"], c["motivo"], parar = "parou", str(e), True
                except KeyboardInterrupt:
                    c["estado"], c["motivo"], parar = "parou", "interrompido pela pessoa", True
                except Error as e:
                    c["estado"], c["motivo"] = "erro", e.message.splitlines()[0]
                c["url"] = page.url
                try:
                    page.screenshot(path=str(pasta / c["tela"]), full_page=True)
                except Error:
                    c["tela"] = None
                (pasta / "execucao.json").write_text(json.dumps(reg, ensure_ascii=False, indent=2), "utf-8")
                if parar:
                    break
                if n < len(termos):
                    time.sleep(pausa)
        finally:
            page.close()
            if not cdp:  # o navegador da pessoa fica aberto
                contexto.close()
                if browser:
                    browser.close()
    return pasta / "execucao.json"


# ---------- integração com o histórico ----------

def registrar(arq, execucao, motivo=None):
    """Passa a execução para o histórico de pesquisas e os arquivos baixados para documentos."""
    arq = Path(arq)
    reg = json.loads(Path(execucao).read_text("utf-8"))
    pub, nome = reg["fonte"].split(" ", 1)
    pessoa, ids = reg["pessoa"].split()[0], []
    controles = [c for c in reg["consultas"] if c["controle"]]
    controle_ok = any(c["estado"] == "com_resultado" for c in controles)
    dados, _ = ga.ler(arq)
    fonte = next((f["id"] for f in dados["sources"] if f["titulo"] == nome), None)
    for c in reg["consultas"]:
        if c["controle"]:
            continue
        if c["baixados"] and not fonte:
            fonte = ga.registrar(arq, "sources", {"titulo": nome, "natureza": "derivada", "url": reg["roteiro"]["url"], "notas": f"Catálogo público: {pub}"})
        docs = []
        for b in c["baixados"]:
            p = Path(b["arquivo"])
            docs.append(ga.registrar(arq, "documents", {"arquivo": p.resolve().relative_to(arq.resolve()).as_posix(), "sha256": ga.sha(p), "titulo": f"Baixado de {nome}, busca por \"{c['termo']}\", a conferir",
                        "pessoas": [pessoa], "fonte": fonte, "lido": "nao_lido", "classe": "documento_original", "nomes_originais": [b["nome_no_site"]], "notas": f"Baixado em {c['quando']} de {b['url']}. Ninguém conferiu se é a mesma pessoa."}))
        s = {"pessoas": [pessoa], "objetivo": reg["roteiro"].get("objetivo", "localizar registros"), "data": c["quando"][:10], "onde": nome, "termos": [c["termo"]], "catalogo": pub, "url": c["url"], "execucao": Path(execucao).resolve().relative_to(arq.resolve()).as_posix(), "detalhe": "completo"}
        if c["estado"] == "com_resultado":
            s.update(resultado="inconclusivo", achado=f"{len(c['resultados'])} linhas de resultado e {len(docs)} arquivos ({', '.join(docs) or 'nenhum'}), a analisar", limitacoes="Nome igual não prova que é a mesma pessoa.", proximos="Ler os resultados, separar homônimos e só então registrar evidência.")
        elif c["estado"] == "sem_resultado" and (controle_ok or not controles):
            s.update(resultado="negativo", **({"controle": f"\"{controles[0]['termo']}\" voltou {len(controles[0]['resultados'])} linhas"} if controle_ok else {"limitacoes": "Sem teste de controle."}))
        elif c["estado"] == "sem_resultado":
            s.update(resultado="inconclusivo", limitacoes="O nome de controle também não voltou: o zero não vale.")
        else:
            s.update(resultado="falhou", restricoes=c.get("motivo", "a página não mostrou resultado nem aviso de vazio"), proximos="Precisa da pessoa: veja a tela guardada na execução.")
        if motivo:
            s["observacoes"] = motivo
        ids.append(ga.registrar(arq, "searches", s))
    return ids


def entrar(perfil, url):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as pw:
        c = pw.chromium.launch_persistent_context(str(pasta_perfil(perfil)), headless=False)
        c.new_page().goto(url)
        input("Faça o login na janela que abriu. O programa não vê sua senha. Quando terminar, tecle Enter aqui. ")
        c.close()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for n in ("plano", "autorizar", "pesquisar"):
        p = sub.add_parser(n)
        p.add_argument("roteiro")
        p.add_argument("arquivo")
        p.add_argument("--pessoa", required=True)
        p.add_argument("--termo", action="append")
        p.add_argument("--perfil")
        p.add_argument("--cdp")
        if n == "autorizar":
            p.add_argument("--frase", help="as palavras exatas da pessoa, quando o sim foi dado na conversa com o agente")
        if n == "pesquisar":
            p.add_argument("--ver", action="store_true", help="mostra a janela do navegador")
            p.add_argument("--motivo", help="por que repetir uma busca já feita")
    p = sub.add_parser("entrar")
    p.add_argument("perfil")
    p.add_argument("url")
    p = sub.add_parser("revogar")
    p.add_argument("arquivo")
    p.add_argument("--perfil")
    a = ap.parse_args(argv)

    if a.cmd == "revogar":
        revogar(a.arquivo, a.perfil)
        print("Autorização apagada." + (f" Sessão '{a.perfil}' apagada. Saia também pelo site, para encerrar o login lá." if a.perfil else ""))
        return 0
    if a.cmd == "entrar":
        if not re.fullmatch(r"[a-z0-9-]{1,40}", a.perfil):
            raise SystemExit("Nome de perfil: só letras minúsculas, números e hífen.")
        entrar(a.perfil, a.url)
        return 0

    dados, erros = ga.ler(a.arquivo)
    if erros:
        raise SystemExit("\n".join(erros))
    r, fonte = ler_roteiro(a.roteiro)
    pl = montar_plano(r, fonte, dados, a.arquivo, a.pessoa, a.termo, a.perfil, a.cdp)
    if a.cmd == "plano":
        print(explicar(pl))
    elif a.cmd == "autorizar":
        print(explicar(pl))
        frase = a.frase
        if frase is None:
            frase = input("\nEscreva \"autorizo\" para permitir por 24 horas: ")
            if ga.limpo(frase) != "autorizo":
                raise SystemExit("Sem autorização, nada feito.")
        autorizar(a.arquivo, pl, frase)
        print("Autorizado por 24 horas, só para este plano. Para desistir: navegador.py revogar.")
    else:
        if not autorizado(a.arquivo, pl):
            raise SystemExit("Este plano não está autorizado. Mostre o plano à pessoa e use o comando autorizar.")
        feitas = [s for t in pl["termos"] for s in ga.ja_pesquisei(dados, t, fonte["name"]) if s["resultado"] != "falhou"]
        if feitas and not a.motivo:
            raise SystemExit(f"Já pesquisado: {', '.join(sorted({s['id'] for s in feitas}))}. Para repetir, diga o --motivo.")
        if not robos_permitem(r["url"]):
            raise SystemExit("O robots.txt do site não permite programa nessa página. Pesquise à mão com o comando plano.")
        ex = executar(a.arquivo, pl, lambda: autorizado(a.arquivo, pl), a.perfil, a.cdp, a.ver)
        print("Registrado:", ", ".join(registrar(a.arquivo, ex, a.motivo)) or "nada", "|", ex)
    return 0


if __name__ == "__main__":
    sys.exit(main())
