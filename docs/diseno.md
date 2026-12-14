# Diseño de la solución

## Problema y alcance

El proyecto Grupo Fénix busca desarrollar un prototipo de chatbot capaz de responder consultas relacionadas con el Centro Horizonte, una institución educativa ficticia. El sistema está pensado para atender preguntas de posibles alumnos, estudiantes actuales y personas interesadas en conocer su oferta educativa.

El prototipo recibe consultas mediante archivos de texto `.txt` almacenados en la carpeta `inbox/`. Cada consulta se procesa utilizando Python, n8n y un modelo de inteligencia artificial de Gemini. Para elaborar las respuestas, el sistema utiliza exclusivamente la información disponible en `knowledge/knowledge_base.md`.

El alcance incluye consultas sobre información institucional, cursos, inscripciones, horarios, calendario y certificaciones. También contempla la identificación de preguntas ambiguas, información no disponible y solicitudes que requieren intervención humana.

El sistema no debe inventar datos ni presentar información no documentada como si fuera verdadera. Cuando no dispone de información suficiente para responder o la consulta requiere una gestión administrativa, debe marcarla para revisión.

Este prototipo no contempla la atención mediante WhatsApp, Telegram o correo electrónico, la gestión de inscripciones reales, el almacenamiento en bases de datos externas ni la realización automática de trámites administrativos.

---

## Recorrido de una consulta

El procesamiento comienza cuando se ejecuta el programa de Python. Este identifica los archivos de consulta disponibles en la carpeta `inbox/`, obtiene el identificador a partir del nombre del archivo y prepara la información para enviarla a n8n. La solicitud HTTP `POST` contiene `id`, `consulta` y el texto completo de `knowledge/knowledge_base.md` en `documentacion`.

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

## Decisiones y fundamentos

Las siguientes decisiones describen la implementación actual y sus motivos. Los
trade-offs se documentan a partir de la arquitectura construida; no implican que
todas las alternativas se hayan evaluado formalmente al inicio del proyecto.

| Decisión | Alternativa considerada | Fundamento y límite |
|---|---|---|
| Mantener Python entre la web y n8n | Llamar a n8n directamente desde el navegador | Python centraliza el identificador, la documentación y la validación del contrato. La web consume `/api/ask` y no depende del formato interno del workflow. Esto requiere que el servidor local esté encendido. |
| Guardar los resultados del lote en JSON | Incorporar una base de datos externa | El archivo se inspecciona y reproduce con facilidad para este prototipo y evita añadir un servicio de datos. No está pensado para concurrencia ni para operación multiusuario. |
| Separar `error` de `needs_review` | Usar un único estado de fallo | La falta de información requiere revisión humana; un fallo HTTP o una respuesta inválida es un problema técnico que puede reintentarse. Separarlos evita confundir ambos casos. |
| Aplicar en Python una comprobación final de derivación | Confiar únicamente en las instrucciones de Gemini en n8n | La comprobación local corrige respuestas `resolved` que admiten falta de información sobre cuotas o disponibilidad presencial futura. Es una protección acotada para los casos observados, no reemplaza la política del workflow ni cubre todas las formas de expresar incertidumbre. |

### Estados de procesamiento

Se establecen tres estados posibles para distinguir los resultados del sistema:

- `resolved`: la consulta puede responderse utilizando información explícita de la base de conocimientos y no requiere intervención humana.
- `needs_review`: la consulta presenta ambigüedades, solicita información que no está disponible, contiene aspectos que no pueden resolverse o requiere una gestión administrativa.
- `error`: ocurrió un problema técnico durante el procesamiento, por ejemplo, un fallo de comunicación o un resultado inválido.

Esta separación permite distinguir entre una consulta que no puede resolverse por falta de información y un fallo técnico del sistema.

### Respuestas fundamentadas

Gemini debe utilizar únicamente la información proporcionada desde la base de conocimientos. Las respuestas resueltas deben incluir las fuentes que respaldan la información. Si no hay evidencia suficiente, el sistema debe derivar la consulta en lugar de completar los datos por su cuenta.

### Consultas con varias preguntas

Cuando una consulta contiene varias preguntas y alguna de sus partes necesita revisión, se deriva la consulta completa. Esta decisión evita entregar una respuesta parcial que pueda resultar confusa o incompleta.

### Identificación y persistencia

Cada consulta tiene un identificador obtenido del nombre del archivo de entrada. Este identificador se conserva durante todo el procesamiento para relacionar la consulta con su resultado.

Los resultados se guardan en un archivo JSON. Las consultas con estado `resolved` o `needs_review` no se vuelven a procesar. Las consultas con estado `error` pueden intentarse nuevamente en una ejecución posterior, evitando reintentos ilimitados.

### Manejo de errores

Los errores técnicos se registran por separado de las decisiones funcionales de Gemini. Si el archivo de persistencia contiene información corrupta, el sistema debe informar el problema y evitar sobrescribirla silenciosamente.

---

## Organización del trabajo

La distribución registrada hasta el momento es:

| Integrante | Actividades registradas |
|---|---|
| **Pía Silvera** | Bitácora y página web; coordinación de ajustes y pruebas del borrador de n8n. |
| **Gonzalo Vázquez** | Diseño del proyecto y configuración inicial de n8n. |
| **Micaela Vera** | Documentación y programación del procesador Python. |
| **Todo el equipo** | Revisión de la base de conocimientos, resultados y preparación de la defensa. |

Las responsabilidades reflejan las actividades anotadas en la bitácora; no
sustituyen la revisión individual del trabajo ni la coordinación que deberá
demostrar el equipo en la defensa.
