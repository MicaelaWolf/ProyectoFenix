# Grupo Fénix

> **Bitácora del proyecto**  
> Registro de objetivos, acuerdos, decisiones técnicas y avances del chatbot.

**Última actualización:** 8 de diciembre de 2026  
**Estado general:** En etapa de diseño y definición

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

Todos los hitos están pendientes de inicio en este registro.

| Estado | Hito | Objetivo |
|---|---|---|
| Pendiente | **1. Diseñar** | Definir el alcance, los usuarios, las consultas y el flujo de atención. |
| Pendiente | **2. Preparar** | Organizar la base de conocimientos, los datos y el repositorio. |
| Pendiente | **3. Construir** | Implementar el procesamiento y los componentes del chatbot. |
| Pendiente | **4. Integrar** | Conectar las tecnologías y los canales incluidos en el alcance. |
| Pendiente | **5. Probar** | Validar consultas normales, múltiples, incompletas, ambiguas, spam y en otros idiomas; revisar derivaciones e incidentes. |
| Pendiente | **6. Entregar** | Documentar el funcionamiento y presentar la solución. |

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

## Tarea 1: Widget meteorológico

**Fecha:** 10 de diciembre de 2026

### Trabajo realizado

- [x] Se diseñó un widget meteorológico con búsqueda de ciudad.
- [x] Se agregó la temperatura actual y su condición meteorológica.
- [x] Se incluyó un icono junto a la temperatura.
- [x] Se creó una fila adaptable con el pronóstico de cinco días.
- [x] Se añadió un indicador de carga durante la búsqueda.
- [x] Se implementó el cambio entre grados Celsius y Fahrenheit.
- [x] Se utilizaron datos meteorológicos simulados en JavaScript.
- [x] Se verificó que el diseño se adapta a distintos tamaños de pantalla.

### Elementos generados

- Campo de búsqueda de ciudad.
- Temperatura, condición e icono meteorológico actuales.
- Botón de cambio entre °C y °F.
- Indicador de carga.
- Tarjetas con las temperaturas máximas y mínimas de cinco días.

---

*La bitácora se actualizará conforme se tomen decisiones y avance cada hito.*
