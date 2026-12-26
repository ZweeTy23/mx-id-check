import unittest

from mxid import validate_curp, validate_rfc


class RfcTests(unittest.TestCase):
    def test_fisica_valida(self):
        r = validate_rfc("GODE561231GR8")
        self.assertTrue(r["valid"])
        self.assertEqual(r["type"], "fisica")

    def test_minusculas_y_espacios(self):
        self.assertTrue(validate_rfc("  gode561231gr8 ")["valid"])

    def test_digito_malo(self):
        r = validate_rfc("GODE561231GR9")
        self.assertFalse(r["valid"])
        self.assertIn("digito verificador incorrecto", r["errors"])

    def test_fecha_invalida(self):
        self.assertIn("fecha invalida", validate_rfc("GODE561331GR8")["errors"])

    def test_generico(self):
        self.assertEqual(validate_rfc("XAXX010101000")["type"], "generico")

    def test_moral_formato(self):
        self.assertEqual(validate_rfc("ABC010101AB1")["type"], "moral")

    def test_formato_invalido(self):
        self.assertFalse(validate_rfc("123")["valid"])
        self.assertFalse(validate_rfc("")["valid"])
        self.assertFalse(validate_rfc(None)["valid"])


class CurpTests(unittest.TestCase):
    def test_valida(self):
        self.assertTrue(validate_curp("HEGG560427MVZRRL04")["valid"])

    def test_digito_malo(self):
        r = validate_curp("HEGG560427MVZRRL05")
        self.assertIn("digito verificador incorrecto", r["errors"])

    def test_estado_invalido(self):
        self.assertFalse(validate_curp("HEGG560427MXXRRL04")["valid"])

    def test_fecha_invalida(self):
        self.assertIn("fecha de nacimiento invalida", validate_curp("HEGG560230MVZRRL04")["errors"])

    def test_formato(self):
        self.assertFalse(validate_curp("ABC")["valid"])


if __name__ == "__main__":
    unittest.main()
