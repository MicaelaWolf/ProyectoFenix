### Grupo Fénix
**Bitácora del proyecto**  
Registro de objetivos, acuerdos, decisiones técnicas y avances del chatbot.  
**Última actualización:** 14 de diciembre de 2026  
**Estado general:** Finalizado — integración, pruebas y documentación completadas

---

#### ¿Qué construimos?
Un prototipo de chatbot conectado a una **base de conocimientos** (`knowledge/knowledge_base.md`) para responder de forma clara y fundamentada las consultas de posibles alumnos, estudiantes actuales y personas interesadas en el **Centro Horizonte**.

##### Ejemplos de consultas atendidas
* ¿Cómo contacto al área administrativa?
* ¿Habrá cursos presenciales en enero? *(Derivada a revisión por falta de confirmación oficial).*
* ¿Qué cursos y requisitos ofrecen?
* ¿Hay disponibilidad o modalidad presencial futura? *(Derivada a revisión).*
* ¿Se puede pagar en cuotas? *(Derivada a revisión).*

---

#### Flujo implementado

    Consulta (.txt o Web) → Procesador Python → Webhook n8n → Gemini + Base de conocimientos
                                                                           ↓
                            Persistencia (data/state.json) ← Validación y política local

1. Recibir la consulta desde archivos `.txt` en `inbox/` (lotes) o desde la interfaz web local (`[http://127.0.0.1:8000](http://127.0.0.1:8000)`).
2. Preparar el payload JSON (`id`, `consulta`, `documentacion`) y enviarlo por `HTTP POST` al Webhook de n8n.
3. Evaluar la consulta con Gemini utilizando exclusivamente el contenido de `knowledge/knowledge_base.md`.
4. Validar en Python el contrato de seis campos (`id`, `category`, `status`, `answer`, `reason`, `sources`) y aplicar la política local de derivación.
5. Registrar en `data/state.json` el estado final (`resolved`, `needs_review` o `error`).

---

#### Tecnologías y componentes
| Componente | Uso implementado |
| --- | --- |
| Markdown (`knowledge_base.md`) | Base de conocimientos institucional estructurada por secciones. |
| Python (`app/`) | Procesamiento de consultas, cliente HTTP, validación de contrato, política local y servidor web. |
| n8n (`n8n/workflow.json`) | Orquestación del Webhook y conexión con la API de Google Gemini. |
| Gemini | Interpretación de consultas y generación de respuestas estructuradas en JSON. |
| JSON (`data/state.json`) | Persistencia de estados y resultados del lote de consultas. |
| HTML / CSS / JS (`web/`) | Interfaz web local para consultas interactivas en tiempo real. |

---

#### Responsabilidades
| Responsable | Tarea |
| --- | --- |
| **Pía Silvera** | Mantenimiento de la bitácora, diseño de interfaz web y ejecución de pruebas visuales. |
| **Gonzalo Vazquez** | Configuración, ajuste de prompts y exportación del workflow en n8n. |
| **Micaela Vera** | Organización del repositorio, redacción técnica y programación del núcleo en Python y tests. |
| **Todo el equipo** | Revisión de la base de conocimientos, validación del lote de 12 consultas y pruebas integrales. |

---

#### Disponibilidad para reuniones
| Día / horario | Disponibilidad acordada |
| --- | --- |
| Lunes y jueves, 10:00–11:30 | Disponible |
| Martes | Coordinación asincrónica / reuniones puntuales de integración |
| Miércoles, viernes y sábado | No disponible |
| 13:00–16:00 | No disponible |

---

#### Hitos de desarrollo
| Estado | Hito | Objetivo |
| --- | --- | --- |
| Completado | **1. Diseñar** | Definir alcance, usuarios, consultas y flujo de atención (`docs/diseno.md`). |
| Completado | **2. Preparar** | Organizar base de conocimientos, consultas de `inbox/` y estructura del repositorio. |
| Completado | **3. Construir** | Implementar procesador Python, validación, interfaz web y workflow en n8n. |
| Completado | **4. Integrar** | Conectar Python, n8n y Gemini cumpliendo el contrato JSON de seis campos. |
| Completado | **5. Probar** | Validar suite unitaria (10/10), lote público (12/12), casos adicionales, persistencia e interfaz. |
| Completado | **6. Entregar** | Documentar resultados, versionar el workflow y preparar la presentación final. |

---

#### Registro de trabajo

##### Sesión del 1 de diciembre de 2026
* **Participantes:** Pía Silvera, Gonzalo Vazquez y Micaela Vera.
* **Propósito:** Primera reunión de organización.
* **Cambios realizados:** Creación del repositorio, estructuración inicial de carpetas y comienzo de la documentación.
* **Decisiones:** Reparto de responsabilidades, horarios de reunión y definición del objetivo del prototipo.
* **Dificultades:** Ninguna.
* **Uso de IA o ayuda externa:** Consulta a los docentes sobre alcance y diseño esperado.
* **Material descartado:** Ninguno.
* **Próximos pasos:** Completar `docs/diseno.md` y preparar la estructura base del código.

