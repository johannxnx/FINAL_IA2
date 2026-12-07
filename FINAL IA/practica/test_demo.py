"""Pruebas del cliente y del contrato de código; no requieren Ollama."""

import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError, URLError

import demo


def respuesta_http(datos):
    respuesta = MagicMock()
    respuesta.__enter__.return_value = respuesta
    respuesta.read.return_value = json.dumps(datos).encode("utf-8")
    return respuesta


class ClienteTests(unittest.TestCase):
    def setUp(self):
        self.cliente = demo.OllamaLocal()
        self.cliente.opener = MagicMock()

    def test_solicitud_solo_modelo_local_sin_stream(self):
        self.cliente.opener.open.return_value = respuesta_http(
            {"model": demo.MODELO, "done": True, "response": "Hola"}
        )
        self.cliente.generar("Saluda")
        peticion = self.cliente.opener.open.call_args.args[0]
        self.assertEqual(peticion.full_url, "http://127.0.0.1:11434/api/generate")
        cuerpo = json.loads(peticion.data)
        self.assertEqual(cuerpo["model"], "qwen3:4b-instruct")
        self.assertIs(cuerpo["stream"], False)
        self.assertNotIn("think", cuerpo)
        self.assertEqual(cuerpo["options"]["num_predict"], 256)

    def test_contrato_json_instruct_omite_thinking_y_limita_salida(self):
        self.cliente.opener.open.return_value = respuesta_http(
            {"model": demo.MODELO, "done": True, "response": '{"codigo":"..."}'}
        )
        self.cliente.generar("Devuelve JSON", {"type": "object"})
        cuerpo = json.loads(self.cliente.opener.open.call_args.args[0].data)
        self.assertNotIn("think", cuerpo)
        self.assertEqual(cuerpo["options"]["num_predict"], 256)

    def test_rechaza_respuesta_truncada_por_tokens(self):
        self.cliente.opener.open.return_value = respuesta_http(
            {"model": demo.MODELO, "done": True, "done_reason": "length", "response": "Parcial"}
        )
        with self.assertRaisesRegex(demo.ErrorDemo, "truncada"):
            self.cliente.generar("Hola")

    def test_rechaza_otra_familia_o_modelo(self):
        for modelo in ["llama3.3", "gpt-oss:20b", "qwen3:8b", "qwen3:4b-instruct-cloud"]:
            with self.subTest(modelo=modelo), self.assertRaises(demo.ErrorDemo):
                demo.OllamaLocal(modelo)

    def test_rechaza_ruta_externa(self):
        with self.assertRaises(demo.ErrorDemo):
            self.cliente.solicitar("https://ejemplo.com/api/generate")
        self.cliente.opener.open.assert_not_called()

    def test_http_404_explica_error(self):
        self.cliente.opener.open.side_effect = HTTPError(
            demo.HOST, 404, "Not Found", {}, io.BytesIO(b'{"error":"model not found"}')
        )
        with self.assertRaisesRegex(demo.ErrorDemo, "HTTP 404"):
            self.cliente.generar("Hola")

    def test_servidor_apagado_explica_comando(self):
        self.cliente.opener.open.side_effect = URLError("Connection refused")
        with self.assertRaisesRegex(demo.ErrorDemo, "ollama serve"):
            self.cliente.diagnostico()

    def test_rechaza_respuesta_incompleta_y_modelo_diferente(self):
        for datos in [
            {"model": demo.MODELO, "done": False, "response": "Parcial"},
            {"model": "otro", "done": True, "response": "Hola"},
            {"model": demo.MODELO, "done": True, "response": ""},
        ]:
            with self.subTest(datos=datos):
                self.cliente.opener.open.return_value = respuesta_http(datos)
                with self.assertRaises(demo.ErrorDemo):
                    self.cliente.generar("Hola")

    def test_modelo_instalado_no_se_confunde_con_nombre_similar(self):
        self.cliente.opener.open.side_effect = [
            respuesta_http({"version": "test"}),
            respuesta_http({"models": [{"name": "qwen3:8b"}]}),
        ]
        self.assertFalse(self.cliente.diagnostico()["modelo_instalado"])

    def test_no_sigue_redireccion_a_nube(self):
        with self.assertRaises(demo.ErrorDemo):
            demo.SinRedireccion().redirect_request(None, None, 302, "", {}, "https://ejemplo.com")


class CodigoTests(unittest.TestCase):
    def test_suma_y_casos(self):
        resultado = demo.verificar_suma(json.dumps({"codigo": "def suma(a, b):\n    return a + b\n"}))
        self.assertTrue(resultado["correcto"])
        self.assertEqual(len(resultado["casos"]), 3)

    def test_rechaza_resta_imports_llamadas_y_otras_instrucciones(self):
        codigos = [
            "def suma(a, b):\n    return a - b",
            "import os\ndef suma(a, b):\n    return a + b",
            "def suma(a, b):\n    return eval('a+b')",
            "def suma(a, b):\n    print('hola')\n    return a + b",
            "@decorador\ndef suma(a, b):\n    return a + b",
            "def suma(a, b=open('archivo')):\n    return a + b",
        ]
        for codigo in codigos:
            with self.subTest(codigo=codigo), self.assertRaises(demo.ErrorDemo):
                demo.verificar_suma(json.dumps({"codigo": codigo}))

    def test_rechaza_json_fuera_de_contrato(self):
        for texto in ["no es json", "[]", '{"codigo": 42}', '{"codigo":"x","extra":true}']:
            with self.subTest(texto=texto), self.assertRaises(demo.ErrorDemo):
                demo.verificar_suma(texto)


class EvidenciaTests(unittest.TestCase):
    def test_ruta_segura_y_no_sobrescribe(self):
        with tempfile.TemporaryDirectory() as carpeta:
            with patch.object(demo, "EVIDENCIAS", Path(carpeta) / "evidencias"):
                with self.assertRaises(demo.ErrorDemo):
                    demo.guardar_evidencia("../fuera.json", {})
                with self.assertRaises(demo.ErrorDemo):
                    demo.guardar_evidencia("nota.txt", {})
                ruta = demo.guardar_evidencia("ejecucion.json", {"estado": "real"})
                self.assertEqual(json.loads(ruta.read_text("utf-8"))["estado"], "real")
                with self.assertRaises(demo.ErrorDemo):
                    demo.guardar_evidencia("ejecucion.json", {"estado": "reemplazo"})


if __name__ == "__main__":
    unittest.main()
