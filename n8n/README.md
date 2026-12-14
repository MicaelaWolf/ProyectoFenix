### Workflow de n8n

Aquí guardamos la exportación del flujo de trabajo del **Centro Horizonte** en [workflow.json](workflow.json), listo para levantarlo en Docker con `compose.yaml` o importarlo en n8n.

#### Datos de conexión
* **URL local (Docker):** `http://127.0.0.1:5678/webhook/centro-horizonte-consulta`
* **Método:** `POST`
* **Entrada que recibe:** JSON con `id`, `consulta` y `documentacion`.
* **Salida que devuelve:** JSON con seis campos: `id`, `category`, `status`, `answer`, `reason` y `sources`.

#### Criterios del flujo
1. El prompt le indica a Gemini que responda solo usando datos explícitos de `documentacion` (`knowledge/knowledge_base.md`).
2. Si una consulta trae varias preguntas y alguna no tiene respuesta confirmada (como clases presenciales en verano o pagos en cuotas), se marca toda la consulta como `needs_review` con `answer: null`.
3. Si se edita el flujo en n8n, hay que volver a exportarlo sin credenciales sobre `n8n/workflow.json` y correr `python -m unittest discover -s tests -v`.