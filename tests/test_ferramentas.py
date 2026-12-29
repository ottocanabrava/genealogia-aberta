"""Do Genealogia Brasil (jotage0410 e colaboradores), licença MIT. Só os testes dos programas trazidos."""
import re
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
import buscar_texto  # noqa: E402
import grafias  # noqa: E402
import indice_apeb  # noqa: E402
import matricula  # noqa: E402
import pdf_texto  # noqa: E402
import processo  # noqa: E402


class Grafias(unittest.TestCase):
    def test_trocas_conhecidas(self):
        for nome, espera in [("Menezes", "meneses"), ("Moraes", "morais"), ("Sylva", "silva"), ("Philippe", "filippe"), ("Assunção", "asuncao")]:
            self.assertIn(espera, grafias.variantes(nome), nome)

    def test_regex_pega_o_nome_e_as_variantes(self):
        for nome in ("Menezes", "Baptista", "Jatobá", "Araújo", "Conceição"):
            rx = re.compile(grafias.expressao(nome))
            self.assertTrue(rx.fullmatch(buscar_texto.limpar(nome)), nome)
            for v in grafias.variantes(nome, duas=True):
                self.assertTrue(rx.fullmatch(v), f"{nome}: {v}")

    def test_nao_dobra_a_primeira_letra(self):
        self.assertFalse([v for v in grafias.variantes("Menezes") if v.startswith("mm")])


class Busca(unittest.TestCase):
    def procura(self, texto, nome, com_grafias=False):
        p = grafias.expressao(nome) if com_grafias else re.escape(buscar_texto.limpar(nome))
        return buscar_texto.procurar(texto, {nome: re.compile(r"(?<!\w)" + p + r"(?!\w)")})[nome]

    def test_acento_pagina_e_quebra(self):
        texto = "nada aqui\fo tenente Bento JATOBÁ casou\fe Bento Jato-\nba morreu"
        self.assertEqual([n for n, _ in self.procura(texto, "Jatobá")], [2, 3])

    def test_letras_separadas(self):
        self.assertEqual(len(self.procura("J O R N A L  D E  C U R I O", "Curió")), 1)

    def test_grafia_antiga(self):
        self.assertFalse(self.procura("Rita de Menezes", "Meneses"))
        self.assertTrue(self.procura("Rita de Menezes", "Meneses", True))

    def test_paginas_marcadas(self):
        self.assertEqual(buscar_texto.paginas("=== p7\nabc\n=== p8\ndef")[1][0], 8)


class Certidao(unittest.TestCase):
    def test_le(self):
        r = matricula.ler("000000 01 55 1935 1 00012 034 0000567 00")
        self.assertEqual((r["ano do registro"], r["livro"], r["folha"], r["termo"]), ("1935", "12", "34", "567"))

    def test_recusa(self):
        for ruim in ("123", "0" * 32, "000000 01 55 1935 9 00012 034 0000567 00"):
            with self.assertRaises(ValueError):
                matricula.ler(ruim)


class Novidades(unittest.TestCase):
    def test_digito_da_matricula(self):
        base = "000000 01 55 1935 1 00012 034 0000567"
        dv = matricula.digito(base)
        self.assertTrue(matricula.conferir(base + dv)[0])
        errado = f"{(int(dv) + 1) % 100:02d}"
        self.assertIn("não bate", matricula.ler(base + errado)["dígito verificador"])

    def test_processo_recusa_campo_fora_da_faixa(self):
        with self.assertRaises(ValueError):
            processo.montar(3741, 2019, 0, 0, 0)

    def test_regex_sem_acento_mantem_os_escapes(self):
        self.assertEqual(buscar_texto.limpar_regex(r"Curió\S+"), r"curio\S+")

    def test_marca_o_numero_real_da_pagina(self):
        with tempfile.TemporaryDirectory() as d:
            saida = Path(d) / "t.txt"
            saida.write_text("um\fdois\f", "utf-8")
            pdf_texto.marcar_paginas(saida, 10)
            self.assertEqual([n for n, _ in buscar_texto.paginas(saida.read_text("utf-8"))], [10, 11])


class Processo(unittest.TestCase):
    def test_numero_publico_do_cnj(self):  # processo do próprio CNJ, citado em notícia
        self.assertEqual(processo.montar(3741, 2019, 2, 0, 0), "0003741-14.2019.2.00.0000")
        self.assertTrue(processo.conferir("0003741-14.2019.2.00.0000")[0])
        self.assertFalse(processo.conferir("0003741-15.2019.2.00.0000")[0])


class Indice(unittest.TestCase):
    PAGINA = "1 TRIBUNAL DA RELACAO INVENTARIO 5 10 20\n1850 BENTO JATOBA RITA CURIO\nVILA INVENTADA 30 1\n2 TRIBUNAL DA RELACAO INVENTARIO 5 11 21\n1860 SIMAO IMBUIA VILA INVENTADA 12 4"

    def test_uma_linha_por_processo(self):
        for texto in ("=== p1\n" + self.PAGINA, self.PAGINA):
            r = indice_apeb.montar(texto)
            self.assertEqual(len(r), 2)
            self.assertIn("RITA CURIO VILA INVENTADA", r[0][1])


if __name__ == "__main__":
    unittest.main()
