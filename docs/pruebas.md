### Registro de pruebas

#### Entorno y procedimiento
* **Fechas de ejecución:** 11 y 14 de diciembre de 2026.
* **Sistema:** Windows; Python 3.12 / 3.15; Docker Compose con n8n local (`[http://127.0.0.1:5678/webhook/centro-horizonte-consulta](http://127.0.0.1:5678/webhook/centro-horizonte-consulta)`) y workflow versionado en `n8n/workflow.json` conectado a Google Gemini.
* **Suite automatizada:** `python -m unittest discover -s tests -v`.
* **Procesamiento por lotes:** `python -m app.processor` (primera ejecución sobre `inbox/` y segunda ejecución consecutiva para verificar persistencia idempotente).
* **Interfaz web:** iniciar con `python -m app.web_server` y abrir `[http://127.0.0.1:8000](http://127.0.0.1:8000)`.

Las capturas de [imagenes_prueba](imagenes_prueba/) se tomaron en el navegador durante las pruebas de interfaz y validación del lote.

---

#### Suite automatizada
| Prueba | Resultado |
| --- | --- |
| Envío del payload y validación de respuesta | Aprobada |
| Registro de fallo HTTP 503 para reintento | Aprobada |
| Rechazo de tipos inválidos en la respuesta | Aprobada |
| Derivación de disponibilidad presencial futura sin confirmar (009 y 011) | Aprobada |
| Derivación de consulta de pago en cuotas sin información (010) | Aprobada |
| Corrección de resultados guardados sin llamar nuevamente al Webhook | Aprobada |
| Servir la página desde el servidor local | Aprobada |
| Reenvío de la consulta y entrega de respuesta al navegador | Aprobada |
| Rechazo de consulta vacía sin llamar al procesador | Aprobada |
| Conversión de fallo del procesador en HTTP 502 visible | Aprobada |
| **Total** | **10/10 aprobadas** |

---

#### Lote público de 12 consultas
El estado esperado se definió previamente según la política del proyecto: si una parte depende de información no publicada, disponibilidad futura o aclaración humana, la consulta completa debe quedar `needs_review`.

| ID | Tema | Categoría observada | Estado esperado | Estado observado | Fuentes observadas | Resultado |
| --- | --- | --- | --- | --- | --- | --- |
| consulta_001 | Requisitos previos para Programación Inicial | `cursos` | resolved | resolved | `cursos` | Aprobada |
| consulta_002 | Días y horario de Programación Inicial | `horarios` | resolved | resolved | `calendario`, `cursos` | Aprobada |
| consulta_003 | Datos para inscribirse | `inscripciones` | resolved | resolved | `inscripciones` | Aprobada |
| consulta_004 | Costo de Programación Inicial | `cursos` | resolved | resolved | `cursos` | Aprobada |
| consulta_005 | Requisitos para la constancia digital | `certificaciones` | resolved | resolved | `certificaciones` | Aprobada |
| consulta_006 | Contacto administrativo y atención presencial | `institucion` | resolved | resolved | `institucion` | Aprobada |
| consulta_007 | Experiencia previa y horario | `cursos` | resolved | resolved | `cursos`, `inscripciones`, `calendario` | Aprobada |
| consulta_008 | Gratuidad y constancia | `cursos` | resolved | resolved | `cursos`, `certificaciones` | Aprobada |
| consulta_009 | Inscripción y posible oferta presencial futura | `inscripciones` | needs_review | needs_review | `institucion`, `cursos`, `inscripciones`, `calendario` | Aprobada |
| consulta_010 | Inscripción y pago en cuotas | `inscripciones` | needs_review | needs_review | `inscripciones` | Aprobada |
| consulta_011 | Posibles cursos presenciales en enero | `cursos` | needs_review | needs_review | `cursos`, `calendario` | Aprobada |
| consulta_012 | Duración de “el curso”, sin especificar cuál | `cursos` | needs_review | needs_review | `cursos` | Aprobada |
| **Total** |  |  | **8 `resolved`, 4 `needs_review`** | **8 `resolved`, 4 `needs_review`** |  | **12/12 estados coinciden** |

En la segunda ejecución consecutiva de `python -m app.processor`, las 12 consultas fueron omitidas con `[OMITIDA] consulta_00X: ya fue procesada.` sin realizar nuevas llamadas al Webhook.

---

