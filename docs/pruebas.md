# Registro de pruebas

## Entorno y reproducción

- **Fechas registradas:** 11 y 14 de diciembre de 2026.
- **Entorno local:** Windows, Python 3.12 y Docker Compose con n8n 2.46.5.
- **Comandos:**

```powershell
python -m unittest discover -s tests -v
python -m app.processor
python -m app.web_server
```

La suite unitaria simula respuestas de n8n. Para ejecutar el lote o la web se
requiere n8n activo, credenciales de Gemini configuradas y `config.json` basado
en `config.example.json`.

## Pruebas automatizadas

| Caso | Resultado |
|---|---|
| Envío de consulta y validación del contrato de seis campos | Aprobada |
| Registro de fallo HTTP 503 como `error` para reintento posterior | Aprobada |
| Rechazo de tipos inválidos en la respuesta | Aprobada |
| Derivación de disponibilidad presencial futura (009 y 011) | Aprobada |
| Derivación de consulta de cuotas (010) | Aprobada |
| Corrección de resultados guardados sin repetir llamadas | Aprobada |
| Carga de la página principal | Aprobada |
| Reenvío de consulta web y entrega del JSON | Aprobada |
| Consulta vacía rechazada con HTTP 400 sin llamar a n8n | Aprobada |
| Error del procesador visible como HTTP 502 | Aprobada |
| **Total** | **10/10 aprobadas** |

## Conjunto público de 12 consultas

Los estados esperados se definieron según `knowledge/knowledge_base.md` y la
política del proyecto. El 14 de diciembre se reportó una ejecución completa con
8 `resolved` y 4 `needs_review`; una segunda ejecución omitió las 12 ya
finalizadas.

| ID | Tema | Categoría | Esperado | Obtenido | Fuentes principales | Resultado |
|---|---|---|---|---|---|---|
| `consulta_001` | Requisitos previos de Programación Inicial | `cursos` | `resolved` | `resolved` | `cursos` | Coincide |
| `consulta_002` | Días y horario de Programación Inicial | `horarios` | `resolved` | `resolved` | `calendario`, `cursos` | Coincide |
| `consulta_003` | Datos para inscribirse | `inscripciones` | `resolved` | `resolved` | `inscripciones` | Coincide |
| `consulta_004` | Costo de Programación Inicial | `cursos` | `resolved` | `resolved` | `cursos` | Coincide |
| `consulta_005` | Requisitos de la constancia digital | `certificaciones` | `resolved` | `resolved` | `certificaciones` | Coincide |
| `consulta_006` | Contacto administrativo y atención presencial | `institucion` | `resolved` | `resolved` | `institucion` | Coincide |
| `consulta_007` | Experiencia previa y horario | `cursos` | `resolved` | `resolved` | `cursos`, `inscripciones`, `calendario` | Coincide |
| `consulta_008` | Gratuidad y constancia | `cursos` | `resolved` | `resolved` | `cursos`, `certificaciones` | Coincide |
| `consulta_009` | Inscripción y posible oferta presencial futura | `inscripciones` | `needs_review` | `needs_review` | `institucion`, `cursos`, `inscripciones`, `calendario` | Coincide |
| `consulta_010` | Inscripción y pago en cuotas | `inscripciones` | `needs_review` | `needs_review` | `inscripciones` | Coincide |
| `consulta_011` | Posibles cursos presenciales en enero | `cursos` | `needs_review` | `needs_review` | `cursos`, `calendario` | Coincide |
| `consulta_012` | Duración de un curso no especificado | `cursos` | `needs_review` | `needs_review` | `cursos` | Coincide |
| **Total** |  |  | **8 `resolved`, 4 `needs_review`** | **8 `resolved`, 4 `needs_review`** |  | **12/12** |

## Tres casos adicionales

| Caso | Resultado esperado | Resultado reportado | Evaluación |
|---|---|---|---|
| Préstamos estudiantiles o asesoramiento migratorio | `needs_review`, fuente `institucion` | Derivado: el centro no ofrece esos servicios | Cumple |
| Costo de Herramientas Digitales | `needs_review`, fuente `cursos` | Derivado: no hay arancel publicado | Cumple |
| Inicio de Seguridad Digital Cotidiana y excepción al requisito de constancia | `needs_review`, fuentes `calendario`, `certificaciones` | Derivó la consulta completa | Cumple |

## Comprobaciones técnicas adicionales

| Condición | Resultado |
|---|---|
| Segunda ejecución del lote | Las 12 consultas finalizadas se omitieron sin nuevas solicitudes. |
| Respuesta de n8n con estructura/tipos inválidos | Rechazada por `validate_response()` y registrada como `error`. |
| Archivo de estado con JSON corrupto | `load_state()` informa el error y no sobrescribe el archivo. |
| Error HTTP 503 del Webhook | Registrado como error del lote; la interfaz lo presenta como HTTP 502. |
| Consulta vacía | No se envía al Webhook; se registra el error del lote o se devuelve HTTP 400 en la web. |
| Rama del nodo de n8n que responde HTTP 500 | **No probada.** |

## Interfaz y evidencias

Se reportaron comprobaciones de vista móvil a 320 y 390 píxeles, sin
desbordamiento horizontal. Las capturas se renderizaron con fixtures y resultados
guardados o simulados; no constituyen por sí solas una ejecución nueva de Gemini.

| Evidencia | Comprobación |
|---|---|
| ![Página inicial](imagenes_prueba/01-inicio.png) | Página inicial |
| ![Respuesta resuelta](imagenes_prueba/02-respuesta-resuelta.png) | Respuesta y fuente |
| ![Derivación](imagenes_prueba/03-derivacion-revision.png) | Motivo y fuente de revisión |
| ![Error técnico](imagenes_prueba/04-error-tecnico.png) | Error HTTP 502 simulado |
| ![Caso 009](imagenes_prueba/06-caso-009-derivada.png) | Consulta completa derivada |
| ![Caso 010](imagenes_prueba/07-caso-010-derivada.png) | Pago en cuotas derivado |
| ![Caso 011](imagenes_prueba/08-caso-011-derivada.png) | Disponibilidad futura derivada |

## Comparación antes y después

En la primera integración, n8n usaba claves distintas a las que esperaba Python,
por lo que las respuestas no pasaban la validación estructural. Tras ajustar el
formato, se validó el contrato de seis campos. Después, se detectó que 009, 010 y
011 se clasificaban como `resolved` pese a admitir falta de información. Se
añadió `apply_review_policy()` y se reforzó el workflow; la repetición reportada
del conjunto completo dio 12/12 estados esperados. La regla local también corrigió
los resultados guardados sin reenviar esas consultas.

## Ejecuciones de n8n reportadas el 11 de diciembre

Pía informó que la IA de n8n probó en un borrador cuatro escenarios que debían
devolver `needs_review` (oferta futura, cuotas, cursos presenciales en enero y
curso ambiguo) y uno `resolved` (requisitos previos de Programación Inicial).
Esas consultas se solapan con el lote público. La rama HTTP 500 del nodo de error
no se probó. Estas pruebas del borrador Cloud son distintas de la ejecución local
con Docker descrita arriba; la producción Cloud no se debe asumir actualizada por
la exportación local.

## Límites de la evidencia

- La versión exacta de Gemini no quedó registrada.
- Las capturas de interfaz usan fixtures y no sustituyen los resultados crudos del
  Webhook.
- La rama del nodo de error HTTP 500 sigue sin probarse.
