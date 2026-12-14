# Grupo Fénix

> **Bitácora del proyecto**  
> Registro de objetivos, acuerdos, decisiones técnicas y avances del chatbot.

**Última actualización:** 14 de diciembre de 2026  
**Estado general:** En etapa de integración y pruebas

---

## ¿Qué estamos construyendo?

Un chatbot conectado a una **base de conocimientos** para responder de forma clara y humanizada las consultas de posibles clientes, alumnos actuales y padres.

### Ejemplos de consultas

- ¿Cómo contacto al área administrativa?
- ¿Habrá cursos presenciales en enero?
- ¿Qué carreras ofrecen?
- ¿Cuál es la edad mínima para inscribirse?
- ¿Hay disponibilidad en el grupo que me interesa? ¿En qué fecha?
- ¿Dónde queda la institución? *(Consulta considerada; por ahora no se incluirá una tabla de ubicaciones.)*

La base de conocimientos podrá ampliarse con nuevas preguntas y respuestas.

---

## Flujo previsto

```text
Consulta → Procesamiento → Base de conocimientos → Respuesta
                                      ↓
                         Derivación a una persona
```

1. Recibir la consulta desde el chatbot. Telegram, correo electrónico y WhatsApp podrían agregarse más adelante, si hay tiempo.
2. Procesar el mensaje con Python y JSON, organizando los datos de entrada y salida.
3. Separar las preguntas cuando el mensaje contenga más de una.
4. Buscar y responder usando la base de conocimientos y Gemini para elaborar una respuesta humanizada.
5. Incluir en las respuestas la edad mínima de 16 años y, cuando corresponda, la disponibilidad del grupo según la fecha o el grupo de interés.
6. Derivar al área administrativa si no se encuentra una respuesta clara o generar un ticket para un operador.
7. Ante un error técnico, generar un documento interno que detalle el incidente.

Está previsto consultar otros recursos si la base de conocimientos no alcanza, pero aún falta definir cuáles y en qué condiciones.

---

## Tecnologías y componentes

| Componente | Uso previsto |
|---|---|
| Archivo de texto | Fuente inicial para organizar la base de conocimientos. |
| Python | Procesar las consultas y preparar los datos de entrada y salida. |
| n8n | Coordinar las partes del proyecto y el flujo de información. |
| Gemini | Interpretar las consultas y elaborar las respuestas. |
| JSON | Estructurar e intercambiar los datos. |
| Datos tabulares | Organizar información de estudiantes y cursos; la estructura y el almacenamiento están por definir. |

**Secuencia técnica anotada:** archivo de texto → Python → n8n → Gemini → Python → JSON.

La consulta de ubicaciones mediante una tabla queda fuera del alcance por ahora.

---

## Criterios para atender consultas

- Considerar como usuarios posibles clientes, alumnos actuales y padres.
- Permitir varias preguntas en un mismo mensaje y separarlas antes de responder.
- Evaluar cómo manejar preguntas incompletas o cortadas, mensajes con muchas preguntas y consultas ambiguas.
- Investigar cómo detectar y filtrar spam, preguntas falsas y mensajes en otros idiomas; evaluar alternativas y bibliotecas de Python antes de decidir.
- No inventar respuestas si la información disponible es insuficiente: ofrecer el contacto administrativo o derivar el caso a un operador.

---

## Responsabilidades

| Responsable | Tarea |
|---|---|
| **Pía** | Responsable principal de mantener esta bitácora. |
| **Gonzalo** | Diseño del proyecto. |
| **Micaela** | Organización y redacción del repositorio. |
| **Todo el equipo** | Revisar la base de conocimientos y las preguntas actuales. |

El trabajo se distribuye entre los integrantes para avanzar en distintas partes del proyecto. Se registran tanto las actividades individuales como las sesiones grupales.

Los cambios y decisiones importantes deben compartirse con el resto del equipo para facilitar la integración y mantener la coherencia del proyecto. Los integrantes revisarán los avances de sus compañeros cuando sea necesario.

---

## Disponibilidad para reuniones

| Día / horario | Disponibilidad indicada |
|---|---|
| Lunes y jueves, 10:00–11:30 | Disponible |
| Miércoles, viernes y sábado | No disponible |
| 13:00–16:00 | No disponible |
| Martes | Por confirmar |

---

## Hitos de desarrollo

Estado según la evidencia registrada al 14 de diciembre de 2026:

| Estado | Hito | Objetivo |
|---|---|---|
| Completado | **1. Diseñar** | Definir el alcance, los usuarios, las consultas y el flujo de atención. |
| Completado | **2. Preparar** | Organizar la base de conocimientos, los datos y el repositorio. |
| Completado | **3. Construir** | Implementar el procesamiento y los componentes del chatbot. |
| En curso | **4. Integrar** | Conectar las tecnologías y los canales incluidos en el alcance. |
| En curso | **5. Probar** | Validar consultas normales, múltiples, incompletas, ambiguas, spam y en otros idiomas; revisar derivaciones e incidentes. |
| Pendiente | **6. Entregar** | Documentar el funcionamiento y presentar la solución. |

