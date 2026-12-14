### Grupo Fénix

Prototipo de chatbot educativo para responder consultas relacionadas con el **Centro Horizonte** mediante Python, n8n, Gemini y una base de conocimientos institucional.

#### Integrantes
* Pía Silvera
* Gonzalo Vazquez
* Micaela Vera

#### Funcionamiento
Proyecto Fénix recibe consultas en formato `.txt` desde `inbox/` o mediante una interfaz web local, las procesa con Python y utiliza un workflow de n8n integrado con Gemini para generar respuestas basadas exclusivamente en la documentación institucional disponible (`knowledge/knowledge_base.md`).

El sistema valida el contrato JSON de salida, aplica reglas de verificación para derivar consultas sin respaldo documental y registra los resultados en `data/state.json`, conservando el historial entre ejecuciones sin reprocesar casos finalizados.

Para conocer en detalle la arquitectura, el flujo de procesamiento, las decisiones de diseño y el análisis de uso responsable de IA, consultar [Diseño del sistema](docs/diseno.md).

#### Requisitos previos
* Python 3.11 o posterior.
* Docker y Docker Compose (para ejecución local de n8n).
* Conexión a Internet y una API key válida de Google Gemini configurada en n8n.

#### Configuración del entorno

##### 1. Obtener el proyecto

    git clone https://github.com/MicaelaWolf/ProyectoFenix.git
    cd ProyectoFenix

##### 2. Configurar Python
Crear `config.json` en UTF-8 sin BOM a partir de `config.example.json`:

    Copy-Item config.example.json config.json

Verificar que `config.json` apunte al Webhook activo (`http://127.0.0.1:5678/webhook/centro-horizonte-consulta` en Docker local).

##### 3. Preparar n8n
Iniciar n8n con [compose.yaml](compose.yaml) e importar el flujo versionado [n8n/workflow.json](n8n/workflow.json):

    docker compose up -d

La documentación institucional se monta en `/files/knowledge` en modo de solo lectura. En `[http://127.0.0.1:5678](http://127.0.0.1:5678)`, importar `n8n/workflow.json`, vincular la credencial de Google Gemini y activar el workflow.

#### Ejecución

##### Procesar las consultas del inbox

    python -m app.processor

Lee los `.txt` de `inbox/`, usa el nombre sin extensión como `id`, envía las consultas a n8n y guarda los resultados en `data/state.json`. Las consultas en `error` se reintentan en la siguiente corrida; las finalizadas se omiten.

##### Ejecutar la interfaz web

    python -m app.web_server

Abrir `[http://127.0.0.1:8000](http://127.0.0.1:8000)` (escucha solo en `127.0.0.1`; detener con `Ctrl+C`). Las consultas web se responden en el momento y no modifican `data/state.json`.

#### Pruebas

    python -m unittest discover -s tests -v

Las pruebas unitarias usan respuestas simuladas. El registro completo está en [Registro de pruebas](docs/pruebas.md).

#### Estructura del proyecto
| Ruta | Contenido |
| --- | --- |
| `app/` | Procesador Python (`processor.py`), cliente HTTP (`http_client.py`) y servidor web (`web_server.py`). |
| `web/` | Interfaz web local (HTML, CSS y JavaScript). |
| `tests/` | Suite de pruebas automatizadas (`unittest`). |
| `inbox/` | Consultas de entrada en archivos `.txt`. |
| `knowledge/` | Base de conocimientos institucional (`knowledge_base.md`). |
| `data/` | Archivo local de estados y resultados (`state.json`). |
| `docs/` | Diseño, bitácora, registro de pruebas y capturas de evidencia. |
| `n8n/` | Workflow versionado (`workflow.json`) y notas de integración. |
| `presentacion/` | Guía y materiales de presentación del proyecto. |

#### Limitaciones conocidas
* Utiliza exclusivamente `knowledge/knowledge_base.md`; no consulta fuentes externas.
* Las consultas sin respaldo documental o que requieren gestión humana se derivan (`needs_review`).
* La interfaz web funciona localmente y no almacena historial en `data/state.json`.
* El funcionamiento en vivo depende de n8n y de la cuota vigente en la API de Gemini.

#### Documentación de trabajo
* [Diseño del sistema](docs/diseno.md)
* [Registro de pruebas](docs/pruebas.md)
* [Bitácora](docs/bitacora.md)
* [Presentación](presentacion/README.md)