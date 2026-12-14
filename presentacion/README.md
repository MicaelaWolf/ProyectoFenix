### Presentación — Proyecto Fénix (Centro Horizonte)

#### De qué trata el proyecto
**Proyecto Fénix** es un prototipo de atención de consultas para el **Centro Horizonte**. Combina un procesador en **Python**, un flujo en **n8n**, el modelo **Google Gemini** y una base de conocimientos controlada en Markdown (`knowledge/knowledge_base.md`).

La idea central es no inventar respuestas: cuando una pregunta pide información que no está publicada (como cursos presenciales en enero o financiación en cuotas) o resulta ambigua, el sistema la deriva a revisión humana (`needs_review`) en lugar de completar datos por su cuenta.

#### Guía para la demostración (5–7 minutos)
1. **Problema y objetivo (1 min):** Por qué necesitamos separar qué consultas se responden solas y cuáles requieren intervención administrativa.
2. **Recorrido técnico (1.5 min):** Cómo viaja una consulta desde `inbox/` o la web local hacia Python, n8n, Gemini y `data/state.json`.
3. **Uso responsable de IA y contrato JSON (1.5 min):** Explicación de los seis campos de respuesta, la diferencia entre `needs_review` y `error`, y cómo evitamos respuestas parciales.
4. **Demo en vivo (2 min):**
   * Correr las pruebas unitarias (`python -m unittest discover -s tests -v`).
   * Mostrar una consulta resuelta con sus fuentes en la web (`http://127.0.0.1:8000`).
   * Mostrar una consulta derivada a revisión (presencialidad futura o cuotas).
   * Simular una caída de n8n para ver el registro como `error` y su recuperación.
5. **Cierre y mejoras pendientes (1 min):** Qué aprendimos integrando los componentes y qué agregaríamos en una siguiente versión.