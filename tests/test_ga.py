"""Testes com família inventada. Nenhum dado real."""
import copy
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
import ga  # noqa: E402

ORIGINAL = b"papel inventado"
BASE = {
    "people": [
        {"id": "P0001", "nome": "Teresa Melo Jatobá", "vivo": False, "nascimento": {"data": "1870"}, "morte": {"data": "1940"}, "variantes": ["Thereza Mello Jatobá"]},
        {"id": "P0002", "nome": "Bento Curió Embuia", "vivo": False, "nascimento": {"data": "1865"}},
        {"id": "P0003", "nome": "Rita Jatobá Curió", "vivo": False, "nascimento": {"data": "1895"}},
        {"id": "P0004", "nome": "Neto Jatobá Curió", "vivo": True},
    ],
    "sources": [{"id": "F0001", "titulo": "Livro de batismos inventado", "natureza": "original"}],
    "documents": [{"id": "D0001", "arquivo": "documents/originals/batismo.txt", "sha256": hashlib.sha256(ORIGINAL).hexdigest(), "titulo": "Batismo"}],
    "evidence": [{"id": "E0001", "afirmacao": "Rita é filha de Teresa", "fonte": "F0001", "documento": "D0001", "pessoas": ["P0003", "P0001"], "tipo": "direta", "informacao": "primaria", "lido": "imagem"}],
    "relationships": [
        {"id": "R0001", "tipo": "mae", "de": "P0001", "para": "P0003", "nivel": "fato_documentado", "evidencias": ["E0001"]},
        {"id": "R0002", "tipo": "pai", "de": "P0002", "para": "P0003", "nivel": "hipotese", "justificativa": "mesma casa em 1895"},
    ],
    "searches": [{"id": "S0001", "pessoas": ["P0001"], "objetivo": "óbito", "data": "2026-01-10", "onde": "Jornal Inventado", "termos": ["Teresa Melo Jatobá"], "resultado": "negativo", "controle": "a palavra 'praça' voltou 40 páginas"}],
    "events": [{"id": "T0001", "data": "1895", "descricao": "Batismo de Rita", "pessoas": ["P0003"], "nivel": "fato_documentado", "evidencias": ["E0001"]}],
}