#### Casos adicionales y comprobaciones técnicas
| Caso / Condición probada | Resultado esperado previo | Resultado obtenido | Conclusión |
| --- | --- | --- | --- |
| **Caso adicional 1 (fuera de alcance):** *«¿Ofrecen préstamos estudiantiles o asesoramiento migratorio para estudiar?»* | `needs_review` (`fuera_de_alcance`, `answer: null`), citando `institucion`. | Derivada a revisión (`needs_review`) indicando que no se ofrecen servicios bancarios ni migratorios. | Cumple la política ante temas excluidos. |
| **Caso adicional 2 (dato no publicado):** *«¿Cuál es el costo del curso Herramientas Digitales?»* | `needs_review` (`cursos`, `answer: null`), porque la base indica gratuidad solo para Programación Inicial. | Derivada a revisión (`needs_review`) indicando que no hay arancel publicado para ese curso. | Evita inferir gratuidad sin respaldo explícito. |
| **Caso adicional 3 (múltiple con gestión excepcional):** *«¿Cuándo empieza Seguridad Digital Cotidiana y cómo pido excepción si no llego al 80%?»* | `needs_review` (`answer: null`), por requerir atención humana (`certificaciones`). | Derivada completa (`needs_review`) con fuentes `calendario` y `certificaciones`. | Respeta la regla de derivar el conjunto completo. |
| **Consulta vacía:** archivo `.txt` vacío o envío en blanco desde la web. | Sin llamada a n8n; `error` en lote y HTTP 400 en web. | Registrado `error` sin llamada HTTP; HTTP 400 en web. | Previene llamadas innecesarias a Gemini. |
| **Persistencia entre ejecuciones:** segunda corrida de `python -m app.processor`. | Omite las 12 consultas finalizadas sin reenviar. | 12/12 omitidas (`[OMITIDA] ... ya fue procesada`). | Persistencia idempotente verificada. |
| **Contrato JSON inválido:** respuesta con tipos erróneos o campos faltantes. | Rechazo en `validate_response()` y estado `error`. | Validado en `test_rejects_malformed_response_field_types`. | Protege frente a salidas mal formadas. |
| **Archivo de estado corrupto:** `data/state.json` con JSON roto. | Detención controlada sin sobrescribir el archivo. | `load_state()` informa el error y preserva el archivo. | Evita pérdida silenciosa de datos. |
| **Fallo de conexión con n8n:** Webhook caído o HTTP 503. | Estado `error` en lote; HTTP 502 visible en web. | Verificado en tests de fallo HTTP 503 y 502. | Permite reintento en ejecuciones posteriores. |

---

#### Pruebas de interfaz y evidencias
Se comprobó la página inicial, el renderizado de una respuesta y sus fuentes, la derivación a revisión, la visualización de error HTTP 502 y la presentación móvil en 320 px y 390 px sin desbordamiento horizontal.

| Evidencia | Comprobación |
| --- | --- || [01-inicio.png](imagenes_prueba/01-inicio.png) | Página inicial cargada |
| [02-respuesta-resuelta.png](imagenes_prueba/02-respuesta-resuelta.png) | Respuesta y fuente visibles |
| [03-derivacion-revision.png](imagenes_prueba/03-derivacion-revision.png) | Motivo de revisión y fuente visibles |
| [04-error-tecnico.png](imagenes_prueba/04-error-tecnico.png) | Mensaje visible ante respuesta HTTP 502 simulada |
| [06-caso-009-derivada.png](imagenes_prueba/06-caso-009-derivada.png) | Vista móvil responsiva (320 px / 390 px) |
| [07-caso-010-derivada.png](imagenes_prueba/07-caso-010-derivada.png) | consulta_009 derivada para revisión |
| [08-caso-011-derivada.png](imagenes_prueba/08-caso-011-derivada.png) | consulta_010 derivada para revisión |
| [README.md](imagenes_prueba/README.md) | consulta_011 derivada para revisión |

---

#### Comparación de la mejora de integración
Antes de ajustar la salida de n8n, las 12 respuestas usaban un esquema distinto al esperado (`estado`, `respuesta`) y quedaban en `error`. Tras estandarizar el nodo de salida en `n8n/workflow.json`, las 12 respuestas pasaron la validación estructural.

En una segunda iteración, la ejecución inicial clasificó `009`, `010` y `011` como `resolved` pese a tratarse de disponibilidad presencial futura no confirmada y pagos en cuotas. Al incorporar la política local en `app/processor.py` y alinear el prompt en `n8n/workflow.json`, se repitió la evaluación logrando **12/12 estados coincidentes** desde la primera corrida (8 `resolved` y 4 `needs_review`).

---

#### Limitaciones y acciones realizadas
* **Alineación y versionado del workflow:** completado mediante `n8n/workflow.json` con prompt actualizado y validado en Docker local.
* **Control de codificación:** `config.json` y documentación estandarizados en UTF-8 sin BOM.