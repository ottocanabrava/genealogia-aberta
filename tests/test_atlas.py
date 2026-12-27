"""Testes do Atlas Familiar. Família inventada; nenhum dado real."""
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
import atlas  # noqa: E402
import ga  # noqa: E402

EXEMPLO = RAIZ / "tests/example-archive"
VIVA = "Marina Embuia Jatobá"

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None


def dados_de(pagina):
    return json.loads(re.search(r'id="dados">(.*?)</script>', Path(pagina).read_text("utf-8"), re.S)[1])


class Caso(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.tmp = Path(t.name)
        self.arq = self.tmp / "familia"
        shutil.copytree(EXEMPLO, self.arq, ignore=shutil.ignore_patterns("atlas"))
        for p in ga.PASTAS:
            (self.arq / p).mkdir(parents=True, exist_ok=True)

    def muda(self, tabela, numero, **campos):
        p = self.arq / ga.TABELAS[tabela]
        regs = [json.loads(l) for l in p.read_text("utf-8").splitlines()]
        for r in regs:
            if r["id"] == numero:
                r.update(campos)
        p.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in regs), "utf-8")

    def gera(self, para="pesquisador", **k):
        return atlas.gerar(self.arq, para, **k)[0]


class Privacidade(Caso):
    def setUp(self):
        super().setUp()
        self.viva = ga.registrar(self.arq, "people", {"nome": VIVA, "vivo": True})
        ga.registrar(self.arq, "relationships", {"tipo": "mae", "de": "P0010", "para": self.viva, "nivel": "relato_familiar", "justificativa": "relato"})

    def test_pessoa_viva_some_do_publico_e_na_familia_e_so_nome(self):
        self.assertNotIn("Marina", self.gera("publico").read_text("utf-8"))
        d = dados_de(self.gera("familia"))
        ficha = next(p for p in d["people"] if p["id"] == self.viva)
        self.assertEqual(set(ficha) - {"sobrenomes", "geracao"}, {"id", "nome", "vivo"})

    def test_texto_que_cita_pessoa_viva_fica_de_fora(self):
        self.muda("evidence", "E0002", afirmacao=f"Bento era avô de {VIVA}")
        self.muda("events", "T0006", notas=f"contado por {VIVA}")  # nota não sai do arquivo; o fato pode sair
        (self.arq / "family-book/chapters/030.md").write_text(f"# X\n\n> Situação: pronto. Pessoas: P0002. Acesso: publico.\n\n{VIVA} contou [E0002].\n", "utf-8")
        for para in ("familia", "publico"):
            pagina = self.gera(para)
            d = dados_de(pagina)
            self.assertNotIn("E0002", [e["id"] for e in d["evidence"]])
            self.assertIn("T0006", [e["id"] for e in d["events"]])
            self.assertNotIn("030", [b["id"] for b in d["bios"]])
            self.assertNotIn("contado por", pagina.read_text("utf-8"))

    def test_arquivo_de_texto_que_cita_pessoa_viva_fica_de_fora(self):
        ga.registrar(self.arq, "people", {"nome": "Inês Jatobá", "vivo": True})
        for cod in ("utf-8", "latin-1"):
            p = self.arq / f"documents/originals/conversa #1 {cod}.txt"
            p.write_text("Contado por Inês Jatobá no porto", cod)
            doc = ga.registrar(self.arq, "documents", {"arquivo": p.relative_to(self.arq).as_posix(), "sha256": ga.sha(p), "titulo": "Conversa", "acesso": "publico"})
            for para in ("familia", "publico"):
                pagina, fora, _ = atlas.gerar(self.arq, para)
                self.assertIn(f"documents/{doc}", fora)
                self.assertNotIn("Contado por", pagina.read_text("utf-8"))
                self.assertEqual(list((pagina.parent / "midia").glob(f"{doc}*")), [])
        ficha = dados_de(self.gera())["documents"][-1]
        self.assertIn("Inês Jatobá", ficha["conteudo"])
        self.assertTrue(ficha["url"].endswith("conversa%20%231%20latin-1.txt"), ficha["url"])

    def test_etapa_com_pessoa_viva_cai_e_rascunho_nao_sai(self):
        h = ga.ler(self.arq)[0]["narratives"][0]
        h["etapas"][0]["pessoas"], h["etapas"][1]["aprovada"] = [self.viva], False
        self.muda("narratives", "N0001", etapas=h["etapas"])
        self.assertEqual(len(dados_de(self.gera("familia"))["narratives"][0]["etapas"]), 6)
        self.muda("narratives", "N0001", situacao="rascunho")
        self.assertEqual(dados_de(self.gera("familia"))["narratives"], [])
        self.assertEqual(len(dados_de(self.gera())["narratives"]), 1)

    def test_menos_de_110_anos_sem_morte_conta_como_viva(self):
        self.assertTrue(atlas.tida_como_viva({"vivo": False, "nascimento": {"data": "~1950"}}))
        self.assertFalse(atlas.tida_como_viva({"vivo": False, "nascimento": {"data": "1850"}}))
        self.assertFalse(atlas.tida_como_viva({"vivo": False, "nascimento": {"data": "1950"}, "morte": {"data": "1990"}}))

    def test_sem_marca_documento_nao_sai_e_publico_so_leva_o_marcado(self):
        self.muda("documents", "D0001", acesso="pesquisador")
        pagina = self.gera("familia")
        self.assertNotIn("D0001", [d["id"] for d in dados_de(pagina)["documents"]])
        self.assertFalse((pagina.parent / "midia/D0001.svg").exists())
        d = dados_de(self.gera("publico"))
        self.assertEqual([p for p in d["people"] if p["id"] == "P0004"], [])
        self.assertEqual((d["searches"], d["hypotheses"], d["conflicts"]), ([], [], []))
        self.assertNotIn("arquivo", d["documents"][0])

    def test_midia_antiga_sai_quando_o_acesso_muda(self):
        self.assertTrue((self.gera("familia").parent / "midia/D0001.svg").exists())
        self.muda("documents", "D0001", acesso="pesquisador")
        self.assertFalse((self.gera("familia").parent / "midia/D0001.svg").exists())

    def test_foto_com_metadados_nao_vai_a_publico(self):
        foto = self.arq / "photographs/f.jpg"
        foto.write_bytes(b"\xff\xd8\xff\xe1\x00\x10Exif\0\0GPS")
        n = ga.registrar(self.arq, "documents", {"arquivo": "photographs/f.jpg", "sha256": ga.sha(foto), "titulo": "Foto", "acesso": "publico"})
        pagina, _, avisos = atlas.gerar(self.arq, "publico")
        self.assertNotIn(n, [d["id"] for d in dados_de(pagina)["documents"]])
        self.assertIn("metadados", avisos[0])

    def test_nao_gera_no_projeto_publico_nem_em_pasta_ocupada(self):
        with self.assertRaisesRegex(SystemExit, "dentro do projeto público"):
            self.gera(saida=RAIZ / "saida")
        (self.tmp / "cheia").mkdir()
        (self.tmp / "cheia/x.txt").touch()
        with self.assertRaisesRegex(SystemExit, "outras coisas"):
            self.gera(saida=self.tmp / "cheia")


