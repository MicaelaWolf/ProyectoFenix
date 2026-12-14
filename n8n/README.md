### Workflow de n8n

Esta carpeta contiene la exportación versionada del workflow de **Proyecto Fénix** en [workflow.json](workflow.json), listo para ejecutarse localmente mediante Docker (`compose.yaml`) o importarse en n8n Cloud.

#### Integración
* **URL local (Docker):** `[http://127.0.0.1:5678/webhook/centro-horizonte-consulta](http://127.0.0.1:5678/webhook/centro-horizonte-consulta)`
* **URL de referencia (n8n Cloud):** `[https://mariapiafenix.app.n8n.cloud/webhook/centro-horizonte-consulta](https://mariapiafenix.app.n8n.cloud/webhook/centro-horizonte-consulta)`
* **Método:** `POST`
* **Entrada esperada:** objeto JSON con `id`, `consulta` y `documentacion`.
* **Salida requerida:** objeto JSON directo con exactamente seis claves: `id`, `category`, `status`, `answer`, `reason` y `sources`.

#### Reglas de negocio y alineación con Python
1. El nodo de Gemini recibe instrucciones estrictas para responder únicamente con evidencia explícita de `documentacion` (`knowledge/knowledge_base.md`).
2. Si la consulta contiene varias preguntas y al menos una no puede responderse con certeza (disponibilidad presencial futura no confirmada o pagos en cuotas), la consulta completa se clasifica como `needs_review` con `answer: null`.
3. Además del prompt del workflow, `app/processor.py` aplica una política local de verificación posterior para garantizar que ningún caso sin respaldo documental quede guardado o mostrado como `resolved`.
4. Si se modifica el workflow en n8n, exportar nuevamente el JSON sin credenciales sobre `n8n/workflow.json` y ejecutar `python -m unittest discover -s tests -v`.