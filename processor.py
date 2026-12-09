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

if __name__ == "__main__":
    config = load_config()
    print("Configuración cargada correctamente.")

    queries = read_queries(config["inbox_dir"])

    print(f"Consultas encontradas: {len(queries)}")

    for query in queries:
        print(query)