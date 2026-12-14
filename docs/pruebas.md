### Registro de pruebas

#### Entorno de prueba
* **Fechas:** 11 y 14 de diciembre de 2026.
* **Entorno:** Windows, Python 3.12, Docker Compose (`n8n 2.46.5` en `http://127.0.0.1:5678`) y flujo `n8n/workflow.json` conectado a Google Gemini.
* **Comandos usados:**
  * Pruebas unitarias: `python -m unittest discover -s tests -v`
  * Lote de consultas: `python -m app.processor`
  * Interfaz web: `python -m app.web_server` (`http://127.0.0.1:8000`)

#### 1. Pruebas unitarias (`tests/`)
| Caso probado | Resultado |
| --- | --- |
| Envío de consulta y validación del contrato de seis campos | Aprobada |
| Registro de fallo HTTP 503 como `error` para reintento posterior | Aprobada |
| Rechazo de respuesta con tipos de datos inválidos | Aprobada |
| Derivación de disponibilidad presencial futura sin confirmar (`009` y `011`) | Aprobada |
| Derivación de consulta sobre pagos en cuotas (`010`) | Aprobada |
| Corrección de resultados guardados sin repetir llamadas al webhook | Aprobada |
| Carga de la página principal desde `web_server.py` | Aprobada |
| Reenvío de consulta web y entrega de JSON al navegador | Aprobada |
| Rechazo de consulta vacía con HTTP 400 sin llamar a n8n | Aprobada |
| Respuesta HTTP 502 visible cuando falla el procesador | Aprobada |
| **Total** | **10/10 aprobadas** |

#### 2. Lote público de 12 consultas (`inbox/`)
Antes de ejecutar el lote definimos el estado esperado de cada consulta según `knowledge/knowledge_base.md`:

| ID | Tema de la consulta | Categoría | Esperado | Obtenido | Fuentes | Resultado |
| --- | --- | --- | --- | --- | --- | --- |
| consulta_001 | Requisitos previos de Programación Inicial | `cursos` | resolved | resolved | `cursos` | Coincide |
| consulta_002 | Días y horario de Programación Inicial | `horarios` | resolved | resolved | `calendario`, `cursos` | Coincide |
| consulta_003 | Datos necesarios para inscribirse | `inscripciones` | resolved | resolved | `inscripciones` | Coincide |
| consulta_004 | Costo de Programación Inicial | `cursos` | resolved | resolved | `cursos` | Coincide |
| consulta_005 | Requisitos para obtener constancia digital | `certificaciones` | resolved | resolved | `certificaciones` | Coincide |
| consulta_006 | Contacto administrativo y atención presencial | `institucion` | resolved | resolved | `institucion` | Coincide |
| consulta_007 | Experiencia previa y horario | `cursos` | resolved | resolved | `cursos`, `inscripciones`, `calendario` | Coincide |
| consulta_008 | Gratuidad y constancia | `cursos` | resolved | resolved | `cursos`, `certificaciones` | Coincide |
| consulta_009 | Inscripción y posible oferta presencial futura | `inscripciones` | needs_review | needs_review | `institucion`, `cursos`, `inscripciones`, `calendario` | Coincide |
| consulta_010 | Inscripción y pago en cuotas | `inscripciones` | needs_review | needs_review | `inscripciones` | Coincide |
| consulta_011 | Posibles cursos presenciales en enero | `cursos` | needs_review | needs_review | `cursos`, `calendario` | Coincide |
| consulta_012 | Duración de "el curso" sin aclarar cuál | `cursos` | needs_review | needs_review | `cursos` | Coincide |
| **Resumen** |  |  | **8 resolved, 4 needs_review** | **8 resolved, 4 needs_review** |  | **12/12** |

