import unittest

from cnpj import calcular_dv, formatar, limpar, valido


class TestCnpj(unittest.TestCase):
    def test_numerico(self):
        self.assertTrue(valido("00.000.000/0001-91"))
        self.assertFalse(valido("00.000.000/0001-92"))

    def test_alfanumerico(self):
        # Exemplo publicado pela Receita Federal.
        self.assertEqual(calcular_dv("12ABC34501DE"), "35")
        self.assertTrue(valido("12.abc.345/01de-35"))

    def test_recusa(self):
        for ruim in ("", "123", "00000000000000", "12ABC34501DEAB"):
            self.assertFalse(valido(ruim))

    def test_formatar(self):
        self.assertEqual(formatar(limpar("12abc34501de35")), "12.ABC.345/01DE-35")


if __name__ == "__main__":
    unittest.main()