class Pagina(Caso):
    def test_arquivo_unico_nao_depende_de_nada(self):
        pagina = self.gera("familia", unico=True)
        self.assertFalse((pagina.parent / "midia").exists())
        self.assertTrue(all(d["url"].startswith("data:") for d in dados_de(pagina)["documents"]))

    def test_texto_do_arquivo_nao_fecha_o_script(self):
        self.muda("people", "P0001", nome="</script><script>alert(1)</script>")
        self.assertNotIn("<script>alert", self.gera().read_text("utf-8"))

    def test_lugar_por_variante_e_lugar_sem_ficha(self):
        self.muda("events", "T0001", lugar="Villa Inventada")
        self.muda("events", "T0003", lugar="Sítio Sem Ficha")
        d = dados_de(self.gera())
        ev = {e["id"]: e for e in d["events"]}
        self.assertEqual((ev["T0001"]["lugar"], ev["T0001"]["lugar_nome"]), ("G0001", "Villa Inventada"))
        self.assertIn(ev["T0003"]["lugar"], [g["id"] for g in d["places"]])

    def test_geracoes_e_nascimento_sem_repetir(self):
        d = dados_de(self.gera())
        g = {p["id"]: p.get("geracao") for p in d["people"]}
        self.assertEqual([g[i] for i in ("P0011", "P0006", "P0002", "P0003", "P0009", "P0010", "P0005")], [1, 2, 3, 4, 4, 5, 6])
        self.assertIsNone(g["P0004"])  # só hipótese liga: não ganha geração
        self.assertEqual(len([e for e in d["events"] if e.get("tipo") == "nascimento" and e["pessoas"] == ["P0003"]]), 1)

    def test_arquivo_sem_as_tabelas_novas_continua_valendo(self):
        shutil.rmtree(self.arq / "places")
        shutil.rmtree(self.arq / "narratives")
        self.assertEqual(ga.validar(self.arq)[0], [])
        self.gera()

    def test_configuracao_recusa_cor_ilegivel_e_campo_errado(self):
        for conf, erro in (({"cores": {"tinta": "#eeeeee"}}, "ilegível"), ({"cores": {"tinta": "red;}"}}, "inválida"), ({"cor": "x"}, "desconhecido"), ({"titulo": 3}, "devia ser")):
            (self.arq / "atlas.json").write_text(json.dumps(conf), "utf-8")
            with self.assertRaisesRegex(SystemExit, erro):
                atlas.configuracao(self.arq)

    def test_markdown_escapa_html_e_liga_so_prova_que_existe(self):
        t = atlas.md("# T\n\nA <b> [E0001] [E9999] **x**\n\n- um\n- dois\n\n| a | b |\n|---|---|\n| 1 | 2 |", {"E0001"})
        self.assertIn('&lt;b&gt; <a class="ref" href="#/registro/E0001">', t)
        self.assertNotIn("E9999", t)
        self.assertIn("<li>dois</li>", t)
        self.assertIn("<td>2</td>", t)


