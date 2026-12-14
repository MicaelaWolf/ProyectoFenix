import json
import unicodedata
from pathlib import Path
from .http_client import call_n8n, WebhookError

VALID_CATEGORIES = {
    "institucion",
    "cursos",
    "inscripciones",
    "horarios",
    "calendario",
    "certificaciones",
    "fuera_de_alcance"
}

VALID_SOURCES = {
    "institucion",
    "cursos",
    "inscripciones",
    "calendario",
    "certificaciones"
}

def load_config():
    """Carga config.json y resuelve sus rutas desde la raíz del proyecto."""
    project_root = Path(__file__).resolve().parents[1]
    config_path = project_root / "config.json"

    if not config_path.exists():
        raise FileNotFoundError(
            "No se encontró config.json. "
            "Copia config.example.json y renombralo."
        )

    with config_path.open("r", encoding="utf-8") as file:
        config = json.load(file)

    required_fields = [
        "webhook_url",
        "inbox_dir",
        "state_file",
        "knowledge_file"
    ]

    for field in required_fields:
        if field not in config:
            raise ValueError(
                f"Falta el campo `{field}` en config.json"
            )

    for field in ("inbox_dir", "state_file", "knowledge_file"):
        path = Path(config[field])
        config[field] = str(path if path.is_absolute() else project_root / path)

    return config

def read_queries(inbox_dir):
    """Lee los archivos TXT de la carpeta inbox."""
    folder = Path(inbox_dir)

    if not folder.exists():
        raise FileNotFoundError(
            f"No existe la carpeta: {inbox_dir}"
        )

    queries = []

    for file_path in sorted(folder.glob("*.txt")):
        try:
            question = file_path.read_text(encoding="utf-8")

            queries.append({
                "id": file_path.stem,
                "question": question
            })

        except OSError as error:
            print(f"Error al leer {file_path.name}: {error}")

    return queries

def verify_question(question):
    """Comprueba que la pregunta no esté vacía."""
    if not isinstance(question, str):
        return False

    return bool(question.strip())

def load_state(state_file):
    """Carga los estados anteriores. Si no existe el archivo, devuelve {}."""
    path = Path(state_file)

    if not path.exists():
        return {}

    try:
        with path.open("r", encoding="utf-8") as file:
            state = json.load(file)

        if not isinstance(state, dict):
            raise ValueError(
                "El archivo de estados debe contener un objeto JSON."
            )

        # Validar cada registro individual.
        for query_id, entry in state.items():

            if not isinstance(query_id, str) or not query_id.strip():
                raise ValueError("El archivo de estados contiene un ID inválido.")

            if not isinstance(entry, dict):
                raise ValueError(
                    f"El registro de {query_id} debe ser un objeto JSON."
                )

            if entry.get("id") != query_id:
                raise ValueError(
                    f"El ID del registro {query_id} no coincide."
                )

            status = entry.get("status")

            if status in {"resolved", "needs_review"}:
                validate_response(entry, query_id)

            elif status == "error":
                if set(entry.keys()) != {"id", "status", "reason"}:
                    raise ValueError(
                        f"El registro de error de {query_id} tiene campos incorrectos."
                    )

                if not isinstance(entry["reason"], str) or not entry["reason"].strip():
                    raise ValueError(
                        f"El registro de error de {query_id} no tiene un motivo válido."
                    )

            else:
                raise ValueError(
                    f"El registro de {query_id} tiene un estado desconocido."
                )

        return state

    except json.JSONDecodeError as error:
        raise ValueError(
            f"El archivo de estados está dañado: {error}"
        )

def save_state(state, state_file):
    """Guarda los estados de forma segura."""
    path = Path(state_file)

    # Crear la carpeta si todavía no existe.
    path.parent.mkdir(parents=True, exist_ok=True)

    # Guardar primero en un archivo temporal.
    temp_path = path.with_suffix(path.suffix + ".tmp")

    with temp_path.open("w", encoding="utf-8") as file:
        json.dump(state, file, indent=4, ensure_ascii=False)

    # Reemplazar el archivo anterior cuando el temporal esté completo.
    temp_path.replace(path)

def validate_response(response, query_id):
    """Comprueba que la respuesta de n8n cumpla el contrato."""

    required_fields = {
        "id",
        "category",
        "status",
        "answer",
        "reason",
        "sources"
    }

    if not isinstance(response, dict):
        raise ValueError("La respuesta de n8n no es un objeto JSON.")

    if set(response.keys()) != required_fields:
        raise ValueError("La respuesta no contiene exactamente los seis campos requeridos.")

    if response["id"] != query_id:
        raise ValueError("El ID de la respuesta no coincide con la consulta.")

    if not isinstance(response["category"], str) or response["category"] not in VALID_CATEGORIES:
        raise ValueError("La categoría recibida no es válida.")

    if not isinstance(response["status"], str) or response["status"] not in {
        "resolved",
        "needs_review"
    }:
        raise ValueError("El estado recibido no es válido.")

    if not isinstance(response["sources"], list):
        raise ValueError("El campo sources debe ser una lista.")

    if not all(isinstance(source, str) for source in response["sources"]):
        raise ValueError("El campo sources solo puede contener texto.")

    if len(response["sources"]) != len(set(response["sources"])):
        raise ValueError("El campo sources contiene elementos duplicados.")

    if not all(source in VALID_SOURCES for source in response["sources"]):
        raise ValueError("El campo sources contiene fuentes no permitidas.")

    if response["status"] == "resolved":
        if not isinstance(response["answer"], str) or not response["answer"].strip():
            raise ValueError("Una respuesta resolved debe tener answer no vacío.")

        if response["reason"] is not None:
            raise ValueError("Una respuesta resolved debe tener reason en null.")

        if not response["sources"]:
            raise ValueError("Una respuesta resolved debe incluir al menos una fuente.")

    if response["status"] == "needs_review":
        if response["answer"] is not None:
            raise ValueError("Una respuesta needs_review debe tener answer en null.")

        if not isinstance(response["reason"], str) or not response["reason"].strip():
            raise ValueError("Una respuesta needs_review debe tener reason no vacío.")

    return True

