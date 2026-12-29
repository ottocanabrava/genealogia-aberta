"""Catálogo: busca, cadastro sem repetição e revisita."""
import datetime
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import fontes  # noqa: E402
import ga  # noqa: E402


class Fontes(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.cat = Path(t.name) / "c.jsonl"
        modelo = fontes.carregar()[0]
        def f(n, **k):
            return {**{c: v for c, v in modelo.items() if c not in ("search_url", "last_checked", "last_verified")}, "source_id": f"PUB{n:04}", "status": "nao_verificada", "country": ["Brasil"], "state": [], "municipality": [], "record_types": ["obito"], "official_url": f"https://exemplo{n}.invalid/", **k}
        self.f = f
        self.todas = [f(1, name="Nacional"), f(2, name="Do estado", state=["SP"]), f(3, name="Da cidade", state=["SP"], municipality=["São Vicente"], service="pedido"),
                      f(4, name="Outro estado", state=["BA"]), f(5, name="Portugal", country=["Portugal"])]
        fontes.salvar(self.todas, self.cat)

    def nomes(self, **k):
        return [x["name"] for x in fontes.buscar(self.todas, **k)]

    def test_do_lugar_mais_perto_para_o_mais_geral(self):
        self.assertEqual(self.nomes(uf="SP", municipio="sao vicente"), ["Da cidade", "Do estado", "Nacional"])
        self.assertEqual(self.nomes(uf="BA"), ["Outro estado", "Nacional"])
        self.assertEqual(self.nomes(servico="pedido"), ["Da cidade"])
        self.assertEqual(self.nomes(tipo="batismo"), [])

    def test_cadastrar_da_numero_e_recusa_repetida(self):
        nova = {k: v for k, v in self.f(9, name="Nova").items() if k != "source_id"}
        self.assertEqual(fontes.cadastrar(nova, self.cat), "PUB0006")
        for repetida in ({**nova, "official_url": "https://outro.invalid"}, {**nova, "name": "Com outro nome", "official_url": "http://www.exemplo9.invalid"}):
            with self.assertRaisesRegex(SystemExit, "Já existe: PUB0006"):
                fontes.cadastrar(repetida, self.cat)
        with self.assertRaisesRegex(SystemExit, "last_verified"):
            fontes.cadastrar({**nova, "name": "Z", "official_url": "https://z.invalid", "status": "verificada_funcional"}, self.cat)
        with self.assertRaises(SystemExit):
            fontes.cadastrar({**nova, "name": "Y", "official_url": "https://y.invalid", "service": "talvez"}, self.cat)

    def test_revisar_so_o_que_venceu_e_nao_muda_a_situacao(self):
        self.todas[0]["last_checked"] = "2026-12-01"
        hoje, vistos = datetime.date(2026, 12, 27), []
        def teste(u):
            vistos.append(u)
            return "abriu" if "2" in u else "respondeu erro 404"
        mudou = fontes.revisar(self.todas, 90, hoje, teste, 0)
        self.assertEqual((len(vistos), [f["name"] for f, _ in mudou]), (4, ["Da cidade", "Outro estado", "Portugal"]))
        self.assertEqual({f["status"] for f in self.todas}, {"nao_verificada"})
        self.assertEqual(fontes.revisar(self.todas, 90, hoje, teste, 0), [])

    def test_aproveitar_sugere_so_mortos_do_lugar(self):
        dados = {"people": [{"id": "P0001", "vivo": False, "morte": {"lugar": "São Vicente, SP"}}, {"id": "P0002", "vivo": True, "morte": {"lugar": "São Vicente, SP"}}, {"id": "P0003", "vivo": False}],
                 "searches": [{"id": "S0001", "pessoas": ["P0001"], "onde": "Da cidade"}]}
        self.assertEqual([(p["id"], s) for p, s in fontes.aproveitar(self.todas[2], dados)], [("P0001", ["S0001"])])

    def test_estado_nao_e_cidade(self):
        self.assertEqual(fontes.cidades("Santos, São Paulo, Brasil"), ["santos"])
        self.assertEqual(fontes.cidades("São Paulo, Brasil"), [])
        self.assertEqual(fontes.cidades("São Paulo, São Paulo, Brasil"), ["sao paulo"])
        self.assertEqual(fontes.cidades("Vila Inventada"), ["vila inventada"])

    def test_cartorios_oficiais(self):
        santos = fontes.cartorios("santos", "SP")
        self.assertEqual({c["cns"] for c in santos}, {"123018", "122671"})
        linhas = fontes.CARTORIOS.read_text("utf-8")
        self.assertNotIn("@", linhas)
        self.assertNotRegex(linhas, r"\(\d{2}\) ?\d{4}")

    def test_fonte_ainda_sem_categoria_entra_na_lista(self):
        texto = fontes.paginas([*self.todas, self.f(9, name="Sem tipo", source_type=[])])
        self.assertIn("Sem tipo", texto.split("## A classificar")[1])
        self.assertNotIn("## A classificar", fontes.paginas(self.todas))

    def test_paginas_em_dia_e_ligacoes_dos_dois_lados(self):
        f = fontes.carregar()
        self.assertEqual((ga.RAIZ / "sources/README.md").read_text("utf-8"), fontes.paginas(f), "rode fontes.py paginas")
        por = {x["source_id"]: x for x in f}
        for x in f:
            for o in x.get("related", []):
                self.assertIn(x["source_id"], por[o].get("related", []))


if __name__ == "__main__":
    unittest.main()
