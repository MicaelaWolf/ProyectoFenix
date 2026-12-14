# Workflow de n8n

El workflow se administra en n8n Cloud. Después de exportarlo, guarden el JSON en
esta carpeta para conservar una copia versionable. El repositorio actualmente no
incluye esa exportación.

## Integración

- URL de producción: `https://mariapiafenix.app.n8n.cloud/webhook/centro-horizonte-consulta`
- Método: `POST`
- Entrada: `id`, `consulta` y `documentacion`
- Salida requerida: un objeto JSON directo con exactamente `id`, `category`,
  `status`, `answer`, `reason` y `sources`

El contrato de respuesta se verificó contra el Webhook y el procesador lo valida antes
de mostrar la respuesta o guardarla. Si cambian el workflow, ejecuten las pruebas y
una consulta antes de procesar el lote completo.

El procesador aplica una política final de revisión: si una respuesta indica que no
hay información para confirmar disponibilidad presencial futura o pagos en cuotas,
la consulta completa pasa a `needs_review`. Esto también se aplica a resultados
finalizados guardados anteriormente, sin volver a llamar al Webhook. Mantengan esta
regla alineada con las instrucciones del workflow de n8n.

## Estado de verificación del workflow

Según el último resultado compartido el 11 de diciembre de 2026, los cambios de las
instrucciones de Gemini y del nodo de error quedaron en un borrador de n8n Cloud.
Se reportaron cuatro pruebas de derivación y una prueba positiva. La rama de error
HTTP 500 no se probó, el lote público de 12 consultas no se repitió contra ese
borrador y no hay exportación o evidencia de ejecución adjunta en este repositorio.