##### Sesión del 8 de diciembre de 2026
* **Participantes:** Micaela Vera y Pía Silvera.
* **Propósito:** Redacción de `docs/diseno.md`, bitácora y prototipado web.
* **Cambios realizados:** Se completaron problema, alcance, recorrido y decisiones en `docs/diseno.md`. Pía creó la interfaz inicial en HTML, CSS y JS.
* **Decisiones:** Definir estados (`resolved`, `needs_review`, `error`) y derivación completa ante preguntas múltiples parcialmente no resolubles.
* **Dificultades:** Ajuste de organización del trabajo y adaptación móvil.
* **Uso de IA o ayuda externa:** Consulta de guía para estados de procesamiento y boceto inicial de interfaz.
* **Material descartado:** Borrador genérico de IA para la tabla de roles, reemplazado por los roles reales del equipo.
* **Próximos pasos:** Configurar n8n e implementar `app/processor.py`.

##### Sesión del 9 de diciembre de 2026
* **Participantes:** Gonzalo Vazquez y Micaela Vera.
* **Propósito:** Configuración del workflow en n8n y programación de `app/processor.py`.
* **Cambios realizados:** Gonzalo configuró Webhook y Gemini en n8n. Micaela programó lectura, envío, validación y persistencia en `app/processor.py`.
* **Decisiones:** Validaciones estrictas de tipos y rechazo de consultas vacías.
* **Dificultades:** Limpiar envoltorios de texto en la salida JSON de Gemini.
* **Uso de IA o ayuda externa:** Revisión de especificación técnica y de `validate_response()`.
* **Material descartado:** Primera versión simplificada de `validate_response()` que no validaba elementos de `sources`.
* **Próximos pasos:** Integrar Python con n8n y probar el lote de 12 consultas.

##### Sesión del 11 de diciembre de 2026
* **Participantes:** Pía Silvera, Gonzalo Vazquez y Micaela Vera.
* **Propósito:** Integrar procesador, n8n e interfaz web; ordenar el repositorio y ejecutar pruebas.
* **Cambios realizados:** Organización en `app/`, `web/` y `tests/`; conexión de `app/web_server.py`; actualización de documentación.
* **Decisiones:** Webhook detrás de Python, servidor en `127.0.0.1` y contrato de seis campos. Las consultas web no alteran `data/state.json`.
* **Dificultades:** n8n inicialmente devolvía claves en español; se ajustó el nodo de salida al contrato.
* **Pruebas y resultados:** Se agregó política local para derivar `009`, `010` y `011`; suite unitaria 10/10 aprobadas; lote 12/12 coincidente (8 `resolved`, 4 `needs_review`); interfaz verificada en 320 px y 390 px.
* **Uso de IA o ayuda externa:** Apoyo en depuración de servidor web, tests unitarios y contrato JSON.
* **Material descartado:** Archivo `workflow.json` vacío inicial.
* **Próximos pasos:** Exportar el workflow funcional a `n8n/workflow.json` y probar en Docker local.

##### Sesión del 14 de diciembre de 2026
* **Participantes:** Pía Silvera, Gonzalo Vazquez y Micaela Vera.
* **Propósito:** Versionar `n8n/workflow.json`, ejecutar lote local en Docker y cerrar documentación.
* **Cambios realizados:** Exportación de `n8n/workflow.json` alineado a la política local, configuración de `config.json` en UTF-8 sin BOM, ejecución exitosa de 10/10 tests y 12/12 consultas en Docker local, y cierre de `docs/diseno.md` (Uso responsable de IA) y `docs/pruebas.md`.
* **Decisiones:** Mantener doble resguardo (prompt en `n8n/workflow.json` + política local en `app/processor.py`).
* **Dificultades:** PowerShell 5.1 guardó `config.json` con BOM; corregido escribiendo en UTF-8 sin BOM.
* **Uso de IA o ayuda externa:** Revisión integral de consistencia documental y técnica.
* **Material descartado:** Ninguno.
* **Próximos pasos:** Defensa del proyecto.

---

#### Autovalidación de la interfaz
**Fecha:** 11 de diciembre de 2026
* [x] Barra de navegación superior y encabezado de marca implementados.
* [x] Botón **Consultar** con estados de interacción y bloqueo durante carga.
* [x] Validación de consultas vacías antes de enviar al servidor.
* [x] Tarjetas diferenciadas para respuesta resuelta, revisión y error técnico.
* [x] Renderización y contraste verificados en escritorio y en móvil (320 px y 390 px).