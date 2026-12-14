### Diseño de la solución

#### Problema y alcance
El **Centro Horizonte** recibe consultas frecuentes sobre cursos, horarios, inscripciones, constancias y contacto administrativo. El objetivo del prototipo es automatizar las respuestas que tienen respaldo claro en la documentación institucional (`knowledge/knowledge_base.md`) y derivar a revisión humana aquellas que son ambiguas o piden datos no publicados.

El sistema trabaja con dos entradas: procesamiento por lotes desde archivos `.txt` en `inbox/` y consultas puntuales desde una interfaz web local. Quedan fuera de alcance canales como WhatsApp o correo electrónico, bases de datos externas y trámites reales de inscripción.

#### Recorrido de una consulta
1. **Lectura (Python):** `app/processor.py` lee los archivos `.txt` de `inbox/` (usando el nombre sin extensión como `id`) y carga el texto de `knowledge/knowledge_base.md`. En paralelo, `app/web_server.py` recibe consultas desde el navegador en `POST /api/ask`.
2. **Envío al flujo (HTTP):** Python llama a `call_n8n()` en `app/http_client.py` y envía por `POST` un JSON con `id`, `consulta` y `documentacion`.
3. **Evaluación con IA (n8n + Gemini):** El webhook de n8n recibe los datos, arma el prompt con la documentación y consulta a Gemini pidiendo una respuesta JSON ajustada al contrato.
4. **Control y guardado (Python):** Al recibir la respuesta, `validate_response()` revisa estructura y tipos, `apply_review_policy()` verifica que no se respondan como resueltos casos sin datos confirmados y `save_state()` guarda el resultado en `data/state.json`.

**Reparto de responsabilidades:**
* **Python (`app/`):** maneja archivos, valida el JSON de entrada/salida, evita reenviar consultas ya terminadas, registra fallos técnicos y sirve la interfaz web local.
* **n8n (`n8n/workflow.json`):** expone el webhook, prepara el contexto para Gemini y devuelve la respuesta en JSON.
* **Gemini:** clasifica la pregunta y redacta la respuesta o el motivo de derivación según la base documental.

#### Decisiones técnicas
* **Tres estados claros:** usamos `resolved` cuando toda la pregunta se responde con datos explícitos; `needs_review` cuando falta información, hay ambigüedad o se requiere intervención administrativa; y `error` exclusivamente cuando falla la red, el webhook o el formato del JSON.
* **Envío de la documentación en el payload:** aunque `compose.yaml` monta `knowledge/` en `/files/knowledge` como solo lectura, decidimos leer `knowledge_base.md` en Python y enviarlo junto con la consulta. Así validamos antes de llamar a n8n que el archivo exista y no esté vacío, y mantenemos el mismo flujo tanto para `inbox/` como para la web.
* **Derivación completa en preguntas múltiples:** si una consulta combina dos preguntas y una no tiene respaldo (por ejemplo, cómo inscribirse y si se puede pagar en cuotas), se deriva la consulta completa con `answer: null` para evitar respuestas a medias.
* **Persistencia y reintentos:** las consultas en `resolved` o `needs_review` se omiten en corridas posteriores; las que quedan en `error` se vuelven a intentar la próxima vez que se ejecuta el script. Si `data/state.json` está dañado, el programa avisa y frena sin pisar el archivo.
#### Uso responsable de IA

##### Datos y fundamentación
Trabajamos únicamente con datos sintéticos: la guía institucional en `knowledge/knowledge_base.md` (con cinco secciones: `institucion`, `cursos`, `inscripciones`, `calendario` y `certificaciones`) y consultas de prueba en texto plano. **La documentación se pasa solo como contexto en cada consulta; no entrenamos ni ajustamos ningún modelo con datos del proyecto.**

La base tiene vacíos intencionales (no confirma cursos presenciales en enero, no informa pagos en cuotas y no publica aranceles para todos los talleres). Cuando falta un dato, el sistema no debe asumir que algo "no existe": marca la consulta como `needs_review` y explica qué información falta.

##### Transparencia y verificación
* Cada respuesta `resolved` muestra las secciones de `knowledge_base.md` que la respaldan (`sources`), tanto en `data/state.json` como en la pantalla web.
* Cuando una pregunta se deriva, el campo `reason` explica en lenguaje claro por qué no se pudo responder automáticamente.
* Todo el código y los textos generados con apoyo de IA durante el desarrollo se revisaron manualmente, se contrastaron contra la especificación técnica y se validaron con 10 pruebas unitarias y 12 consultas de prueba.

##### Seguridad y privacidad
* **Qué se envía y qué se guarda:** a n8n y Gemini solo viajan el identificador, el texto de la consulta y la base sintética. `data/state.json` queda únicamente en la computadora local y está ignorado en `.gitignore`.
* **Cuidado de claves:** la API key de Gemini se guarda únicamente dentro de las credenciales de n8n y nunca aparece en `config.example.json`, en `n8n/workflow.json` ni en las capturas. El servidor web escucha solo en `127.0.0.1`.
* **Si se usara con personas reales:** habría que anonimizar nombres, correos o documentos antes de enviar consultas a una API externa y definir políticas de retención de datos.

##### Riesgos detectados y mejoras pendientes
* **Respuestas demasiado optimistas ante falta de datos:** en nuestras primeras pruebas vimos que Gemini tendía a marcar como `resolved` consultas sobre enero o cuotas aun admitiendo que no había información. *Qué hicimos:* ajustamos el prompt en `n8n/workflow.json` y sumamos en `app/processor.py` la función `apply_review_policy()` como control adicional.
* **Límite de las reglas por palabras clave:** el control local en Python busca frases específicas en español (como `"no hay informacion"` o `"cuota"`). Si el modelo redacta la falta de datos con otras palabras, dependemos del prompt de n8n. *Mejora pendiente:* ampliar los casos de prueba con distintas formas de preguntar lo mismo.
* **Derivación sin notificación automática:** hoy `needs_review` deja el registro guardado, pero no avisa por correo ni abre un ticket para el equipo administrativo. *Mejora pendiente:* conectar las derivaciones a una bandeja o formulario de seguimiento.

#### Organización del trabajo
| Integrante | Responsabilidad principal |
| --- | --- |
| **Pía Silvera** | Bitácora del equipo, diseño de la interfaz web y pruebas visuales. |
| **Gonzalo Vazquez** | Armado del flujo en n8n, ajuste del prompt y exportación del workflow. |
| **Micaela Vera** | Estructura del repositorio, redacción técnica, código Python y tests. |