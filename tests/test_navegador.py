"""Automação contra um site fictício nesta máquina. Nenhum site real é acessado."""
import copy
import datetime
import json
import os
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import fontes  # noqa: E402
import ga  # noqa: E402
import navegador as nav  # noqa: E402

try:
    import playwright.sync_api  # noqa: F401
    TEM = True
except ImportError:
    TEM = False

FORM = "<title>Arquivo Inventado</title><form action=/busca><label>Nome <input name=nome></label><button>Pesquisar</button></form>"
LIVRO = {"Teresa Melo Jatobá": 2, "Controle Curió": 1}


class Site(BaseHTTPRequestHandler):
    robos = "User-agent: *\nDisallow: /proibido\n"

    def do_GET(self):
        u, tipo, extra = urlparse(self.path), "text/html; charset=utf-8", []
        nome, codigo = parse_qs(u.query).get("nome", [""])[0], 200
        if u.path == "/robots.txt":
            corpo, tipo = self.robos, "text/plain"
        elif u.path == "/busca":
            linhas = "".join(f"<li class=r>{nome}, livro {i}</li>" for i in range(LIVRO.get(nome, 0)))
            corpo = f"<ul>{linhas}</ul><a href=/livro.pdf>Baixar imagem</a>" if linhas else "<p>Nada encontrado</p>"
        elif u.path == "/livro.pdf":
            corpo, tipo, extra = "papel inventado", "application/pdf", [("Content-Disposition", "attachment; filename=livro.pdf")]
        elif u.path == "/captcha":
            corpo = FORM + "<div class=g-recaptcha></div>"
        elif u.path == "/senha":
            corpo = FORM + "<input type=password>"
        elif u.path == "/cartao":
            corpo = FORM + "<input autocomplete=cc-number>"
        elif u.path == "/desvio":
            corpo, codigo, extra = "", 302, [("Location", f"http://localhost:{self.server.server_port}/")]
        elif u.path == "/recusa":
            corpo, codigo = "não", 403
        else:
            corpo = FORM
        dados = corpo.encode()
        self.send_response(codigo)
        for k, v in [("Content-Type", tipo), ("Content-Length", str(len(dados))), *extra]:
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(dados)

    def log_message(self, *a):
        pass