def normalize_policy_text(text):
    normalized = unicodedata.normalize("NFKD", text).casefold()
    return "".join(character for character in normalized if not unicodedata.combining(character))

def apply_review_policy(query, response):
    """Deriva consultas si la respuesta admite que falta información necesaria."""
    if response.get("status") != "resolved":
        return response

    answer_text = response.get("answer")
    if not isinstance(answer_text, str):
        return response

    question = normalize_policy_text(query["question"])
    answer = normalize_policy_text(answer_text)
    missing_information = any(
        phrase in answer
        for phrase in (
            "no hay informacion",
            "no existe informacion",
            "no publica informacion",
            "no se publica informacion",
            "no se ha publicado informacion",
            "no hay fechas",
            "no se ha anunciado",
            "no se han anunciado",
            "no estan confirmados",
            "no esta confirmado",
        )
    )

    if not missing_information:
        return response

    asks_about_installments = "cuota" in question
    asks_about_in_person_availability = (
        "presencial" in question
        and any(
            term in question
            for term in ("habra", "planea", "ofrecer", "disponibilidad", "enero", "verano")
        )
    )

    if asks_about_installments:
        reason = (
            "La documentación no informa si se puede pagar en cuotas. "
            "Se deriva la consulta completa para revisión."
        )
    elif asks_about_in_person_availability:
        reason = (
            "La documentación no confirma la disponibilidad futura consultada; "
            "la falta de información publicada no confirma que la actividad no vaya "
            "a existir. Se deriva la consulta completa para revisión."
        )
    else:
        return response

    return {
        **response,
        "status": "needs_review",
        "answer": None,
        "reason": reason,
    }

def process_query(query, webhook_url, documentation):
    """Envía una consulta a n8n y valida su respuesta."""

    if not verify_question(query["question"]):
        raise ValueError("La pregunta está vacía o no es válida.")

    payload = {
        "id": query["id"],
        "consulta": query["question"],
        "documentacion": documentation
    }

    response = call_n8n(webhook_url, payload)

    validate_response(response, query["id"])

    return apply_review_policy(query, response)

def process_all_queries(config):
    """Procesa todas las consultas pendientes de la carpeta inbox."""

    queries = read_queries(config["inbox_dir"])
    state = load_state(config["state_file"])
    documentation = Path(config["knowledge_file"]).read_text(encoding="utf-8")

    if not documentation.strip():
        raise ValueError("El archivo de documentación está vacío.")

    print(f"\nConsultas encontradas: {len(queries)}")

    for query in queries:
        query_id = query["id"]

        # Evitar procesar consultas ya finalizadas.
        previous = state.get(query_id, {})

        if isinstance(previous, dict) and previous.get("status") in {
            "resolved",
            "needs_review"
        }:
            corrected = apply_review_policy(query, previous)
            if corrected != previous:
                state[query_id] = corrected
                save_state(state, config["state_file"])
                print(f"[NEEDS_REVIEW] {query_id}: política aplicada al resultado guardado.")
            else:
                print(f"[OMITIDA] {query_id}: ya fue procesada.")
            continue

        # Verificar que la pregunta tenga contenido.
        if not verify_question(query["question"]):
            state[query_id] = {
                "id": query_id,
                "status": "error",
                "reason": "La pregunta está vacía o no es válida."
            }

            save_state(state, config["state_file"])

            print(f"[ERROR] {query_id}: pregunta vacía.")
            continue

        try:
            print(f"[PROCESANDO] {query_id}")

            response = process_query(
                query,
                config["webhook_url"],
                documentation
            )

            state[query_id] = response

            print(f"[{response['status'].upper()}] {query_id}")

        except (WebhookError, ValueError) as error:
            # Registrar el error técnico sin confundirlo con una respuesta funcional de n8n.
            state[query_id] = {
                "id": query_id,
                "status": "error",
                "reason": str(error)
            }

            print(f"[ERROR] {query_id}: {error}")

        finally:
            # Guardar después de cada consulta para no perder resultados.
            save_state(state, config["state_file"])

    print("\nProcesamiento finalizado.")

if __name__ == "__main__":
    try:
        config = load_config()

        print("Configuración cargada correctamente.")

        process_all_queries(config)

    except (FileNotFoundError, ValueError) as error:
        print(f"Error de configuración o inicialización: {error}")