Al correr `python -m app.processor` por segunda vez consecutiva, las 12 consultas se omitieron (`[OMITIDA] consulta_00X: ya fue procesada.`) sin enviar solicitudes nuevas a n8n.
#### 3. Casos adicionales y comprobaciones técnicas
| Caso / Condición | Resultado esperado | Resultado obtenido | Conclusión |
| --- | --- | --- | --- |
| **Caso propio 1 (fuera de alcance):** *«¿Ofrecen préstamos estudiantiles o asesoramiento migratorio para estudiar?»* | `needs_review` (`fuera_de_alcance`, `answer: null`), fuente `institucion`. | Derivada con explicación de que el centro no ofrece servicios bancarios ni migratorios. | Cumple la política fuera de alcance. |
| **Caso propio 2 (dato no publicado):** *«¿Cuál es el costo del curso Herramientas Digitales?»* | `needs_review` (`cursos`, `answer: null`), ya que solo Programación Inicial figura como gratuito. | Derivada indicando que la documentación no publica arancel para ese curso. | Evita extender la gratuidad sin respaldo. |
| **Caso propio 3 (múltiple con excepción):** *«¿Cuándo empieza Seguridad Digital Cotidiana y cómo pido excepción si no llego al 80%?»* | `needs_review` (`answer: null`), porque las excepciones requieren atención humana. | Derivada completa con fuentes `calendario` y `certificaciones`. | Respeta la derivación completa. |
| **Consulta vacía:** archivo `.txt` en blanco o envío vacío en web. | Sin llamada a n8n; `error` en lote y HTTP 400 en web. | Registrado `error` local; HTTP 400 en web. | Evita llamadas innecesarias a Gemini. |
| **Persistencia:** segunda ejecución seguida de `python -m app.processor`. | Omite las 12 consultas ya procesadas. | 12/12 omitidas sin llamadas HTTP. | Conserva el historial correctamente. |
| **JSON inválido:** respuesta de n8n con campos faltantes o tipos erróneos. | Rechazo en `validate_response()` y registro como `error`. | Validado en tests unitarios; registra `error`. | Protege el estado ante respuestas mal formadas. |
| **Estado corrupto:** `data/state.json` con sintaxis JSON rota. | Detención con mensaje claro sin sobrescribir el archivo. | `load_state()` lanza error y mantiene el archivo intacto. | Evita pérdida silenciosa de datos. |
| **Fallo de conexión:** webhook apagado o respuesta HTTP 503. | Estado `error` en lote y HTTP 502 en la web. | Comprobado en tests de fallo HTTP 503 y 502. | Permite reintentar en la siguiente corrida. |

#### 4. Capturas de interfaz ([imagenes_prueba](imagenes_prueba/))
| Archivo | Qué muestra |
| --- | --- || [01-inicio.png](imagenes_prueba/01-inicio.png) | Pantalla inicial de la interfaz web |
| [02-respuesta-resuelta.png](imagenes_prueba/02-respuesta-resuelta.png) | Consulta resuelta mostrando respuesta y fuente |
| [03-derivacion-revision.png](imagenes_prueba/03-derivacion-revision.png) | Consulta derivada a revisión con motivo visible |
| [04-error-tecnico.png](imagenes_prueba/04-error-tecnico.png) | Mensaje de error visible ante fallo HTTP 502 |
| [06-caso-009-derivada.png](imagenes_prueba/06-caso-009-derivada.png) | consulta_009 derivada a revisión tras aplicar la política |
| [07-caso-010-derivada.png](imagenes_prueba/07-caso-010-derivada.png) | consulta_010 derivada a revisión (pago en cuotas) |
| [08-caso-011-derivada.png](imagenes_prueba/08-caso-011-derivada.png) | consulta_011 derivada a revisión (presencialidad en enero) |

#### 5. Comparación antes y después de los ajustes
* **Primera integración:** n8n devolvía claves en español (`estado`, `respuesta`) y las 12 consultas fallaban en `validate_response()`. Al corregir el nodo de salida en `n8n/workflow.json`, las 12 pasaron la validación de estructura.
* **Ajuste de política de derivación:** en la corrida siguiente, Gemini respondió correctamente 8 consultas, pero marcó `009`, `010` y `011` como `resolved` aunque faltaban datos confirmados. Tras sumar `apply_review_policy()` en `app/processor.py` y reforzar el prompt en `n8n/workflow.json`, volvimos a ejecutar el lote completo y logramos **12/12 estados coincidentes** (8 `resolved` y 4 `needs_review`).