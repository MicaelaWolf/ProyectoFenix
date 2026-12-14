### Diseño de la solución

#### Problema y alcance
El proyecto **Grupo Fénix** desarrolla un prototipo de chatbot capaz de responder consultas relacionadas con el **Centro Horizonte**, una institución educativa ficticia. El sistema atiende preguntas de posibles alumnos, estudiantes actuales y personas interesadas en su oferta educativa.

Recibe consultas mediante archivos `.txt` en `inbox/` y mediante una interfaz web local. Cada consulta se procesa con Python, n8n y Google Gemini utilizando exclusivamente la información de `knowledge/knowledge_base.md`.

El alcance cubre información institucional, cursos, inscripciones, horarios, calendario y certificaciones, además de detectar preguntas ambiguas, datos no disponibles y solicitudes que requieren intervención humana (`needs_review`). Quedan fuera de alcance WhatsApp, Telegram, correo electrónico, inscripciones reales y bases de datos externas.

---

#### Recorrido de una consulta
1. **Entrada:** `python -m app.processor` lee los archivos `.txt` de `inbox/` y toma el nombre sin extensión como identificador. Complementariamente, `python -m app.web_server` permite enviar consultas interactivas sin alterar `data/state.json`.
2. **Envío a n8n:** Python envía por `HTTP POST` al Webhook de n8n el `id`, la `consulta` y el texto completo de `knowledge/knowledge_base.md` en `documentacion`.
3. **Orquestación e IA:** n8n arma el contexto institucional y consulta a Gemini exigiendo una salida JSON ajustada al contrato.
4. **Validación y política local:** Python verifica los seis campos obligatorios (`id`, `category`, `status`, `answer`, `reason`, `sources`) y aplica una regla local de control para derivar disponibilidad presencial futura o pagos en cuotas.
5. **Persistencia:** En lotes, guarda el resultado en `data/state.json` para conservar historial y evitar reprocesamientos.

**Responsabilidades de los componentes:**
* **Python (`app/`):** lectura de archivos, comunicación HTTP, validación estructural, política local, persistencia JSON y servidor web local.
* **n8n (`n8n/workflow.json`):** Webhook, construcción del prompt, llamada a Gemini y normalización de respuesta.
* **Gemini:** interpretación de la consulta y respuesta fundamentada exclusivamente en la documentación recibida.
* **Base de conocimientos (`knowledge/knowledge_base.md`):** única fuente de verdad institucional.
* **Persistencia (`data/state.json`):** almacenamiento local del estado del lote.

---

#### Decisiones

##### Estados de procesamiento
* `resolved`: la consulta puede responderse con información explícita de la base de conocimientos y no requiere intervención humana.
* `needs_review`: la consulta es ambigua, solicita información no disponible o requiere gestión administrativa.
* `error`: fallo técnico durante el procesamiento (error de red, HTTP del Webhook, cuota excedida o formato inválido).

##### Respuestas fundamentadas y política de derivación
Gemini debe usar únicamente la base de conocimientos y citar las secciones fuente (`sources`). Como capa adicional de seguridad, el procesador local deriva a revisión consultas sobre modalidad presencial futura no confirmada o pagos en cuotas.

##### Consultas con varias preguntas
Si una consulta contiene varias preguntas y alguna requiere revisión, se deriva el conjunto completo (`needs_review` con `answer: null`) para evitar respuestas parciales confusas.

##### Identificación y persistencia
Las consultas guardadas en `data/state.json` como `resolved` o `needs_review` no se vuelven a enviar en ejecuciones posteriores. Las consultas en estado `error` sí se reintentan al volver a ejecutar el procesador.

##### Manejo de errores
Si `data/state.json` contiene JSON corrupto, el sistema informa el error explícitamente y detiene la ejecución sin sobrescribir el archivo.

---

#### Uso responsable de IA

##### Datos y fundamentación
El sistema trabaja exclusivamente con datos sintéticos (`knowledge/knowledge_base.md` con secciones `institucion`, `cursos`, `inscripciones`, `calendario`, `certificaciones` y consultas de prueba). **La documentación se utiliza solo como contexto en tiempo de ejecución para Gemini; no se entrena ni ajusta ningún modelo con datos del proyecto.**

La base contiene vacíos deliberados (oferta presencial en verano/enero, pagos en cuotas y aranceles de ciertos talleres). El sistema reconoce la falta de datos mediante el contrato JSON y la política determinista en Python que fuerza `needs_review`.

##### Herramientas, transparencia y verificación
La solución integra Python (`app/`), n8n (`n8n/workflow.json`) y Google Gemini:
* Toda respuesta `resolved` expone las secciones fuente (`sources`) en `data/state.json` y en la interfaz web.
* Ante ambigüedad o falta de información, se muestra el motivo de derivación (`reason`) en lugar de inferir datos.
* El código y material generado con apoyo de IA fue verificado mediante pruebas unitarias (`tests/`), validación de contrato JSON y contraste manual contra `knowledge_base.md`.

##### Seguridad y privacidad
* **Datos transmitidos y almacenados:** solo se envían el identificador, el texto de la consulta y la base sintética. `data/state.json` es local y está excluido en `.gitignore`.
* **Protección de credenciales:** las API keys de Gemini residen únicamente en las credenciales internas de n8n, nunca en `config.example.json` ni en `n8n/workflow.json`. El servidor web escucha solo en `127.0.0.1`.
* **Riesgos con datos reales:** en producción con estudiantes reales existiría riesgo de exposición de datos personales hacia servicios externos, requiriendo anonimización previa, cifrado y políticas de consentimiento.

##### Análisis de riesgos y propuestas de mejora
* **Riesgo de alucinación o respuesta parcial:** el modelo podría responder parcialmente preguntas múltiples o inferir disponibilidad futura. *Medida implementada:* prompt restrictivo en `n8n/workflow.json` más verificación determinista en `app/processor.py`.
* **Dependencia de reglas locales ante paráfrasis:** las reglas locales cubren patrones detectados en pruebas (presencialidad futura y cuotas), pero formulaciones distintas dependen del modelo. *Mejora pendiente:* ampliar pruebas con paráfrasis y centralizar reglas semánticas.
* **Ausencia de bandeja administrativa:** al derivar a `needs_review`, no se crea un ticket automático. *Mejora pendiente:* integrar creación de tickets para atención humana.

---

#### Organización del trabajo
| Responsable | Tarea |
| --- | --- |
| **Pía Silvera** | Bitácora, pruebas de interfaz y diseño web. |
| **Gonzalo Vazquez** | Configuración, exportación y pruebas del workflow en n8n. |
| **Micaela Vera** | Estructura del repositorio, diseño técnico y programación en Python. |