La integración inicial y la aplicación local están implementadas. La actualización
reciente del workflow de n8n sigue registrada como borrador; no hay una exportación
versionada ni evidencia de que se haya publicado. Las pruebas tampoco cubren aún
todos los escenarios de la consigna.

---

## Registro de trabajo

### Sesión del 1 de diciembre de 2026

- **Participantes:** Todo el equipo.
- **Propósito:** Primera reunión.
- **Cambios realizados:** Creación del repositorio, estructuración y comienzo de la documentación.
- **Decisiones:** Reparto de tareas, horarios de reunión y objetivo del proyecto.
- **Dificultades:** Ninguna.
- **Uso de la IA o ayuda externa:** Consulta a los profesores sobre el diseño del proyecto.
- **Material descartado:** Ninguno.
- **Próximos pasos:** Terminar documentación y preparar la estructura del programa.

### Sesión del 8 de diciembre de 2026

- **Participantes:** Micaela Vera.
- **Propósito:** Redacción del documento `docs/diseno.md`.
- **Cambios realizados:** Se completaron el problema, el alcance, el recorrido de una consulta y las decisiones de diseño.
- **Decisiones:** Correspondientes a la tarea 0.
- **Dificultades:** Hubo dificultad en el apartado de organización del trabajo.
- **Uso de IA o ayuda externa:** Se consultó el material guía para los estados de procesamiento.
- **Material descartado:** Se intentó usar IA para redactar la organización del trabajo, pero el resultado fue descartado por falta de información y utilidad.
- **Próximos pasos:** Arreglar la bitácora y el README y preparar y verificar el entorno.

---

- **Participantes:** Pía Silvera
- **Propósito:** Bitácora y página web.
- **Cambios realizados:** Creación de html, css y js.
- **Decisiones:**
- **Dificultades:**
- **Uso de IA o ayuda externa:**
- **Material descartado:**
- **Próximos pasos:** Configurar n8n

### Sesión del 9 de diciembre de 2026

- **Participantes:** Gonzalo Vazquez
- **Propósito:** Configuración del n8n.
- **Cambios realizados:**
- **Decisiones:**
- **Dificultades:**
- **Uso de IA o ayuda externa:**
- **Material descartado:**
- **Próximos pasos:** Configuración del `processor.py`.

---

- **Participantes:** Micaela Vera.
- **Propósito:** Programación de `processor.py`
- **Cambios realizados:** Creación de 7 funciones y una octava para cordinar las anteriores.
- **Decisiones:** Conectar `processor.py` con `config.json` y `http_client.py`. Añadir verificaciones para no tener preguntas en blanco.
- **Dificultades:** Ninguna.
- **Uso de IA o ayuda externa:** Comprobación con la IA para cumplir con la especificación tecnica del proyecto.
- **Material descartado:** Mi propia respuesta fue insuficiente, por lo que me quedé con las correcciones de la IA en la función `validate_response()`.
- **Próximos pasos:** Probar el programa junto a la conexión n8n.

---

### Sesión del 11 de diciembre de 2026

- **Participantes:** Equipo de Proyecto Fénix; completar los integrantes presentes.
- **Propósito:** Integrar el procesador Python, el workflow de n8n y la interfaz web; ordenar el repositorio y probar el flujo.
- **Cambios realizados:** Se organizó el código en `app/`, `web/` y `tests/`. Se conectó el formulario a un servidor Python local que reenvía consultas a n8n, valida la respuesta y muestra el texto, el estado y las fuentes. Se actualizaron el README y las notas de integración.
- **Decisiones:** Mantener el Webhook detrás del procesador Python, escuchar solo en `127.0.0.1` y conservar el contrato de seis campos (`id`, `category`, `status`, `answer`, `reason`, `sources`). Las consultas enviadas desde la web se procesan inmediatamente; no se agregan al estado del lote de `inbox/`.
- **Dificultades:** Al principio, n8n devolvía un formato distinto al esperado (`id`, `estado`, `respuesta`, `preguntas_sin_respuesta`), por lo que las respuestas no pasaban la validación. Se ajustó el workflow y se verificó que el Webhook devolviera el contrato requerido.
- **Pruebas y resultados:** Una consulta directa de prueba al Webhook cumplió el contrato. La primera ejecución del lote clasificó las consultas 009, 010 y 011 como resueltas aunque faltaba información para confirmar disponibilidad futura o pagos en cuotas. Se añadió una política local que deriva esos casos completos y actualiza resultados ya guardados sin repetir llamadas a n8n. La suite automatizada quedó en 10/10 aprobadas; los 12 estados del lote coinciden con la política (8 `resolved`, 4 `needs_review`). Se verificaron los estados visuales con fixtures, una respuesta HTTP 502 simulada y la vista móvil a 320 y 390 px; se ajustó el encabezado para que la marca no se partiera en dos líneas. Las capturas y resultados se guardaron en `docs/imagenes_prueba/` y `docs/pruebas.md`. El equipo confirmó que una consulta real desde el navegador fue exitosa.
- **Uso de IA o ayuda externa:** Se utilizó IA para ajustar el workflow de n8n, conectar el formulario con el procesador y preparar y ejecutar pruebas. Las respuestas y los formatos se verificaron contra el contrato del proyecto.
- **Material descartado:** Se retiró el `workflow.json` vacío, que no contenía un workflow exportable; se agregó una nota para registrar la integración alojada en n8n Cloud.
- **Próximos pasos:** Alinear las instrucciones del workflow Cloud con la política local, guardar una exportación versionada y registrar la evidencia de la consulta real del equipo desde el navegador.