class Entrada(Caso):
    def test_comecar_com_quase_nada(self):
        novo = self.tmp / "nova"
        atlas.comecar(novo)
        texto = (novo / "README.md").read_text("utf-8")
        self.assertIn("# Arquivo da família", texto)
        for vergonha in ("None", "[]", "desconhecid", "0 "):
            self.assertNotIn(vergonha, texto)
        self.assertEqual(ga.validar(novo), ([], []))
        self.assertTrue((novo / "atlas/pesquisador/index.html").exists())

    def test_comecar_com_tudo(self):
        ged, capa = self.tmp / "a.ged", self.tmp / "capa.svg"
        ged.write_text("0 HEAD", "utf-8")
        capa.write_text("<svg xmlns='http://www.w3.org/2000/svg'/>", "utf-8")
        novo = self.tmp / "nova"
        atlas.comecar(novo, "Curió", "Curió, Jatobá", "Rita Curió Jatobá", ged, capa)
        texto = (novo / "README.md").read_text("utf-8")
        self.assertIn("# Arquivo da família Curió", texto)
        self.assertIn("photographs/capa.svg", texto)
        self.assertEqual(ga.validar(novo), ([], []))
        self.assertTrue(ga.ler(novo)[0]["people"][0]["vivo"])

    def test_comecar_nao_cria_nada_se_o_caminho_esta_errado(self):
        with self.assertRaisesRegex(SystemExit, "Nada foi criado"):
            atlas.comecar(self.tmp / "nova", capa=self.tmp / "nao-existe.jpg")
        self.assertFalse((self.tmp / "nova").exists())

    def test_readme_nao_apaga_o_que_a_pessoa_escreveu(self):
        r = self.arq / "README.md"
        antes = r.read_text("utf-8")
        with self.assertRaisesRegex(SystemExit, "escrito à mão"):
            atlas.readme(self.arq)
        self.assertEqual(r.read_text("utf-8"), antes)
        r.write_text(f"Meu texto\n{atlas.INICIO}\nvelho\n{atlas.FIM}\nfim", "utf-8")
        atlas.readme(self.arq)
        texto = r.read_text("utf-8")
        self.assertTrue(texto.startswith("Meu texto") and texto.endswith("fim"))
        self.assertNotIn("velho", texto)
        self.assertIn("Quem eram os pais de Simão?", texto)


class Historias(Caso):
    def test_sugestao_so_com_prova_e_rascunho_com_lacuna(self):
        dados = ga.ler(self.arq)[0]
        s = atlas.sugestoes(dados)
        self.assertNotIn("T0010", [e["id"] for _, evs in s.values() for e in evs])  # sem evidência
        h = atlas.rascunho(dados, "pessoa:P0002")
        self.assertIn("lacuna", [x["voz"] for x in h["etapas"]])
        self.assertFalse(any(x["aprovada"] for x in h["etapas"]))
        n = ga.registrar(self.arq, "narratives", h)
        self.assertEqual(ga.validar(self.arq)[0], [])
        with self.assertRaisesRegex(SystemExit, "Nenhuma etapa aprovada"):
            atlas.aprovar(self.arq, n)
        titulos = [x["titulo"] for x in h["etapas"]]
        h = atlas.etapas(self.arq, n, ordem="2,1", aprovar="2")
        self.assertEqual([x["titulo"] for x in h["etapas"]], [titulos[1], titulos[0]])
        self.assertEqual(atlas.aprovar(self.arq, n)["situacao"], "aprovada")
        h = atlas.etapas(self.arq, n, etapa=1, texto="Outro texto")
        self.assertFalse(h["etapas"][0]["aprovada"])  # mudou, precisa de novo sim
        for ruim in ("0", "9,9", "a"):
            with self.assertRaises(SystemExit):
                atlas.etapas(self.arq, n, ordem=ruim)

    def test_contexto_do_ano_entra_uma_vez_e_filho_nao_e_sobrenome(self):
        dados = ga.ler(self.arq)[0]
        dados["people"][1]["nome"] = "Bento Curió Filho"
        base = {"pessoas": ["P0002"], "nivel": "fato_documentado", "evidencias": ["E0002"]}
        dados["events"] = [{"id": f"T900{i}", "data": f"1900-0{i}", "descricao": f"Fato {i}", **base} for i in (1, 2, 3)]
        dados["events"].append({"id": "T9009", "data": "1900", "descricao": "Seca", "tipo": "contexto", "nivel": "fato_documentado", "fontes": ["F0001"]})
        self.assertEqual([x["voz"] for x in atlas.rascunho(dados, "pessoa:P0002")["etapas"]].count("contexto"), 1)
        self.assertIn("sobrenome:Curió", atlas.sugestoes(dados))
        self.assertNotIn("sobrenome:Filho", atlas.sugestoes(dados))

    def test_etapa_documentada_pede_prova(self):
        h = ga.ler(self.arq)[0]["narratives"][0]
        del h["etapas"][0]["evidencias"]
        self.muda("narratives", "N0001", etapas=h["etapas"])
        self.assertIn("sem evidencias", ga.validar(self.arq)[0][0])
        h["etapas"][0]["evidencias"] = ["E0099"]
        self.muda("narratives", "N0001", etapas=h["etapas"])
        self.assertIn("E0099 não existe", ga.validar(self.arq)[0][0])


