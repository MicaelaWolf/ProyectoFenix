# Diseño de la solución

## Problema y alcance

El proyecto Grupo Fénix busca desarrollar un prototipo de chatbot capaz de responder consultas relacionadas con el Centro Horizonte, una institución educativa ficticia. El sistema está pensado para atender preguntas de posibles alumnos, estudiantes actuales y personas interesadas en conocer su oferta educativa.

El prototipo recibe consultas mediante archivos de texto `.txt` almacenados en la carpeta `inbox/`. Cada consulta se procesa utilizando Python, n8n y un modelo de inteligencia artificial de Gemini. Para elaborar las respuestas, el sistema utiliza exclusivamente la información disponible en `knowledge/knowledge_base.md`.

El alcance incluye consultas sobre información institucional, cursos, inscripciones, horarios, calendario y certificaciones. También contempla la identificación de preguntas ambiguas, información no disponible y solicitudes que requieren intervención humana.

El sistema no debe inventar datos ni presentar información no documentada como si fuera verdadera. Cuando no dispone de información suficiente para responder o la consulta requiere una gestión administrativa, debe marcarla para revisión.

Este prototipo no contempla la atención mediante WhatsApp, Telegram o correo electrónico, la gestión de inscripciones reales, el almacenamiento en bases de datos externas ni la realización automática de trámites administrativos.

---

## Flujo previsto

```text
Consulta → Procesamiento → Base de conocimientos → Respuesta
                                      ↓
                         Derivación a una persona
```

1. **Recibir** la consulta desde el chatbot. Telegram, correo electrónico y WhatsApp podrían agregarse más adelante, si hay tiempo.
2. **Procesar** el mensaje con Python y JSON, organizando los datos de entrada y salida.
3. **Separar** las preguntas cuando el mensaje contenga más de una.
4. **Buscar y responder** usando la base de conocimientos y Gemini para elaborar una respuesta humanizada.
5. **Incluir información relevante:** edad mínima de 16 años y, cuando corresponda, disponibilidad del grupo según la fecha o el grupo de interés.
6. **Derivar si hace falta:** si no se encuentra una respuesta clara, facilitar el contacto administrativo o generar un ticket para un operador.
7. **Registrar errores:** ante un error técnico, generar un documento interno que describa el incidente.

> **Importante:** está previsto consultar otros recursos si la base de conocimientos no alcanza, pero aún falta definir cuáles y en qué condiciones.

---

## Tecnologías y componentes

| Componente | Uso previsto |
|---|---|
| Archivo de texto | Fuente inicial para organizar la base de conocimientos. |
| Python | Procesar las consultas y preparar los datos de entrada y salida. |
| n8n | Coordinar las partes del proyecto y el flujo de información. |
| Gemini | Interpretar las consultas y elaborar las respuestas. |
| JSON | Estructurar e intercambiar los datos. |
| Datos tabulares | Se contempla organizar información de estudiantes y cursos; la estructura y el almacenamiento están por definir. |

**Secuencia técnica anotada:** archivo de texto → Python → n8n → Gemini → Python → JSON.

La consulta de ubicaciones mediante una tabla queda fuera del alcance por ahora.

## Decisiones

Justifiquen estado, clasificación, fundamentación, persistencia y errores. Registren alternativas consideradas.

## Organización del trabajo

Relacionen actividades, responsabilidades y revisión entre integrantes.
