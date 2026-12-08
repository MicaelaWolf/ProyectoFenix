# Diseño de la solución

## Problema y alcance

El proyecto Grupo Fénix busca desarrollar un prototipo de chatbot capaz de responder consultas relacionadas con el Centro Horizonte, una institución educativa ficticia. El sistema está pensado para atender preguntas de posibles alumnos, estudiantes actuales y personas interesadas en conocer su oferta educativa.

El prototipo recibe consultas mediante archivos de texto `.txt` almacenados en la carpeta `inbox/`. Cada consulta se procesa utilizando Python, n8n y un modelo de inteligencia artificial de Gemini. Para elaborar las respuestas, el sistema utiliza exclusivamente la información disponible en `knowledge/knowledge_base.md`.

El alcance incluye consultas sobre información institucional, cursos, inscripciones, horarios, calendario y certificaciones. También contempla la identificación de preguntas ambiguas, información no disponible y solicitudes que requieren intervención humana.

El sistema no debe inventar datos ni presentar información no documentada como si fuera verdadera. Cuando no dispone de información suficiente para responder o la consulta requiere una gestión administrativa, debe marcarla para revisión.

Este prototipo no contempla la atención mediante WhatsApp, Telegram o correo electrónico, la gestión de inscripciones reales, el almacenamiento en bases de datos externas ni la realización automática de trámites administrativos.

---

## Recorrido de una consulta

El procesamiento comienza cuando se ejecuta el programa de Python. Este identifica los archivos de consulta disponibles en la carpeta `inbox/`, obtiene el identificador a partir del nombre del archivo y prepara la información para enviarla a n8n.

n8n recibe los datos mediante un Webhook y coordina el flujo de procesamiento. Luego incorpora el contenido de la base de conocimientos al contexto de la solicitud enviada a Gemini.

Gemini analiza la consulta utilizando la información proporcionada y genera un resultado de acuerdo con el contrato establecido. Este resultado incluye el identificador de la consulta, su categoría, el estado de resolución, la respuesta o el motivo de revisión y las fuentes utilizadas.

Finalmente, Python recibe el resultado, verifica su estructura y administra su persistencia en un archivo JSON. De esta manera, se conserva el historial de procesamiento y se evita volver a enviar consultas que ya fueron resueltas o marcadas para revisión.

**Responsabilidades de los componentes:**

- **Python:** lectura de archivos, identificación de consultas, comunicación con n8n, validación de resultados y persistencia en JSON.
- **n8n:** recepción mediante Webhook y coordinación de las operaciones necesarias para procesar la consulta.
- **Gemini:** interpretación de la consulta y elaboración de una respuesta basada en la información proporcionada.
- **Base de conocimientos:** fuente de información institucional utilizada para fundamentar las respuestas.
- **JSON:** almacenamiento del estado y los resultados de las consultas procesadas.

---

## Decisiones

Justifiquen estado, clasificación, fundamentación, persistencia y errores. Registren alternativas consideradas.

## Organización del trabajo

Relacionen actividades, responsabilidades y revisión entre integrantes.
