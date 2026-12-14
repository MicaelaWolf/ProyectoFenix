### Presentación — Proyecto Fénix (Centro Horizonte)

#### Resumen del proyecto
**Proyecto Fénix** es un prototipo de asistente institucional para el **Centro Horizonte** que combina procesamiento y validación en **Python**, orquestación mediante **n8n**, generación fundamentada con **Google Gemini** y una **base de conocimientos controlada** (`knowledge/knowledge_base.md`).

El sistema garantiza que ninguna consulta sin respaldo documental sea respondida con información inventada: cuando faltan datos (modalidades presenciales futuras o pagos en cuotas) o la pregunta es ambigua, la consulta completa se deriva a revisión humana (`needs_review`).

---

#### Estructura sugerida de la exposición (5–7 minutos)
1. **Problema y objetivo (1 min):** Responder consultas frecuentes de estudiantes e interesados sin inventar datos administrativos ni comprometer fechas o costos no publicados.
2. **Arquitectura y flujo técnico (1.5 min):** Recorrido desde `inbox/` o la interfaz web local hacia Python, Webhook de n8n, Gemini y persistencia idempotente en `data/state.json`.
3. **Uso responsable de IA y contrato de salida (1.5 min):** Contrato JSON de seis campos (`id`, `category`, `status`, `answer`, `reason`, `sources`), separación entre `needs_review` y `error`, y doble capa de control (prompt en `n8n/workflow.json` + política local en `app/processor.py`).
4. **Demostración en vivo (2 min):**
   * **Suite unitaria:** `python -m unittest discover -s tests -v` (10/10 aprobadas).
   * **Consulta resuelta y persistencia:** `python -m app.processor` y consulta en la web (`[http://127.0.0.1:8000](http://127.0.0.1:8000)`) mostrando respuesta fundamentada con fuentes.
   * **Derivación a revisión:** consulta sobre modalidad presencial en enero o pago en cuotas (`needs_review`).
   * **Fallo técnico y recuperación:** fallo de conexión con n8n registrado como `error` (o HTTP 502 en web) y recuperación posterior.
5. **Aprendizajes y próximos pasos (1 min):** Validación de contratos JSON, manejo recuperable de errores y sincronización entre código y documentación.