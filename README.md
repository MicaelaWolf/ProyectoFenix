# Grupo Fénix

## Bitácora del proyecto

Este documento registra el objetivo, los acuerdos, las decisiones técnicas, las tareas y los temas pendientes del desarrollo. Se actualizará a medida que avance el proyecto.

### Registro inicial — 1 de diciembre de 2026

#### Objetivo

Diseñar un automatismo que responda consultas mediante un chatbot vinculado a redes y conectado a una base de conocimientos. El sistema debe ayudar a posibles clientes, alumnos actuales y padres con respuestas claras y humanizadas.

Algunas consultas de ejemplo:

- ¿Cómo contacto al área administrativa?
- ¿Habrá cursos presenciales en enero?
- ¿Qué carreras ofrecen?
- ¿Qué edad mínima se requiere?
- ¿Hay disponibilidad en el grupo que me interesa y en qué fecha?
- ¿Dónde queda la institución? *(Consulta considerada, pero no se incorporará por ahora una tabla de ubicaciones.)*

Se podrán agregar más preguntas a la base de conocimientos a medida que se identifiquen necesidades.

#### Flujo previsto

1. Recibir la consulta desde el chatbot y, en una etapa posterior si el tiempo lo permite, desde Telegram, correo electrónico o WhatsApp.
2. Procesar el mensaje con Python y JSON, ordenando los datos de entrada y salida.
3. Detectar si el usuario incluyó varias preguntas y separarlas para resolverlas individualmente.
4. Consultar la base de conocimientos y elaborar una respuesta humanizada con Gemini.
5. Incluir en las respuestas la edad mínima de 16 años y, cuando corresponda, la disponibilidad del grupo según la fecha o el grupo de interés indicado.
6. Si la respuesta no es clara o no se encuentra información suficiente, derivar al área administrativa. Si se requiere atención adicional, generar un ticket para que lo gestione un operador.
7. Si ocurre un error técnico, generar un documento interno que detalle el incidente.

El acceso a otros recursos cuando la base de conocimientos no alcanza está previsto, pero falta definir qué recursos se utilizarán y bajo qué condiciones.

#### Componentes y decisiones técnicas

- **Archivo de texto:** fuente inicial para organizar la información de la base de conocimientos.
- **Python:** procesamiento de consultas y preparación de los datos de entrada y salida.
- **JSON:** formato para estructurar e intercambiar esos datos.
- **n8n:** coordinación de las partes del proyecto y del flujo de información.
- **Gemini:** modelo para interpretar las consultas y elaborar las respuestas.
- **Datos tabulares:** se contempla organizar información como estudiantes y cursos; la estructura y el almacenamiento aún deben definirse. La consulta de ubicaciones mediante una tabla queda fuera del alcance por ahora.

La secuencia de tecnologías anotada inicialmente fue: archivo de texto → Python → n8n → Gemini → Python → JSON.

#### Consideraciones para las consultas

- Considerar como usuarios posibles clientes, alumnos actuales y padres.
- Admitir que una consulta contenga más de una pregunta y separarla antes de responder.
- Evaluar cómo manejar preguntas incompletas o cortadas, muchas preguntas en un mismo mensaje y consultas cuya respuesta no pueda determinarse con claridad.
- Investigar la detección y el filtrado de spam, preguntas falsas y mensajes en otros idiomas; evaluar alternativas en Python y bibliotecas adecuadas antes de definir una solución.
- No inventar respuestas cuando la información de la base de conocimientos sea insuficiente: facilitar el contacto administrativo o derivar el caso a un operador.

#### Responsabilidades

- **Pía:** responsable principal de mantener este documento de bitácora.
- **Gonzalo:** diseño del proyecto.
- **Micaela:** organización del repositorio.
- **Trabajo conjunto:** revisión de la base de conocimientos y de las preguntas actuales.

#### Disponibilidad para reuniones

- Horarios indicados: lunes y jueves, de 10:00 a 11:30.
- No disponibles: miércoles, viernes y sábado.
- También se indicó que no hay disponibilidad entre las 13:00 y las 16:00.
- La disponibilidad de los martes no quedó especificada.

### Hitos de desarrollo

Los hitos se utilizarán para organizar el trabajo y registrar su avance. No se marca ninguno como completado en este registro inicial.

1. **Diseñar:** definir el alcance, los usuarios, las consultas y el flujo de atención.
2. **Preparar:** organizar la base de conocimientos, los datos y el repositorio.
3. **Construir:** implementar el procesamiento y los componentes del chatbot.
4. **Integrar:** conectar las tecnologías y los canales que se incluyan en el alcance.
5. **Probar:** validar consultas normales, múltiples, incompletas, ambiguas, spam y en otros idiomas; revisar también las derivaciones y el registro de incidentes.
6. **Entregar:** documentar el funcionamiento y presentar la solución.

### Pendientes de definición

- Precisar el alcance inicial de los canales de atención; Telegram, correo electrónico y WhatsApp se consideran posibles incorporaciones posteriores.
- Completar y validar las respuestas de la base de conocimientos, incluidos los datos de carreras, cursos, edad mínima, fechas y disponibilidad de grupos, y contacto administrativo.
- Definir qué significa que una respuesta no sea suficientemente clara y cuándo corresponde derivar a una persona.
- Especificar los otros recursos de consulta y el procedimiento para crear y asignar tickets.
- Definir el formato y el lugar de almacenamiento del documento interno de incidentes.
- Diseñar los datos tabulares previstos para estudiantes y cursos, sin incorporar por ahora una tabla de ubicaciones.
- Investigar el tratamiento de spam, mensajes falsos, preguntas incompletas o numerosas y mensajes en otros idiomas.
- Confirmar la disponibilidad de los martes.