### Aporte individual de Pía Silvera — 11 de diciembre de 2026

- **Propósito:** Ajustar y verificar el workflow de n8n para que responda con información respaldada y derive las consultas que no puede resolver con certeza.
- **Trabajo realizado:** Pía pidió a la IA de n8n que revisara el workflow existente sin cambiar el Webhook ni publicar los cambios. La IA actualizó las instrucciones del nodo **Responder con Gemini** y dejó el nodo **Devolver error** como error técnico HTTP 500, separado de las derivaciones funcionales.
- **Criterios acordados:** Usar `resolved` solo cuando todas las partes de la consulta tengan respaldo en la documentación; derivar el mensaje completo si alguna parte no puede confirmarse; no asumir disponibilidad presencial futura ni pagos en cuotas; y derivar preguntas ambiguas.
- **Pruebas realizadas con la documentación real:** Se probaron cuatro consultas que debían dar `needs_review` (oferta presencial futura, cuotas, cursos presenciales en enero y curso no especificado) y una consulta positiva sobre requisitos previos de Programación Inicial, que devolvió `resolved`. En las cinco respuestas se verificó el contrato de seis campos y la conservación del identificador.
- **Estado y limitaciones:** Los cambios quedaron como borrador y no se publicaron. La rama de error HTTP 500 se configuró, pero no se probó. Pía decidió detener las pruebas adicionales.
- **Próximo paso:** Revisar el borrador y decidir si publicarlo; antes de activarlo, tener presente que la rama de error quedó sin validar.

### Revisión de evidencias frente a la rúbrica — 14 de diciembre de 2026

- **Participantes:** Pía Silvera, con asistencia de IA para revisar y actualizar la documentación.
- **Propósito:** Contrastar el proyecto con los criterios de evaluación y dejar diferenciados los avances demostrados y los pendientes.
- **Cambios realizados:** Se documentaron fundamentos y trade-offs de decisiones técnicas en `docs/diseno.md`, se actualizaron los estados de los hitos, se registraron los cinco resultados reportados desde el borrador de n8n y se definieron tres casos adicionales con resultados esperados aún pendientes de ejecución. También se aclaró que el conjunto público no se repitió contra el borrador.
- **Validación local:** La suite automatizada pasó 10/10 pruebas; se comprobaron nueve enlaces locales de evidencias y no faltó ninguno. No se hicieron llamadas a n8n ni se publicó el workflow.
- **Pendientes:** Repetir los 12 casos en una versión acordada del workflow, ejecutar los tres casos adicionales, validar la rama HTTP 500 y guardar la exportación versionada. Pía preparará la presentación por separado.

---

## Autovalidación de la interfaz

**Fecha:** 8 de diciembre de 2026

### Comprobaciones realizadas

- [x] Se abrió Make-it-Real y se esbozó una barra de navegación superior con tres enlaces etiquetados.
- [x] Se dibujó un botón con una anotación para el estado de hover.
- [x] Se dibujó un campo de entrada con texto de marcador de posición.
- [x] Se dibujó una tarjeta con un área de imagen y una breve descripción.
- [x] Se hizo clic en Make Real y se generó código HTML, CSS y JavaScript funcional.
- [x] Se previsualizó el resultado en el navegador.
- [x] Se verificó que los cuatro elementos se renderizaron correctamente.
- [ ] Se confirmó el comportamiento en escritorio y en una pantalla móvil.

### Resultado

- Navegación superior con Inicio, Acerca de y Contacto.
- Botón Consultar con cambio de color al pasar el cursor.
- Campo de entrada con el marcador de posición “Ingresa tu consulta”.
- Tarjeta con área de imagen y descripción.

La adaptación visual en dispositivos móviles requiere una comprobación final.

---

## Pendientes por definir

- [ ] Precisar los canales incluidos en la primera versión.
- [ ] Completar y validar las respuestas sobre carreras, cursos, edad mínima, fechas, disponibilidad de grupos y contacto administrativo.
- [ ] Definir cuándo una respuesta no es suficientemente clara y corresponde derivar a una persona.
- [ ] Especificar los recursos alternativos y el proceso para crear y asignar tickets.
- [ ] Definir el formato y el lugar donde se guardarán los informes internos de incidentes.
- [ ] Diseñar la estructura de datos para estudiantes y cursos. No incluir por ahora una tabla de ubicaciones.
- [ ] Investigar el tratamiento de spam, preguntas falsas, mensajes incompletos o numerosos y consultas en otros idiomas.
- [ ] Confirmar la disponibilidad de los martes.

---

*La bitácora se actualizará conforme se tomen decisiones y avance cada hito.*
