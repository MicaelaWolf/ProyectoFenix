### Grupo Fénix

Prototipo de asistente para responder consultas sobre el **Centro Horizonte** usando Python, n8n, Gemini y una base de conocimientos institucional.

#### Integrantes
* Pía Silvera
* Gonzalo Vazquez
* Micaela Vera

#### Cómo funciona
El sistema lee consultas en archivos `.txt` desde `inbox/` (o desde una página web local), las envía a un flujo de n8n conectado con Gemini y genera respuestas usando únicamente la información de `knowledge/knowledge_base.md`.

Antes de guardar cada resultado en `data/state.json`, Python revisa que la respuesta tenga los seis campos esperados y verifica si corresponde derivarla a revisión humana (`needs_review`). Las consultas que ya quedaron resueltas o derivadas no se vuelven a enviar en ejecuciones siguientes.

Para ver la arquitectura, las decisiones técnicas y el análisis de uso responsable de IA, revisar [Diseño del sistema](docs/diseno.md).

#### Requisitos
* Python 3.11 o superior.
* Docker y Docker Compose (para levantar n8n local).
* Conexión a Internet y una API key gratuita de Google Gemini configurada dentro de n8n.

#### Preparación del entorno

##### 1. Clonar el repositorio

    git clone https://github.com/MicaelaWolf/ProyectoFenix.git
    cd ProyectoFenix

##### 2. Configurar Python
Copiar el archivo de configuración de ejemplo (en UTF-8 sin BOM):

    Copy-Item config.example.json config.json

Comprobar que `config.json` apunte a `http://127.0.0.1:5678/webhook/centro-horizonte-consulta`.
##### 3. Levantar n8n e importar el flujo
Iniciar el contenedor con [compose.yaml](compose.yaml):

    docker compose up -d --wait

La carpeta `knowledge/` queda montada en `/files/knowledge` como solo lectura. Luego entrar a `http://127.0.0.1:5678`, crear la cuenta local, importar [n8n/workflow.json](n8n/workflow.json), cargar la credencial de Google Gemini y activar el flujo.

#### Ejecución

##### Procesar las consultas de inbox/

    python -m app.processor

Lee los archivos `.txt` de `inbox/`, usa el nombre de cada archivo como identificador y guarda los resultados en `data/state.json`. Si alguna consulta falla por red o cuota de API, queda como `error` y se vuelve a intentar en la próxima ejecución.

##### Abrir la interfaz web local

    python -m app.web_server

Ingresar a `http://127.0.0.1:8000` (solo accesible desde la misma máquina; se detiene con `Ctrl+C`). Las consultas hechas desde la web se responden en el momento y no modifican `data/state.json`.

#### Pruebas

    python -m unittest discover -s tests -v

Las pruebas unitarias simulan las respuestas de n8n sin gastar cuota de Gemini. El detalle de todas las pruebas está en [Registro de pruebas](docs/pruebas.md).

#### Estructura del proyecto
| Carpeta / Archivo | Función |
| --- | --- |
| `app/` | Procesador (`processor.py`), cliente HTTP (`http_client.py`) y servidor web (`web_server.py`). |
| `web/` | Interfaz web local (`index.html`, `styles.css`, `app.js`). |
| `tests/` | Pruebas unitarias con `unittest`. |
| `inbox/` | Consultas de entrada en texto plano (`.txt`). |
| `knowledge/` | Documentación institucional (`knowledge_base.md`). |
| `data/` | Archivo local con los resultados del lote (`state.json`). |
| `docs/` | Diseño, bitácora, registro de pruebas y capturas de pantalla. |
| `n8n/` | Exportación del flujo (`workflow.json`) y guía de conexión. |
| `presentacion/` | Esquema de exposición y pasos para la demo. |

#### Limitaciones conocidas
* Solo responde con datos presentes en `knowledge/knowledge_base.md`; no busca información externa.
* Las consultas ambiguas, incompletas o sobre temas no publicados se derivan (`needs_review`).
* La interfaz web no guarda historial ni crea tickets automáticos para administración.
* Depende de que n8n esté activo y de la cuota disponible en Gemini.

#### Documentación
* [Diseño del sistema](docs/diseno.md)
* [Registro de pruebas](docs/pruebas.md)
* [Bitácora](docs/bitacora.md)
* [Presentación](presentacion/README.md)