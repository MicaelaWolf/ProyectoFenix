### Grupo Fénix — Bitácora del proyecto
**Última actualización:** 14 de diciembre de 2026  
**Estado:** Entregable completo (código, flujo n8n, pruebas y documentación)

#### Qué construimos
Armamos un prototipo para responder consultas de estudiantes e interesados del **Centro Horizonte** apoyándonos en `knowledge/knowledge_base.md`. El flujo conecta una entrada por archivos `.txt` (y una interfaz web local) con Python, n8n y Gemini, guardando cada resultado en `data/state.json`.

    Consulta (.txt o Web) -> Python (validación) -> Webhook n8n -> Gemini
                                                                      |
               data/state.json <- Control de política y estado <------+

#### Reparto de tareas y disponibilidad
| Integrante | Rol en el proyecto |
| --- | --- |
| **Pía Silvera** | Seguimiento de bitácora, diseño HTML/CSS/JS de la interfaz y pruebas de pantalla. |
| **Gonzalo Vazquez** | Configuración de n8n, credenciales de Gemini, pruebas de webhook y exportación JSON. |
| **Micaela Vera** | Organización del repositorio, procesador en Python, servidor web y suite `unittest`. |

* **Horarios de reunión acordados:** lunes y jueves de 10:00 a 11:30; coordinación por mensajes los martes.

#### Avance por hitos
| Hito | Estado | Resumen |
| --- | --- | --- |
| 1. Diseñar | Hecho | Definimos alcance, recorrido de datos y política de estados en `docs/diseno.md`. |
| 2. Preparar | Hecho | Verificamos Python, Docker Compose, montaje de `knowledge_base.md` y carpetas base. |
| 3. Construir | Hecho | Programamos `processor.py`, `web_server.py`, la interfaz en `web/` y el flujo en n8n. |
| 4. Integrar | Hecho | Conectamos Python con n8n respetando el JSON de seis campos. |
| 5. Probar | Hecho | Corrimos 10 tests unitarios, las 12 consultas del lote, 3 casos propios y pruebas móviles. |
| 6. Entregar | Hecho | Exportamos `n8n/workflow.json`, limpiamos documentación y armamos `presentacion/README.md`. |

#### Registro de sesiones

##### 1 de diciembre de 2026 — Arranque y alcance
Nos reunimos los tres para organizar el repositorio y revisar el material del starter. Al principio evaluamos sumar canales como WhatsApp o Telegram y una tabla de sedes, pero al contrastar con la especificación técnica vimos que quedaba fuera de alcance y nos enfocamos en resolver bien el flujo principal por archivos y consola. También descartamos una tabla de roles genérica que habíamos generado como borrador y escribimos el reparto real del equipo.

##### 8 de diciembre de 2026 — Diseño e interfaz web
Micaela y Pía avanzamos con `docs/diseno.md` y el prototipo de la interfaz web. En clase discutimos si convenía filtrar preguntas muy cortas o spam desde Python antes de llamar a Gemini; decidimos validar al menos que la consulta no esté vacía ni tenga solo espacios y dejar las reglas de contenido para el flujo principal. Pía armó la primera versión de `web/` y ajustó la vista móvil para que el título no se corte en pantallas de 320 px.
##### 9 de diciembre de 2026 — Flujo en n8n y procesador Python
Gonzalo levantó n8n con Docker Compose, configuró la credencial de Gemini y armó el webhook inicial. Micaela implementó `app/processor.py` con lectura de `inbox/`, guardado atómico de `data/state.json` y `validate_response()`. El principal inconveniente fue que Gemini devolvía el JSON rodeado de texto extra o con nombres de claves en español (`estado`, `respuesta`); ajustamos la salida de n8n para respetar los seis nombres exactos del contrato y descartamos una primera versión de `validate_response()` que no revisaba duplicados en `sources`.

##### 11 de diciembre de 2026 — Integración completa y ajuste de derivaciones
Integramos el servidor web (`app/web_server.py`) escuchando solo en `127.0.0.1:8000` y corrimos el lote completo de 12 consultas. En la primera pasada notamos un problema importante: las consultas `009`, `010` y `011` salían marcadas como `resolved` aunque el texto admitía que no había información sobre clases presenciales en enero o pagos en cuotas. Para resolverlo, agregamos `apply_review_policy()` en `app/processor.py` y actualizamos los registros guardados sin gastar llamadas extra a la API. También eliminamos un `workflow.json` vacío que había quedado de prueba.

##### 14 de diciembre de 2026 — Exportación del workflow y cierre
Exportamos el flujo final a `n8n/workflow.json` con el prompt ya alineado a la política de derivación y volvimos a correr las 12 consultas desde cero contra n8n local: obtuvimos 8 `resolved` y 4 `needs_review` en la primera pasada, y en la segunda corrida las 12 se omitieron correctamente. Al configurar `config.json` desde PowerShell tuvimos un error `JSONDecodeError` porque Windows lo guardó con marca UTF-8 BOM; lo resolvimos escribiéndolo sin BOM y actualizando también `config.example.json`.

#### Comprobaciones de interfaz (11 de diciembre de 2026)
* [x] Encabezado, campo de consulta y botón **Consultar** con bloqueo mientras responde el servidor.
* [x] Validación de consultas vacías antes de enviar la petición.
* [x] Visualización diferenciada para `resolved` (con fuentes), `needs_review` (con motivo) y error HTTP 502.
* [x] Prueba responsiva en 320 px y 390 px sin desbordamiento horizontal.