# Workflow de n8n

La exportación local del workflow se conserva en [workflow.json](workflow.json).
Puede importarse en n8n local o usarse como referencia para la instancia Cloud.
La exportación no contiene las credenciales de Gemini; configúralas en n8n.

## Ejecución local

El proyecto levanta n8n con Docker Compose en `http://127.0.0.1:5678` y monta
`knowledge/` como solo lectura en `/files/knowledge`. Después de iniciar el
contenedor, importa `workflow.json`, configura las credenciales de Gemini y
activa el flujo local.

## Contrato del Webhook

- **Método:** `POST`
- **Entrada usada por el workflow:** `id`, `consulta`, `documentacion`
- **Salida:** un objeto JSON directo con exactamente `id`, `category`, `status`,
  `answer`, `reason` y `sources`

El archivo `config.example.json` apunta al Webhook local. La URL Cloud es
`https://mariapiafenix.app.n8n.cloud/webhook/centro-horizonte-consulta`; no se
debe asumir que los cambios en el workflow local se publican automáticamente en
esa instancia.

El procesador aplica una comprobación final para derivar consultas sobre
disponibilidad presencial futura y pagos en cuotas cuando falta información.
Mantén la política del workflow alineada con esa regla.

## Pruebas y estado

El 14 de diciembre se reportó la ejecución de las 12 consultas públicas y tres
casos adicionales contra el workflow local. La rama de error técnico HTTP 500 no
se probó. Las pruebas del borrador Cloud del 11 de diciembre se registran por
separado en [docs/pruebas.md](../docs/pruebas.md).