class Caso(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.tmp = Path(t.name)
        self.arq = self.tmp / "familia"
        ga.iniciar(self.arq)
        (self.arq / "documents/originals/batismo.txt").write_bytes(ORIGINAL)
        self.d = copy.deepcopy(BASE)

    def valida(self):
        for t, regs in self.d.items():
            (self.arq / ga.TABELAS[t]).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in regs), "utf-8")
        return ga.validar(self.arq)

    def erro(self, trecho):
        erros, _ = self.valida()
        self.assertTrue(any(trecho in e for e in erros), f"esperava '{trecho}' em {erros}")

    # integridade dos registros
    def test_retomar_junta_o_que_esta_aberto(self):
        self.d["questions"] = [{"id": "Q0001", "pergunta": "Onde Teresa morreu?", "quem": "pesquisa", "pessoas": ["P0001"]}]
        self.d["searches"][0]["imagens_vistas"] = "1-40"
        self.d["searches"][0]["proximos"] = "seguir da imagem 41"
        self.valida()
        dados, _ = ga.ler(self.arq)
        texto = "\n".join(ga.retomar(dados, "Thereza Mello Jatobá"))
        for trecho in ("P0001", "Onde Teresa morreu?", "imagens vistas: 1-40", "próximo: seguir da imagem 41"):
            self.assertIn(trecho, texto)
        self.assertNotIn("Onde Teresa", "\n".join(ga.retomar(dados, "P0002")))
        self.assertIn("Ninguém", ga.retomar(dados, "Fulano Inexistente")[0])

    def test_pontes_aponta_pistas_sem_juntar_grupos(self):
        self.d["people"] += [{"id": "P0005", "nome": "Ana Embuya Sucupira", "vivo": False}, {"id": "P0006", "nome": "Joaquim Ipê", "vivo": False}]
        self.d["places"] = [{"id": "G0001", "nome": "Vila Inventada"}]
        self.d["events"] += [{"id": "T0002", "data": "1890", "descricao": "Casamento", "lugar": "G0001", "pessoas": ["P0002", "P0006"], "nivel": "fato_documentado"},
                             {"id": "T0003", "data": "1901", "descricao": "Batismo", "lugar": "G0001", "pessoas": ["P0005", "P0006"], "nivel": "fato_documentado"}]
        self.valida()
        dados, _ = ga.ler(self.arq)
        self.assertIn(["P0001", "P0003"], ga.grupos(dados))  # a hipótese de pai não junta P0002
        texto = "\n".join(ga.pontes(dados))
        for trecho in ("Pista não é parentesco", "hipótese: R0002 (mesma casa em 1895)", "aparece em papéis dos dois: P0006 Joaquim Ipê",
                       "mesmo lugar, até 30 anos de diferença: Vila Inventada", "sobrenome: Embuia", "mesmo papel: T0003"):
            self.assertIn(trecho, texto)
        self.assertNotIn("Neto", texto)  # gente viva fica fora das pistas
        self.assertNotIn("Teresa", "\n".join(ga.pontes(dados, "P0006")))
        self.assertIn("Ninguém", ga.pontes(dados, "Fulano Inexistente")[0])

    def test_leitura_de_manuscrito(self):
        self.d["documents"][0]["transcricao"] = "Bento, filho de Rita\nda [Curió/Cunha?] e de [ilegível]"
        self.valida()
        self.assertEqual(ga.duvidas(ga.ler(self.arq)[0]), ["D0001 | documents/originals/batismo.txt | [Curió/Cunha?] | da [Curió/Cunha?] e de [ilegível]"])
        self.assertEqual(ga.ordem("1, 1890-09-02\n2, 1890-11-30\n3, 1890-10-01"), ["a data volta: 2 (1890-11-30) e depois 3 (1890-10-01). Confira as duas na imagem"])
        self.assertEqual(ga.ordem("7, 1890-12\n1, 1891-01-03\n2, 1891"), [])
        self.assertIn("o número pula", ga.ordem("1, 1890\n3, 1890")[0])
        self.assertEqual(ga.mudancas("filho de Bento Curio em 1890 , na vila", "filho de Bento Curió em 1896, numa vila"), [("Curio", "Curió"), ("1890", "1896")])

    def test_base_valida(self):
        self.assertEqual(self.valida(), ([], []))

    def test_palavras_exatas_batem_com_a_transcricao(self):
        doc, ev = self.d["documents"][0], self.d["evidence"][0]
        doc["transcricao"] = "Rita, filha de\nBento e de Thereza Mello. Padrinhos: os avós."
        casos = [("filha de Bento e de Thereza", True), ("Rita [...] Padrinhos: os avós", True), ("filha de Bento e de Teresa", False), ("Rita [...] Simão", False)]
        for trecho, bate in casos:
            ev["palavras_exatas"] = trecho
            erros, avisos = self.valida()
            self.assertEqual(erros, [])
            self.assertEqual(not any("palavras_exatas" in a for a in avisos), bate, trecho)
        # a leitura automática só serve para quem declarou ter lido nela
        doc["ocr"] = ev["palavras_exatas"] = "filha de Bcnto"
        self.assertEqual(len(self.valida()[1]), 1)
        ev["lido"] = "transcricao_automatica"
        self.assertEqual(self.valida(), ([], []))
        del doc["transcricao"], doc["ocr"]
        self.assertEqual(self.valida(), ([], []))

    def test_campo_desconhecido_faltando_e_fora_do_formato(self):
        self.d["people"][0]["cor"] = "x"
        self.erro("campo desconhecido 'cor'")
        del self.d["people"][0]["cor"], self.d["people"][0]["nome"]
        self.erro("falta 'nome'")
        self.d["people"][0].update(nome="Teresa", nascimento={"data": "10/05/1870"})
        self.erro("fora do formato")

    def test_numero_repetido_e_referencia_quebrada(self):
        self.d["people"].append(dict(self.d["people"][1]))
        self.erro("número repetido")
        self.d["people"].pop()
        self.d["evidence"][0]["fonte"] = "F0099"
        self.erro("F0099 não existe")

    def test_json_quebrado(self):
        self.valida()
        (self.arq / ga.TABELAS["people"]).write_text("{", "utf-8")
        self.assertTrue(any("JSON inválido" in e for e in ga.validar(self.arq)[0]))

    # pessoas e homônimos
    def test_grafia_antiga_e_a_mesma_chave(self):
        self.assertEqual(ga.chave("Thereza de Mello"), ga.chave("Teresa Melo"))
        self.assertNotEqual(ga.chave("Teresa Melo"), ga.chave("Teresa Lima"))

    def test_homonimos_nao_sao_unidos(self):
        self.d["people"].append({"id": "P0005", "nome": "Bento Curió Embuia", "vivo": False, "nascimento": {"data": "1910"}})
        ((a, b, motivo),) = ga.homonimos(self.d)
        self.assertEqual((a["id"], b["id"]), ("P0002", "P0005"))
        self.assertIn("homônimos", motivo)

    def test_ficha_repetida_com_parente_em_comum(self):
        self.d["people"].append({"id": "P0005", "nome": "Thereza Mello Jatobá", "vivo": False})
        self.d["relationships"].append({"id": "R0003", "tipo": "mae", "de": "P0005", "para": "P0003", "nivel": "hipotese", "justificativa": "x"})
        self.assertIn("repetida", ga.homonimos(self.d)[0][2])

    def test_registrar_consulta_o_acervo_antes_de_criar(self):
        self.valida()
        novo = {"nome": "Tereza Mello Jatobá", "vivo": False}
        with self.assertRaisesRegex(SystemExit, "Já existe: P0001"):
            ga.registrar(self.arq, "people", novo)
        self.assertEqual(ga.registrar(self.arq, "people", novo, distinto=True), "P0005")

    def test_pessoa_viva(self):
        self.d["people"][3]["nascimento"] = {"data": "1990"}
        self.erro("pessoa viva com data")
        del self.d["people"][3]["nascimento"]
        self.d["searches"][0]["pessoas"] = ["P0004"]
        self.erro("busca sobre pessoa viva")

    # relações e cronologia
    def test_parentesco_sem_prova_nao_e_fato(self):
        del self.d["relationships"][0]["evidencias"]
        self.erro("fato documentado sem evidência")

    def test_dois_pais_so_como_contradicao(self):
        self.d["relationships"][1].update(nivel="evidencia_indireta")
        self.d["people"].append({"id": "P0005", "nome": "Outro Embuia", "vivo": False})
        r = {"id": "R0003", "tipo": "pai", "de": "P0005", "para": "P0003", "nivel": "inferencia", "justificativa": "x"}
        self.d["relationships"].append(r)
        self.erro("mais de um registro de pai")
        r["nivel"] = "contraditoria"
        self.assertEqual(self.valida()[0], [])

    def test_ciclo(self):
        self.d["people"][0].pop("nascimento"), self.d["people"][0].pop("morte"), self.d["people"][2].pop("nascimento")
        self.d["relationships"].append({"id": "R0003", "tipo": "mae", "de": "P0003", "para": "P0001", "nivel": "inferencia", "justificativa": "x"})
        self.erro("antepassado de si mesmo")

    def test_datas_impossiveis(self):
        self.d["people"][0]["morte"] = {"data": "1860"}
        self.erro("morreu antes de nascer")
        self.d["people"][0]["morte"] = {"data": "1890"}
        self.erro("filho nascido depois da morte")
        self.d["people"][0].update(nascimento={"data": "1890"}, morte={"data": "1940"})
        self.erro("com 5 anos no nascimento do filho")

    # documentos
    def test_original_mudou_sumiu_ou_nao_tem_registro(self):
        p = self.arq / "documents/originals/batismo.txt"
        p.write_bytes(b"mexido")
        self.erro("o original mudou")
        p.rename(p.with_name("outro.txt"))
        erros, avisos = self.valida()
        self.assertTrue(any("não encontrado" in e for e in erros))
        self.assertTrue(any("outro.txt: sem registro" in a for a in avisos))

    def test_arquivo_fora_do_acervo(self):
        self.d["documents"][0]["arquivo"] = "../segredo.txt"
        self.erro("fora do acervo")

    # pesquisas
    def test_busca_precisa_de_termos_e_negativo_pede_controle(self):
        del self.d["searches"][0]["controle"]
        self.assertTrue(any("sem controle" in a for a in self.valida()[1]))
        self.d["searches"][0]["termos"] = [" "]
        self.erro("sem os termos")

    def test_ja_pesquisei_acha_por_grafia_antiga(self):
        self.assertEqual(len(ga.ja_pesquisei(self.d, "Thereza Mello Jatobá", "jornal")), 1)
        self.assertEqual(ga.ja_pesquisei(self.d, "Teresa Melo Jatobá", "cartório"), [])
        self.assertEqual(ga.ja_pesquisei(self.d, "Bento"), [])

    def test_busca_identica_pede_motivo(self):
        self.valida()
        igual = dict(BASE["searches"][0], data="2026-05-01")
        with self.assertRaisesRegex(SystemExit, "Busca idêntica à S0001"):
            ga.registrar(self.arq, "searches", igual)
        igual["observacoes"] = "a coleção ganhou o ano de 1940"
        self.assertEqual(ga.registrar(self.arq, "searches", igual), "S0002")

    def test_reavaliar(self):
        self.assertEqual(ga.reavaliar(self.d), [])
        s = self.d["searches"][0]
        s["colecao_atualizada_em"] = "2025-12-01"  # antes da busca: nada a refazer
        self.assertEqual(ga.reavaliar(self.d), [])
        s["colecao_atualizada_em"] = "2026-03-01"
        self.assertIn("coleção foi atualizada", ga.reavaliar(self.d)[0][1][0])
        del s["colecao_atualizada_em"]
        s["rever_em"] = "2026-06-01"
        self.assertEqual(ga.reavaliar(self.d, "2026-05-31"), [])
        self.assertEqual(len(ga.reavaliar(self.d, "2026-06-01")), 1)
        del s["rever_em"]
        self.d["people"][0]["variantes"].append("Teresa Jatobá do Rio")
        self.assertIn("Teresa Jatobá do Rio", ga.reavaliar(self.d)[0][1][0])

    def test_falha_sai_da_fila_quando_refeita(self):
        falha = {**self.d["searches"][0], "id": "S0002", "termos": ["Bento Jatobá"], "resultado": "falhou"}
        self.d["searches"].append(falha)
        self.assertIn("falhou", ga.reavaliar(self.d)[0][1][0])
        self.d["searches"].append({**falha, "id": "S0003", "resultado": "negativo"})
        self.assertEqual(ga.reavaliar(self.d), [])

    # rastreabilidade
    def test_capitulo_precisa_citar_evidencia_que_existe(self):
        self.valida()
        c = self.arq / "family-book/chapters/01.md"
        c.write_text("Teresa nasceu no sítio.", "utf-8")
        self.assertTrue(any("sem nenhuma evidência" in e for e in ga.validar(self.arq)[0]))
        c.write_text("Rita é filha de Teresa [E0001]. Morava longe [E0077].", "utf-8")
        self.assertEqual([e for e in ga.validar(self.arq)[0]], ["family-book/chapters/01.md: cita E0077, que não existe"])

    def test_indices_e_backup(self):
        self.valida()
        for pasta in ("indexes", "backups"):  # arquivo antigo ou clonado pode não ter as pastas
            for p in (self.arq / pasta).iterdir():
                p.unlink()
            (self.arq / pasta).rmdir()
        ga.indices(self.arq)
        self.assertIn("Rita Jatobá Curió", (self.arq / "indexes/pessoas.md").read_text("utf-8"))
        import tarfile
        with tarfile.open(ga.backup(self.arq)) as t:
            nomes = t.getnames()
        self.assertIn("familia/documents/originals/batismo.txt", nomes)
        self.assertFalse(any("backups" in n for n in nomes))

    def test_arvore_marca_a_prova_e_esconde_data_de_vivo(self):
        g = lambda i, nome, **k: {"id": i, "nome": nome, "vivo": False, **k}
        r = lambda tipo, de, para, nivel: {"tipo": tipo, "de": de, "para": para, "nivel": nivel}
        d = {"people": [g("P1", "Rita Jatobá", ramo="rita:1", vivo=True, nascimento={"data": "1950-01-02"}),
                        g("P2", 'Teresa "Tetê" Mello', nascimento={"data": "~1870"}, morte={"data": "1930-05-10"}), g("P3", "Bento Curió")],
             "relationships": [r("mae", "P2", "P1", "nao_confirmada"), r("pai", "P3", "P1", "fato_documentado"), r("pai", "P1", "P3", "contraditoria")]}
        t = "\n".join(ga.arvore(d))
        self.assertIn("P1 --> P3", t)
        self.assertIn("P1 -.-> P2", t)
        self.assertIn("⚪ Teresa \"Tetê\" Mello, n. cerca de 1870, m. 10/05/1930", t)
        self.assertNotIn("1950", t)
        self.assertIn("Ninguém tem ramo", ga.arvore({"people": [], "relationships": []})[0])

    # separação público e privado
    def test_iniciar_recusa_dentro_do_publico_e_pasta_cheia(self):
        with self.assertRaisesRegex(SystemExit, "dentro do projeto público"):
            ga.iniciar(RAIZ / "familia")
        with self.assertRaisesRegex(SystemExit, "não está vazia"):
            ga.iniciar(self.arq)

    def test_privacidade_ve_disco_e_historico(self):
        self.valida()
        repo = self.tmp / "repo"
        repo.mkdir()
        git = lambda *a: subprocess.run(["git", "-C", str(repo), "-c", "user.name=teste", "-c", "user.email=teste@exemplo.org", *a], check=True, capture_output=True)
        git("init")
        (repo / "a.md").write_text("Sobre Thereza Mello Jatoba.", "utf-8")
        self.assertEqual(ga.privacidade(repo, self.arq), ["a.md: dado do arquivo privado (P0001)"])
        git("add", "."), git("commit", "-m", "um")
        (repo / "a.md").write_text("limpo", "utf-8")
        self.assertEqual(ga.privacidade(repo, self.arq), ["histórico:a.md: dado do arquivo privado (P0001)"])
        (repo / "b.md").write_text("CPF 123.456.789" + "-09", "utf-8")
        self.assertIn("b.md: CPF", ga.privacidade(repo))
        # imagem só passa se o conteúdo exato estiver registrado no exemplo; cópia renomeada do arquivo privado nunca passa
        foto, lista = repo / "tests/example-archive/foto.jpg", repo / "tests/example-archive/documents/documents.jsonl"
        lista.parent.mkdir(parents=True)
        foto.write_bytes(b"imagem inventada")
        self.assertTrue([x for x in ga.privacidade(repo) if "foto.jpg" in x])
        lista.write_text(json.dumps({"sha256": ga.sha(foto)}), "utf-8")
        self.assertFalse([x for x in ga.privacidade(repo) if "foto.jpg" in x])
        foto.write_bytes(b"outra")
        self.assertTrue([x for x in ga.privacidade(repo) if "foto.jpg" in x])
        doc = ga.ler(self.arq)[0]["documents"][0]
        foto.write_bytes((self.arq / doc["arquivo"]).read_bytes())
        self.assertTrue([x for x in ga.privacidade(repo, self.arq) if "foto.jpg: cópia de um documento" in x])

    def test_grafia_tentada_em_outra_busca_nao_volta_para_a_fila(self):
        self.d["people"][0]["variantes"].append("Tereza Jatobá")
        self.assertIn("Tereza Jatobá", str(ga.reavaliar(self.d)))
        self.d["searches"].append({**self.d["searches"][0], "id": "S0002", "termos": ["Tereza Jatobá", "Thereza Mello Jatobá"]})
        self.assertNotIn("Tereza Jatobá", str(ga.reavaliar(self.d)))

    def test_tela_de_resultado_nao_vale_como_documento(self):
        self.d["documents"][0]["classe"] = "captura_de_tela"
        self.erro("tela de resultado")

    def test_registro_da_automacao_precisa_existir(self):
        self.d["searches"][0]["execucao"] = "research-log/runs/x/execucao.json"
        self.erro("registro da automação")


