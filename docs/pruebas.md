# Registro de pruebas

## Entorno y procedimiento

- **Fecha:** 11 de diciembre de 2026.
- **Sistema:** Windows; Python 3.12.10.
- **Integración:** Webhook de n8n Cloud con Gemini. La versión exacta del modelo no quedó registrada.
- **Suite automatizada:** `python -B -m unittest discover -s tests -v`.
- **Interfaz:** iniciar con `python -B -m app.web_server` y abrir `http://127.0.0.1:8000`.
- **Lote público:** las 12 consultas se ejecutaron contra el workflow y sus resultados se guardaron en `data/state.json`. La política local corrigió las derivaciones necesarias en los resultados ya guardados, sin volver a llamar a n8n ni a Gemini.

Las capturas de la carpeta [imagenes_prueba](imagenes_prueba/) se tomaron en el navegador. Las respuestas de la interfaz se mostraron con fixtures basados en los resultados guardados o simulados, para evitar llamadas adicionales a Gemini. El equipo informó que también completó una prueba real exitosa desde el navegador.

## Suite automatizada

| Prueba | Resultado |
|---|---|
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

## Lote público de 12 consultas

El estado esperado se evaluó según la política del proyecto: si una parte depende de información no publicada, disponibilidad futura o aclaración humana, la consulta completa debe quedar `needs_review`.

| ID | Tema | Estado esperado | Estado observado | Fuentes observadas | Resultado |
|---|---|---|---|---|---|
| `consulta_001` | Requisitos previos para Programación Inicial | `resolved` | `resolved` | `cursos` | Aprobada |
| `consulta_002` | Días y horario de Programación Inicial | `resolved` | `resolved` | `calendario` | Aprobada |
| `consulta_003` | Datos para inscribirse | `resolved` | `resolved` | `inscripciones`, `institucion` | Aprobada |
| `consulta_004` | Costo de Programación Inicial | `resolved` | `resolved` | `cursos` | Aprobada |
| `consulta_005` | Requisitos para la constancia digital | `resolved` | `resolved` | `certificaciones` | Aprobada |
| `consulta_006` | Contacto administrativo y atención presencial | `resolved` | `resolved` | `institucion` | Aprobada |
| `consulta_007` | Experiencia previa y horario | `resolved` | `resolved` | `cursos`, `inscripciones`, `calendario` | Aprobada |
| `consulta_008` | Gratuidad y constancia | `resolved` | `resolved` | `cursos`, `certificaciones` | Aprobada |
| `consulta_009` | Inscripción y posible oferta presencial futura | `needs_review` | `needs_review` | `institucion`, `inscripciones`, `cursos`, `calendario` | Aprobada tras aplicar la política local |
| `consulta_010` | Inscripción y pago en cuotas | `needs_review` | `needs_review` | `inscripciones` | Aprobada tras aplicar la política local |
| `consulta_011` | Posibles cursos presenciales en enero | `needs_review` | `needs_review` | `cursos`, `calendario` | Aprobada tras aplicar la política local |
| `consulta_012` | Duración de “el curso”, sin especificar cuál | `needs_review` | `needs_review` | `cursos` | Aprobada |
| **Total** |  | **8 `resolved`, 4 `needs_review`** | **8 `resolved`, 4 `needs_review`** |  | **12/12 estados coinciden** |

La regla local deriva consultas sobre disponibilidad presencial futura y pago en cuotas cuando la respuesta indica que falta información. En consultas múltiples deriva el mensaje completo, mantiene las fuentes y deja `answer` en `null`. El resultado refleja el estado final del procesador; no es una tasa general de exactitud de Gemini.

## Pruebas de interfaz y evidencias

Se comprobó la página inicial, el renderizado de una respuesta y sus fuentes, la derivación a revisión, la visualización de un error HTTP 502 y la presentación móvil en anchos de 320 y 390 píxeles. En ambas medidas no se observó desbordamiento horizontal y el nombre de marca quedó en una sola línea después de ajustar el encabezado móvil.

| Evidencia | Comprobación |
|---|---|
| ![Página inicial](imagenes_prueba/01-inicio.png) | Página inicial cargada |
| ![Respuesta resuelta](imagenes_prueba/02-respuesta-resuelta.png) | Respuesta y fuente visibles |
| ![Derivación a revisión](imagenes_prueba/03-derivacion-revision.png) | Motivo de revisión y fuente visibles |
| ![Error técnico](imagenes_prueba/04-error-tecnico.png) | Mensaje visible ante respuesta HTTP 502 simulada |
| ![Caso 009](imagenes_prueba/06-caso-009-derivada.png) | `consulta_009` derivada para revisión |
| ![Caso 010](imagenes_prueba/07-caso-010-derivada.png) | `consulta_010` derivada para revisión |
| ![Caso 011](imagenes_prueba/08-caso-011-derivada.png) | `consulta_011` derivada para revisión |

Las capturas 06 a 08 muestran el resultado posterior a la corrección. La ejecución inicial de n8n clasificó esos casos como `resolved`; el procesador ahora los deriva y actualiza los registros previos sin repetir llamadas externas.

## Comparación de la mejora de integración

Antes de ajustar la salida de n8n, las 12 respuestas usaban un esquema distinto al que validaba Python y quedaban como errores técnicos. Después, una prueba directa validó el contrato de seis campos y las 12 respuestas del lote pasaron la validación estructural. La ejecución inicial clasificó incorrectamente los casos 009, 010 y 011; la política local ahora los deriva antes de guardarlos o mostrarlos. También corrige esos tres registros ya existentes sin reenviarlos al servicio.

## Limitaciones y acciones

- Alinear las instrucciones del workflow de n8n con la política local y guardar una exportación versionada; el flujo Cloud no se modificó desde el repositorio.
- Registrar la versión del modelo y adjuntar la evidencia de la prueba real realizada por el equipo desde el navegador.