@unittest.skipUnless(sync_playwright, "sem Playwright")
class NoNavegador(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t = tempfile.TemporaryDirectory()
        arq = Path(cls.t.name) / "familia"
        shutil.copytree(EXEMPLO, arq, ignore=shutil.ignore_patterns("atlas"))
        p = arq / ga.TABELAS["people"]
        p.write_text(p.read_text("utf-8").replace('"ferroviário"', '"<img src=x onerror=window.furou=1>"'), "utf-8")
        cls.url = atlas.gerar(arq)[0].as_uri()
        cls.pw = sync_playwright().start()
        cls.nav = cls.pw.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.nav.close()
        cls.pw.stop()
        cls.t.cleanup()

    def setUp(self):
        self.erros = []
        self.p = self.nav.new_page(viewport={"width": 390, "height": 844})
        self.p.on("pageerror", lambda e: self.erros.append(str(e)))
        self.addCleanup(self.p.close)

    def abre(self, rota=""):
        self.p.goto(f"{self.url}#/{rota}")

    def test_toda_pagina_abre_sem_erro_e_cabe_na_tela(self):
        d = ga.ler(EXEMPLO)[0]
        rotas = ["", "historias", "pessoas", "arvore", "ramos", "lugares", "tempo", "tempo?ano=1900", "documentos", "historia/N0001/ler", "busca?q=bento", "texto/010-teresa"]
        rotas += [f"registro/{r['id']}" for t in ("people", "places", "documents", "events", "narratives", "evidence", "sources") for r in d[t]]
        for largura in (390, 820, 1280):
            self.p.set_viewport_size({"width": largura, "height": 844})
            for r in rotas:
                self.abre(r)
                self.assertNotIn("não existe nesta versão", self.p.inner_text("#conteudo"), r)
                self.assertLessEqual(self.p.evaluate("document.documentElement.scrollWidth - innerWidth"), 0, f"{r} em {largura}")
        self.assertEqual(self.erros, [])
        self.assertIsNone(self.p.evaluate("window.furou || null"))
        self.abre("pessoa/__proto__")
        self.assertIn("não existe nesta versão", self.p.inner_text("#conteudo"))

    def test_arvore_prova_e_filtro(self):
        self.abre("arvore/P0003")
        antes = self.p.locator(".no").count()
        self.p.locator(".no.foco .sobe").click()
        self.assertLess(self.p.locator(".no").count(), antes)
        self.abre("arvore/P0002")
        self.assertIn("Hipótese", self.p.locator(".no.duvida").inner_text())
        self.abre("pessoa/P0003")
        self.p.locator(".nivel").first.click()
        self.assertIn("nascida a dous", self.p.inner_text("dialog"))
        self.p.keyboard.press("Escape")
        self.abre("tempo")
        self.p.locator("summary").first.click()
        self.p.select_option("[name=tipo]", "migracao")
        self.assertIn("tipo=migracao", self.p.url)
        self.assertEqual(self.p.locator(".assentos > li").count(), 2)

    def test_historia_avanca_volta_e_retoma(self):
        self.abre("historia/N0001/1")
        self.p.keyboard.press("ArrowRight")
        self.p.wait_for_function("document.querySelector('h1').textContent === 'Número 118'")
        self.p.locator("[data-telao]").click()
        self.assertTrue(self.p.evaluate("document.body.classList.contains('telao')"))
        self.abre("")
        self.p.wait_for_selector(".capa")
        self.assertIn("Continuar", self.p.inner_text(".capa"))
        self.p.locator(".capa .cheio").click()
        self.assertTrue(self.p.url.endswith("historia/N0001/2"))
        self.assertEqual(self.erros, [])


if __name__ == "__main__":
    unittest.main()
