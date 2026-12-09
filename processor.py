import json
from pathlib import Path

def load_config():
    """Carga la configuarición desde config.json."""
    config_path = Path("config.json")

    if not config_path.exists():
        raise FileNotFoundError(
            "No se encontró config.json. "
            "Copia config.example.json y renombralo."
        )

    with config_path.open("r", encoding="utf-8") as file:
        config = json.load(file)

    required_fields = ["webhook_url", "inbox_dir", "state_file"]

    for field in required_fields:
        if field not in config:
            raise ValueError(
                f"Falta el campo `{field}` en config.json"
            )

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

if __name__ == "__main__":
    config = load_config()
    print("Configuración cargada correctamente.")

    queries = read_queries(config["inbox_dir"])
    print(f"Consultas encontradas: {len(queries)}")

    state = load_state(config["state_file"])
    print(f"Consultas registradas anteriormente: {len(state)}")

    for query in queries:
        is_valid = verify_question(query["question"])

        if is_valid:
            print(f"[VALIDA] {query['id']}: {query['question']}")
        else:
            print(f"[INVALIDA] {query['id']}: pregunta vacía")