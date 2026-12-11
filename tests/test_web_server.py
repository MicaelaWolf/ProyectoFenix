import json
import threading
import unittest
from functools import partial
from http.server import ThreadingHTTPServer
from urllib import error, request
from unittest.mock import patch

from app.http_client import WebhookError
from app.web_server import FenixRequestHandler


class WebServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        config = {"webhook_url": "https://example.test/webhook"}
        handler = partial(
            FenixRequestHandler,
            config=config,
            documentation="Base de conocimientos de prueba",
        )
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.thread.join()
        cls.server.server_close()

    def test_serves_web_page(self):
        with request.urlopen(f"{self.base_url}/") as response:
            page = response.read().decode("utf-8")

        self.assertIn('id="formulario-consulta"', page)

    def test_forwards_question_and_returns_processor_response(self):
        processor_response = {
            "id": "web-test",
            "category": "cursos",
            "status": "resolved",
            "answer": "Hay tres cursos.",
            "reason": None,
            "sources": ["cursos"]
        }
        payload = json.dumps({"question": "¿Qué cursos ofrecen?"}).encode("utf-8")
        http_request = request.Request(
            f"{self.base_url}/api/ask",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        with patch("app.web_server.process_query", return_value=processor_response) as process:
            with request.urlopen(http_request) as response:
                body = json.loads(response.read().decode("utf-8"))

        self.assertEqual(body, processor_response)
        args = process.call_args.args
        self.assertEqual(args[0]["question"], "¿Qué cursos ofrecen?")
        self.assertTrue(args[0]["id"].startswith("web-"))
        self.assertEqual(args[1], "https://example.test/webhook")
        self.assertEqual(args[2], "Base de conocimientos de prueba")

    def test_rejects_empty_question_without_calling_processor(self):
        payload = json.dumps({"question": "  "}).encode("utf-8")
        http_request = request.Request(
            f"{self.base_url}/api/ask",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        with patch("app.web_server.process_query") as process:
            with self.assertRaises(error.HTTPError) as raised:
                request.urlopen(http_request)

        self.assertEqual(raised.exception.code, 400)
        self.assertFalse(process.called)

    def test_returns_gateway_error_when_processor_fails(self):
        payload = json.dumps({"question": "¿Qué cursos ofrecen?"}).encode("utf-8")
        http_request = request.Request(
            f"{self.base_url}/api/ask",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        with patch(
            "app.web_server.process_query",
            side_effect=WebhookError("El Webhook devolvió HTTP 503"),
        ):
            with self.assertRaises(error.HTTPError) as raised:
                request.urlopen(http_request)

        self.assertEqual(raised.exception.code, 502)
        body = json.loads(raised.exception.read().decode("utf-8"))
        self.assertIn("respuesta válida", body["error"])
        self.assertIn("HTTP 503", body["detail"])


if __name__ == "__main__":
    unittest.main()
