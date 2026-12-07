import unittest

from ejemplos.suma import suma


class SumaTests(unittest.TestCase):
    def test_positivos(self):
        self.assertEqual(suma(2, 3), 5)

    def test_negativos(self):
        self.assertEqual(suma(-4, 1), -3)

    def test_cero(self):
        self.assertEqual(suma(0, 0), 0)


if __name__ == "__main__":
    unittest.main()
