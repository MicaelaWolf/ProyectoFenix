# Grupo Fénix

Prototipo educativo para responder consultas usando Python, n8n, Gemini y una base
de conocimiento.

## Estructura

| Ruta | Contenido |
|---|---|
| `app/` | Procesador Python y cliente HTTP para n8n |
| `web/` | Interfaz web de demostración |
| `tests/` | Pruebas automatizadas del procesador |
| `inbox/` | Consultas de entrada en archivos `.txt` |
| `knowledge/` | Documentación que recibe el workflow |
| `data/` | Estado local de consultas procesadas |
| `docs/` | Diseño, bitácora y pruebas del proyecto |
| `n8n/` | Notas de integración y futura exportación del workflow |
| `presentacion/` | Material de presentación |

## Ejecutar la web conectada

Primero crea `config.json` a partir de `config.example.json` si aún no existe. Luego,
desde la raíz del proyecto, inicia el servidor del procesador:

```text
python -m app.web_server
```

Abre `http://127.0.0.1:8000` y envía una consulta. La web llama al endpoint local
`/api/ask`; Python agrega el identificador y la documentación, consulta el Webhook
de n8n, valida su respuesta y la devuelve a la página. El servidor escucha solo en
la computadora local. Deténlo con `Ctrl+C`.

## Procesar consultas con n8n

En PowerShell, desde la raíz del proyecto, crea la configuración local:

```powershell
Copy-Item config.example.json config.json
```

Cuando el workflow publicado devuelva el contrato esperado, ejecuta:

```text
python -m app.processor
```

El procesador envía un `POST` con `id`, `consulta` y `documentacion`. Los resultados y errores de las consultas de `inbox/` se guardan en `data/state.json`;
las consultas con error pueden reintentarse en una ejecución posterior. Las preguntas
enviadas desde la web se procesan inmediatamente y no se agregan al estado del lote.
Consulta [n8n/README.md](n8n/README.md) para el contrato del Webhook.

## Pruebas

Las pruebas usan respuestas simuladas y no llaman a Gemini:

```text
python -m unittest discover -s tests -v
```

## Documentación

- [Diseño](docs/diseno.md)
- [Bitácora](docs/bitacora.md)
- [Registro de pruebas](docs/pruebas.md)
