# Workflow de n8n

El workflow publicado se administra en n8n Cloud. Después de exportarlo, guarden el
JSON en esta carpeta para conservar una copia versionable.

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
regla alineada con las instrucciones del workflow publicado.
