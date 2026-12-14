# Diseño de la solución

## Problema y alcance

El Centro Horizonte recibe consultas sobre cursos, horarios, inscripciones,
constancias y contacto administrativo. El prototipo responde automáticamente
cuando hay respaldo explícito en `knowledge/knowledge_base.md` y deriva a revisión
humana las consultas ambiguas, incompletas o sin información suficiente.

El sistema acepta consultas por archivos `.txt` en `inbox/` y por una interfaz web
local. No contempla WhatsApp, Telegram, bases de datos externas ni trámites reales
de inscripción.

## Recorrido de una consulta

1. Python lee los archivos de `inbox/`, usa el nombre sin extensión como `id` y
   carga la base Markdown. El servidor web recibe consultas en `POST /api/ask`.
2. Python envía al Webhook un JSON con `id`, `consulta` y `documentacion`.
3. n8n prepara el contexto y solicita a Gemini una respuesta conforme al contrato.
4. Python valida el resultado, aplica una comprobación final de derivación y
   guarda el resultado del lote en `data/state.json`.

## Responsabilidades

- **Python (`app/`):** lectura de archivos, comunicación HTTP, validación del
  contrato, persistencia del lote y servidor web local.
- **n8n (`n8n/workflow.json`):** recepción del Webhook, lectura/preparación del
  contexto y coordinación de Gemini.
- **Gemini:** clasificación y redacción basadas en la documentación recibida.
- **Base de conocimientos:** fuente institucional sintética para fundamentar
  respuestas y fuentes.
- **JSON:** formato de intercambio y persistencia de los resultados del lote.

## Decisiones técnicas y alternativas

| Decisión | Alternativa | Fundamento y límite |
|---|---|---|
| Mantener Python entre la web y n8n | Llamar a n8n directamente desde el navegador | Python centraliza el ID, la documentación y la validación. La interfaz solo usa `/api/ask`; necesita que el servidor local esté encendido. |
| Usar un archivo JSON para el estado | Incorporar una base de datos | Es inspeccionable y suficiente para el prototipo; no está diseñado para alta concurrencia o uso multiusuario. |
| Separar `error` de `needs_review` | Un único estado de fallo | La falta de información requiere revisión; los fallos HTTP o de formato son técnicos y pueden reintentarse. |
| Aplicar una verificación local además del prompt de Gemini | Confiar exclusivamente en el prompt del workflow | `apply_review_policy()` protege los casos observados de cuotas y disponibilidad presencial futura. Es una regla acotada y no sustituye la política completa del workflow. |
| Pasar la documentación en la solicitud al Webhook | Leerla únicamente desde el disco del contenedor n8n | Python verifica que el archivo exista y no esté vacío y usa el mismo contenido para el lote y la web. El contenedor local también monta `knowledge/` como solo lectura. |

## Estados y políticas

- `resolved`: todas las partes se responden con hechos explícitos y no requieren
  una gestión humana indicada en la documentación.
- `needs_review`: falta información, hay ambigüedad, una parte no puede resolverse
  o se requiere intervención humana. En consultas múltiples se deriva el conjunto
  completo.
- `error`: fallo técnico registrado por Python; no es una clasificación funcional
  de Gemini.

Gemini debe utilizar únicamente la base de conocimientos. Las respuestas resueltas
incluyen las fuentes que respaldan sus afirmaciones. La ausencia de información
publicada sobre disponibilidad futura no confirma que una actividad no vaya a
existir y debe llevar a revisión.

Los registros `resolved` y `needs_review` no se vuelven a enviar. Los registros
`error` pueden reintentarse en una ejecución posterior, sin ciclos ilimitados. Un
JSON de estado corrupto debe generar un error visible sin sobrescribirse.

## Uso responsable de IA

La información institucional y las consultas de prueba son sintéticas. La
documentación se usa como contexto; no se entrenó ni ajustó un modelo con datos del
proyecto. Las respuestas se contrastan con sus fuentes y la política de derivación.

El Webhook de producción y Gemini requieren conexión externa. La clave de Gemini
se configura en las credenciales de n8n y no debe guardarse en el repositorio ni
en capturas. El servidor web escucha solo en `127.0.0.1`. Para un uso con personas
reales se necesitarían reglas de anonimización y retención de datos.

## Riesgos y mejoras pendientes

- La regla local de Python detecta frases específicas sobre cuotas y disponibilidad;
  otras formas de expresar incertidumbre dependen del prompt y deben probarse.
- `needs_review` se guarda, pero todavía no genera un ticket ni una notificación
  automática.
- Las consultas enviadas desde la web son inmediatas y no se agregan al estado del
  lote.

## Organización del trabajo

Las actividades registradas se distribuyen entre Pía (bitácora, web y pruebas
visuales), Gonzalo (n8n y Gemini) y Micaela (repositorio, procesador y pruebas
automatizadas). El equipo revisa los resultados y prepara la defensa.
