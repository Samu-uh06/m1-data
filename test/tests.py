tests.py — Pruebas unitarias básicas.
"""

import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import service
import validate


class TestValidaciones(unittest.TestCase):

    def test_email_invalido(self):
        with self.assertRaises(ValueError):
            validate.validar_email("no-es-un-email")

    def test_edad_fuera_de_rango(self):
        with self.assertRaises(ValueError):
            validate.validar_edad("200")

    def test_id_normalizado_mayusculas(self):
        resultado = validate.validar_id("u01")
        self.assertEqual(resultado, "U01")


class TestServicio(unittest.TestCase):

    def setUp(self):
        """Limpia el estado en memoria antes de cada test."""
        service._registros.clear()
        service._ids_usados.clear()

    def test_crear_y_listar(self):
        service.crear_registro(id="T01", nombre="Test User", email="t@mail.com", edad="30")
        registros = service.listar_registros()
        self.assertEqual(len(registros), 1)
        self.assertEqual(registros[0]["id"], "T01")

    def test_id_duplicado_lanza_error(self):
        service.crear_registro(id="T01", nombre="Test User", email="t@mail.com", edad="30")
        with self.assertRaises(ValueError):
            service.crear_registro(id="T01", nombre="Otro", email="otro@mail.com", edad="25")

    def test_eliminar_registro(self):
        service.crear_registro(id="T02", nombre="Para Borrar", email="borrar@mail.com", edad="20")
        service.eliminar_registro("T02")
        self.assertIsNone(service.obtener_registro("T02"))


if __name__ == "__main__":
    unittest.main(verbosity=2)