class Base(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.tmp = Path(t.name)
        self.arq = self.tmp / "familia"
        ga.iniciar(self.arq)
        for p in ({"nome": "Teresa Melo Jatobá", "vivo": False}, {"nome": "Neto Jatobá", "vivo": True}, {"nome": "Zulmira Embuia", "vivo": False}):
            ga.registrar(self.arq, "people", p)
        self.srv = ThreadingHTTPServer(("127.0.0.1", 0), Site)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.addCleanup(self.srv.server_close)
        self.addCleanup(self.srv.shutdown)
        self.base = f"http://127.0.0.1:{self.srv.server_port}"
        ficha = {**fontes.carregar()[0], "source_id": "PUB0001", "name": "Arquivo Inventado", "automation_possible": "sim"}
        self.cat = self.tmp / "catalogo.jsonl"
        fontes.salvar([ficha], self.cat)
        self.rot = {"fonte": "PUB0001", "url": self.base + "/", "hosts": ["127.0.0.1"], "controle": "Controle Curió", "resultados": "li.r", "sem_resultado": "Nada encontrado",
                    "passos": [{"acao": "preencher", "campo": "Nome", "valor": "{termo}"}, {"acao": "clicar", "texto": "Pesquisar"}]}

    def plano(self, pessoa="P0001", rot=None, **k):
        arq = self.tmp / "roteiro.json"
        arq.write_text(json.dumps(rot or self.rot), "utf-8")
        r, fonte = nav.ler_roteiro(arq, self.cat)
        return nav.montar_plano(r, fonte, ga.ler(self.arq)[0], self.arq, pessoa, k.pop("termos", None), **k)


class Regras(Base):
    def test_roteiro_nao_gasta_nao_declara_nem_usa_dado_sensivel(self):
        for passo in ({"acao": "clicar", "texto": "Solicitar certidão"}, {"acao": "clicar", "texto": "Pagar agora"}, {"acao": "clicar", "texto": "Li e aceito"},
                      {"acao": "preencher", "campo": "Senha", "valor": "x"}, {"acao": "preencher", "campo": "CPF", "valor": "x"}, {"acao": "executar", "texto": "x"}):
            with self.subTest(passo), self.assertRaises(SystemExit):
                self.plano(rot={**self.rot, "passos": [passo]})

    def test_fonte_que_nao_aceita_programa(self):
        f = fontes.carregar(self.cat)
        for valor in ("nao", "nao_verificado"):
            f[0]["automation_possible"] = valor
            fontes.salvar(f, self.cat)
            with self.subTest(valor), self.assertRaises(SystemExit):
                self.plano()
        self.plano(rot={**self.rot, "termos_de_uso": "lido em 2026-12-27, permite"})

    def test_vivo_porta_de_fora_e_perfil_ruim(self):
        for k in ({"pessoa": "P0002"}, {"cdp": "http://10.0.0.5:9222"}, {"perfil": "../x"}, {"perfil": "a", "cdp": "http://127.0.0.1:9222"}, {"termos": [str(i) for i in range(21)]}):
            with self.subTest(k), self.assertRaises(SystemExit):
                self.plano(**k)

    def test_autorizacao_vale_so_para_o_plano_mostrado_e_vence(self):
        pl = self.plano()
        self.assertFalse(nav.autorizado(self.arq, pl))
        with self.assertRaises(SystemExit):
            nav.autorizar(self.arq, pl, "  ")
        nav.autorizar(self.arq, pl, "pode pesquisar")
        self.assertTrue(nav.autorizado(self.arq, pl))
        self.assertFalse(nav.autorizado(self.arq, self.plano(termos=["Outra"])))
        self.assertFalse(nav.autorizado(self.arq, pl, datetime.datetime.now() + datetime.timedelta(hours=25)))
        nav.revogar(self.arq)
        self.assertFalse(nav.autorizado(self.arq, pl))

    def test_revogar_apaga_so_a_sessao_pedida(self):
        with mock.patch.object(nav, "PERFIS", self.tmp / "perfis"):
            nav.pasta_perfil("ana"), nav.pasta_perfil("bento")
            nav.revogar(self.arq, "ana")
            self.assertEqual([p.name for p in nav.PERFIS.iterdir()], ["bento"])
            with self.assertRaises(SystemExit):
                nav.revogar(self.arq, "..")

    def test_robots(self):
        self.assertTrue(nav.robos_permitem(self.base + "/"))
        self.assertFalse(nav.robos_permitem(self.base + "/proibido"))

    def test_comando_exige_autorizacao_e_recusa_nao(self):
        (self.tmp / "roteiro.json").write_text(json.dumps(self.rot), "utf-8")
        args = [str(self.tmp / "roteiro.json"), str(self.arq), "--pessoa", "P0001"]
        with mock.patch.object(fontes, "CATALOGO", self.cat), mock.patch("builtins.print"):
            with self.assertRaisesRegex(SystemExit, "não está autorizado"):
                nav.main(["pesquisar", *args])
            with mock.patch("builtins.input", return_value="não"), self.assertRaises(SystemExit):
                nav.main(["autorizar", *args])
        self.assertFalse((self.arq / nav.AUTORIZACAO).exists())


@unittest.skipUnless(TEM, "Playwright não instalado: a automação é opcional")
class Navegador(Base):
    def roda(self, pl=None, **k):
        ex = nav.executar(self.arq, pl or self.plano(), pausa=0, **k)
        return ex, json.loads(ex.read_text("utf-8"))["consultas"]

    def buscas(self):
        return ga.ler(self.arq)[0]["searches"]

    def test_achou_guarda_tela_arquivo_e_historico_sem_criar_parentesco(self):
        self.rot["passos"].append({"acao": "baixar", "texto": "Baixar imagem"})
        ex, c = self.roda()
        self.assertEqual([(x["estado"], len(x["resultados"]), len(x["baixados"])) for x in c], [("com_resultado", 1, 1), ("com_resultado", 2, 1)])
        self.assertTrue((ex.parent / c[1]["tela"]).read_bytes().startswith(b"\x89PNG"))
        nav.registrar(self.arq, ex)
        dados, _ = ga.ler(self.arq)
        s, d = dados["searches"][0], dados["documents"][0]
        self.assertEqual((s["resultado"], s["catalogo"], s["termos"]), ("inconclusivo", "PUB0001", ["Teresa Melo Jatobá"]))
        self.assertEqual((d["classe"], d["lido"], d["nomes_originais"]), ("documento_original", "nao_lido", ["livro.pdf"]))
        self.assertFalse(os.stat(self.arq / d["arquivo"]).st_mode & 0o222)
        self.assertEqual((dados["relationships"], dados["evidence"]), ([], []))
        self.assertEqual(ga.validar(self.arq)[0], [])

    def test_comando_inteiro_e_nao_repete_busca(self):
        (self.tmp / "roteiro.json").write_text(json.dumps(self.rot), "utf-8")
        args = [str(self.tmp / "roteiro.json"), str(self.arq), "--pessoa", "P0001"]
        with mock.patch.object(fontes, "CATALOGO", self.cat), mock.patch.object(nav, "PAUSA", 0), mock.patch("builtins.print"):
            nav.main(["autorizar", *args, "--frase", "pode pesquisar"])
            nav.main(["pesquisar", *args])
            self.assertEqual(len(self.buscas()), 1)
            with self.assertRaisesRegex(SystemExit, "Já pesquisado: S0001"):
                nav.main(["pesquisar", *args])

    def test_zero_com_controle_e_negativo_e_sem_controle_nao_vale(self):
        nav.registrar(self.arq, self.roda(self.plano("P0003"))[0])
        nav.registrar(self.arq, self.roda(self.plano("P0003", rot={**self.rot, "controle": "Nome Que Não Volta"}))[0], "refazer com outro controle")
        self.assertEqual([s["resultado"] for s in self.buscas()], ["negativo", "inconclusivo"])
        self.assertIn("Controle Curió", self.buscas()[0]["controle"])

    def test_para_e_chama_a_pessoa(self):
        for caminho, motivo in (("/captcha", "CAPTCHA"), ("/senha", "senha"), ("/cartao", "pagamento"), ("/desvio", "fora do que foi autorizado"), ("/recusa", "403")):
            with self.subTest(caminho):
                _, c = self.roda(self.plano(rot={**self.rot, "url": self.base + caminho}))
                self.assertEqual((len(c), c[0]["estado"]), (1, "parou"))
                self.assertIn(motivo, c[0]["motivo"])

    def test_pagina_mudou_nao_vira_negativo(self):
        ex, _ = self.roda(self.plano(rot={**self.rot, "resultados": "li.x", "sem_resultado": "outro aviso"}))
        nav.registrar(self.arq, ex)
        self.assertEqual(self.buscas()[0]["resultado"], "falhou")

    def test_retirar_a_autorizacao_interrompe(self):
        vezes = iter([True, True, False])
        _, c = self.roda(continua=lambda: next(vezes, False))
        self.assertEqual([x["estado"] for x in c], ["com_resultado", "parou"])

    def test_perfil_guardado(self):
        with mock.patch.object(nav, "PERFIS", self.tmp / "perfis"):
            _, c = self.roda(self.plano(perfil="ana"), perfil="ana")
            self.assertEqual(c[-1]["estado"], "com_resultado")
            self.assertEqual(os.stat(nav.PERFIS / "ana").st_mode & 0o777, 0o700)

    def test_ligar_no_navegador_ja_aberto_nao_o_fecha(self):
        from playwright.sync_api import sync_playwright
        import socket
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            porta = s.getsockname()[1]
        with sync_playwright() as pw:
            caminho = os.environ.get("GA_CHROMIUM") or pw.chromium.executable_path
        import subprocess
        import time
        import urllib.request
        chrome = subprocess.Popen([caminho, "--headless", "--no-sandbox", f"--remote-debugging-port={porta}", f"--user-data-dir={self.tmp / 'chrome'}", "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.addCleanup(lambda: (chrome.terminate(), chrome.wait()))
        cdp = f"http://127.0.0.1:{porta}"
        for _ in range(50):
            try:
                urllib.request.urlopen(cdp + "/json/version", timeout=2).close()
                break
            except OSError:
                time.sleep(0.2)
        _, c = self.roda(self.plano(cdp=cdp), cdp=cdp)
        self.assertEqual(c[-1]["estado"], "com_resultado")
        self.assertIsNone(chrome.poll())


if __name__ == "__main__":
    unittest.main()
