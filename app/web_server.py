import json
import sys
import uuid
from functools import partial
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from .http_client import WebhookError
from .processor import load_config, process_query

PROJECT_ROOT = Path(__file__).resolve().parents[1]
WEB_ROOT = PROJECT_ROOT / "web"
MAX_REQUEST_BYTES = 16_384
MAX_QUESTION_LENGTH = 1_000


class FenixRequestHandler(SimpleHTTPRequestHandler):
    def __init__(
        self,
        *args: Any,
        config: dict[str, str],
        documentation: str,
        **kwargs: Any,
    ) -> None:
        self.config = config
        self.documentation = documentation
        super().__init__(*args, directory=str(WEB_ROOT), **kwargs)

    def do_POST(self) -> None:
        if self.path != "/api/ask":
            self._send_json(HTTPStatus.NOT_FOUND, {"error": "Ruta no encontrada."})
            return

        if self.headers.get_content_type() != "application/json":
            self._send_json(
                HTTPStatus.UNSUPPORTED_MEDIA_TYPE,
                {"error": "El contenido debe ser JSON."},
            )
            return

        try:
            content_length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": "Solicitud inválida."})
            return

        if content_length <= 0:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": "La consulta está vacía."})
            return

        if content_length > MAX_REQUEST_BYTES:
            self._send_json(
                HTTPStatus.REQUEST_ENTITY_TOO_LARGE,
                {"error": "La solicitud supera el tamaño permitido."},
            )
            return

        try:
            payload = json.loads(self.rfile.read(content_length).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": "El JSON no es válido."})
            return

        if not isinstance(payload, dict):
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": "Se esperaba un objeto JSON."})
            return

        question = payload.get("question")
        if not isinstance(question, str) or not question.strip():
            self._send_json(
                HTTPStatus.BAD_REQUEST,
                {"error": "Escribe una consulta para poder ayudarte."},
            )
            return

        if len(question) > MAX_QUESTION_LENGTH:
            self._send_json(
                HTTPStatus.REQUEST_ENTITY_TOO_LARGE,
                {"error": f"La consulta no puede superar {MAX_QUESTION_LENGTH} caracteres."},
            )
            return

        query = {"id": f"web-{uuid.uuid4().hex}", "question": question.strip()}
        try:
            response = process_query(
                query,
                self.config["webhook_url"],
                self.documentation,
            )
        except (WebhookError, ValueError) as error:
            print(f"[ERROR] {query['id']}: {error}", file=sys.stderr, flush=True)
            self._send_json(
                HTTPStatus.BAD_GATEWAY,
                {
                    "error": "No se pudo obtener una respuesta válida del asistente.",
                    "detail": str(error),
                },
            )
            return

        self._send_json(HTTPStatus.OK, response)

    def _send_json(self, status: HTTPStatus, body: dict[str, Any]) -> None:
        encoded = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(encoded)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(encoded)


def main() -> None:
    config = load_config()
    documentation = Path(config["knowledge_file"]).read_text(encoding="utf-8")
    if not documentation.strip():
        raise ValueError("El archivo de documentación está vacío.")

    handler = partial(
        FenixRequestHandler,
        config=config,
        documentation=documentation,
    )
    server = ThreadingHTTPServer(("127.0.0.1", 8000), handler)
    print("Web disponible en http://127.0.0.1:8000", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.", flush=True)
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