class Publico(unittest.TestCase):
    """O próprio repositório: sem dado de família, com links e agentes inteiros."""

    def test_sem_dado_privado(self):
        self.assertEqual(ga.privacidade(RAIZ), [])

    def test_exemplo_valida(self):
        self.assertEqual(ga.validar(RAIZ / "tests/example-archive"), ([], []))

    def test_links_dos_guias(self):
        for md in RAIZ.rglob("*.md"):
            for alvo in re.findall(r"\]\((?!https?:|mailto:|#)([^)#]+)", md.read_text("utf-8")):
                self.assertTrue((md.parent / alvo).exists(), f"{md.relative_to(RAIZ)} aponta para {alvo}")

    def test_agentes_e_skills_tem_cabecalho(self):
        arqs = [*RAIZ.glob("agents/*.md"), *RAIZ.glob("skills/*/SKILL.md")]
        self.assertEqual(len(list(RAIZ.glob("agents/*.md"))), 8)
        for a in arqs:
            self.assertRegex(a.read_text("utf-8"), r"\A---\nname: [\w-]+\ndescription: .+\n", a.name)

    def test_catalogo_completo(self):
        esq = json.loads((RAIZ / "schemas/catalog.json").read_text("utf-8"))
        linhas = [json.loads(l) for l in (RAIZ / "sources/catalog.jsonl").read_text("utf-8").splitlines()]
        for f in linhas:
            self.assertEqual(ga.confere_campos(f, esq, f.get("name", "?")), [])
            if f["status"].startswith("verificada"):
                self.assertIn("last_verified", f, f["name"])
        self.assertEqual({c for f in linhas for c in f["source_type"]}, set(esq["properties"]["source_type"]["items"]["enum"]))
        for campo in ("name", "source_id"):
            self.assertEqual(len({f[campo] for f in linhas}), len(linhas))


if __name__ == "__main__":
    unittest.main()
