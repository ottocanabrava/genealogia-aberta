"""Testes da importação, com família inventada."""
import datetime
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import ga  # noqa: E402
import gedcom  # noqa: E402

GED = """0 HEAD
1 CHAR UTF-8
0 @I1@ INDI
1 NAME Simão /Jatobá/
2 NICK Carapina
1 NAME Simam /Jatoba/
1 SEX M
1 FAMS @F1@
0 @I2@ INDI
1 NAME Ana /Cedro/
1 SEX F
0 @I3@ INDI
1 NAME Bento /Jatobá/
1 SEX M
1 BIRT
2 DATE ABT 12 MAR 1870
2 PLAC Vila Inventada
1 DEAT Y
0 @I4@ INDI
1 NAME Nina /Jatobá/
1 SEX F
1 BIRT
2 DATE 2001
2 PLAC Vila Inventada
1 OCCU professora
0 @F1@ FAM
1 HUSB @I1@
1 WIFE @I2@
1 CHIL @I3@
1 MARR
2 DATE BET 1868 AND 1869
0 TRLR
"""


class Importacao(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.arq = Path(t.name) / "familia"
        ga.iniciar(self.arq)
        self.ged = Path(t.name) / "arvore.ged"
        self.ged.write_text(GED, "utf-8")

    def test_importa_e_valida(self):
        novos = gedcom.importar(self.arq, self.ged, datetime.date(2026, 1, 1))
        erros, _ = ga.validar(self.arq)
        self.assertEqual(erros, [])
        simao, ana, bento, nina = novos["people"]
        self.assertEqual((simao["nome"], simao["variantes"], simao["apelidos"]), ("Simão Jatobá", ["Simam Jatoba"], ["Carapina"]))
        self.assertFalse(simao["vivo"] or ana["vivo"])  # sem data, mas com filho nascido há mais de 110 anos
        self.assertEqual(bento["nascimento"], {"data": "~1870-03-12", "lugar": "Vila Inventada"})
        self.assertEqual(set(nina), {"id", "nome", "sexo", "vivo", "ids"})  # viva: sem data, lugar nem ofício
        self.assertEqual({r["nivel"] for r in novos["relationships"]}, {"nao_confirmada"})
        self.assertEqual(sorted(r["tipo"] for r in novos["relationships"]), ["conjuge", "mae", "pai"])
        self.assertEqual(novos["events"][0]["data"], "~1868")
        self.assertEqual((self.arq / "documents/originals/arvore.ged").read_bytes(), self.ged.read_bytes())

    def test_recusa_arquivo_com_gente_e_o_que_nao_e_gedcom(self):
        ruim = self.ged.with_name("ruim.ged")
        ruim.write_text("nada disso", "utf-8")
        with self.assertRaises(SystemExit):
            gedcom.importar(self.arq, ruim)
        gedcom.importar(self.arq, self.ged)
        with self.assertRaises(SystemExit):
            gedcom.importar(self.arq, self.ged)


if __name__ == "__main__":
    unittest.main()
