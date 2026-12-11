import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.http_client import WebhookError
from app.processor import process_all_queries, process_query


class ProcessQueryTests(unittest.TestCase):
    def test_sends_workflow_payload_and_validates_response(self):
        response = {
            "id": "consulta_001",
            "category": "cursos",
            "status": "resolved",
            "answer": "Programación Inicial dura ocho semanas.",
            "reason": None,
            "sources": ["cursos"]
        }
        query = {"id": "consulta_001", "question": "¿Cuánto dura?"}
        documentation = "# Base de conocimientos"

        with patch("app.processor.call_n8n", return_value=response) as call_n8n:
            result = process_query(query, "https://example.test/webhook", documentation)

        call_n8n.assert_called_once_with(
            "https://example.test/webhook",
            {
                "id": "consulta_001",
                "consulta": "¿Cuánto dura?",
                "documentacion": documentation
            }
        )
        self.assertEqual(result, response)

    def test_records_webhook_failure_for_later_retry(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            inbox = root / "inbox"
            inbox.mkdir()
            (inbox / "consulta_001.txt").write_text("¿Cuánto dura?", encoding="utf-8")
            knowledge_file = root / "knowledge_base.md"
            knowledge_file.write_text("Documentación de prueba", encoding="utf-8")
            state_file = root / "state.json"
            state_file.write_text(
                json.dumps({
                    "consulta_001": {
                        "id": "consulta_001",
                        "status": "error",
                        "reason": "Fallo anterior"
                    }
                }),
                encoding="utf-8"
            )

            config = {
                "inbox_dir": str(inbox),
                "state_file": str(state_file),
                "knowledge_file": str(knowledge_file),
                "webhook_url": "https://example.test/webhook"
            }

            with patch(
                "app.processor.call_n8n",
                side_effect=WebhookError("El Webhook devolvió HTTP 503")
            ) as call_n8n:
                process_all_queries(config)

            state = json.loads(state_file.read_text(encoding="utf-8"))

        call_n8n.assert_called_once()
        self.assertEqual(state["consulta_001"]["status"], "error")
        self.assertIn("HTTP 503", state["consulta_001"]["reason"])

    def test_rejects_malformed_response_field_types(self):
        response = {
            "id": "consulta_001",
            "category": [],
            "status": "resolved",
            "answer": "Respuesta",
            "reason": None,
            "sources": ["cursos"]
        }

        with patch("app.processor.call_n8n", return_value=response):
            with self.assertRaisesRegex(ValueError, "categoría"):
                process_query(
                    {"id": "consulta_001", "question": "Pregunta"},
                    "https://example.test/webhook",
                    "Documentación"
                )

        response["category"] = "cursos"
        response["sources"] = [{}]

        with patch("app.processor.call_n8n", return_value=response):
            with self.assertRaisesRegex(ValueError, "sources solo puede"):
                process_query(
                    {"id": "consulta_001", "question": "Pregunta"},
                    "https://example.test/webhook",
                    "Documentación"
                )

    def test_derives_unconfirmed_future_availability(self):
        cases = [
            (
                "consulta_009",
                "Tengo 17 años. ¿Puedo inscribirme y planean ofrecer cursos presenciales en enero de 2027?",
                "La institución no publica información sobre cursos presenciales para el verano y no hay fechas de inicio anunciadas para enero de 2027.",
                "inscripciones",
                ["institucion", "inscripciones", "cursos", "calendario"],
            ),
            (
                "consulta_011",
                "¿Habrá cursos presenciales durante enero de 2027?",
                "No hay fechas de inicio anunciadas para enero de 2027 ni horarios confirmados para actividades presenciales.",
                "calendario",
                ["cursos", "calendario"],
            ),
        ]

        for query_id, question, answer, category, sources in cases:
            with self.subTest(query_id=query_id):
                response = {
                    "id": query_id,
                    "category": category,
                    "status": "resolved",
                    "answer": answer,
                    "reason": None,
                    "sources": sources,
                }

                with patch("app.processor.call_n8n", return_value=response):
                    result = process_query(
                        {"id": query_id, "question": question},
                        "https://example.test/webhook",
                        "Documentación",
                    )

                self.assertEqual(result["status"], "needs_review")
                self.assertIsNone(result["answer"])
                self.assertIn("disponibilidad futura", result["reason"])
                self.assertEqual(result["sources"], sources)

    def test_derives_unpublished_installment_question(self):
        query = {
            "id": "consulta_010",
            "question": "¿Cómo me inscribo y puedo pagar en cuotas?",
        }
        response = {
            "id": "consulta_010",
            "category": "inscripciones",
            "status": "resolved",
            "answer": "No hay información publicada sobre el pago en cuotas.",
            "reason": None,
            "sources": ["inscripciones"],
        }

        with patch("app.processor.call_n8n", return_value=response):
            result = process_query(
                query,
                "https://example.test/webhook",
                "Documentación",
            )

        self.assertEqual(result["status"], "needs_review")
        self.assertIsNone(result["answer"])
        self.assertIn("pagar en cuotas", result["reason"])

    def test_corrects_saved_resolved_result_without_webhook_call(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            inbox = root / "inbox"
            inbox.mkdir()
            (inbox / "consulta_011.txt").write_text(
                "¿Habrá cursos presenciales durante enero de 2027?",
                encoding="utf-8",
            )
            knowledge_file = root / "knowledge_base.md"
            knowledge_file.write_text("Documentación de prueba", encoding="utf-8")
            state_file = root / "state.json"
            state_file.write_text(
                json.dumps({
                    "consulta_011": {
                        "id": "consulta_011",
                        "category": "calendario",
                        "status": "resolved",
                        "answer": "No hay fechas de inicio anunciadas para enero de 2027.",
                        "reason": None,
                        "sources": ["calendario"],
                    }
                }),
                encoding="utf-8",
            )
            config = {
                "inbox_dir": str(inbox),
                "state_file": str(state_file),
                "knowledge_file": str(knowledge_file),
                "webhook_url": "https://example.test/webhook",
            }

            with patch("app.processor.call_n8n") as call_n8n:
                process_all_queries(config)

            state = json.loads(state_file.read_text(encoding="utf-8"))

        call_n8n.assert_not_called()
        self.assertEqual(state["consulta_011"]["status"], "needs_review")
        self.assertIsNone(state["consulta_011"]["answer"])


if __name__ == "__main__":
    unittest.main()
