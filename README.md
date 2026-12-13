# Grupo Fénix

Prototipo de chatbot educativo para responder consultas relacionadas con el Centro Horizonte mediante Python, n8n, Gemini y una base de conocimientos institucional.

## Integrantes

- Pía Silvera
- Gonzalo Vazquez
- Micaela Vera

## Funcionamiento

Proyecto Fénix recibe consultas en formato TXT, las procesa mediante un script de Python y utiliza un workflow de n8n integrado con Gemini para generar respuestas basadas en la documentación disponible.

El sistema valida las respuestas y registra los resultados según su estado, permitiendo conservar la información entre ejecuciones.

Para conocer en detalle la arquitectura, el flujo de procesamiento y las responsabilidades de cada componente, consultar [Diseño del sistema](docs/diseno.md)

## Requisitos previos

- Python 3.11 o posterior.
- Docker y Docker Compose.
- Conexión a Internet.
- Acceso a n8n y a la API de Gemini.
- Una credencial de Gemini configurada en n8n.

## Configuración del entorno
### 1. Obtener el proyecto

Clonar el repositorio y acceder a su carpeta:
```
git clone https://github.com/MicaelaWolf/ProyectoFenix.git
cd ProyectoFenix
```
### 2. Configurar Python

Crear el archivo de configuración local a partir del ejemplo:

En PowerShell:
```
Copy-Item config.example.json config.json
```

En otras terminales:
```
cp config.example.json config.json
```

Revisar que [config.json](config.example.json) contenga la URL del Webhook y las rutas correspondientes.

### 3. Preparar n8n

El proyecto incluye [compose](compose.yaml) para iniciar n8n localmente:
```
docker compose up -d
```

La documentación institucional se monta dentro del contenedor en /files/knowledge en modo de solo lectura.

También se necesita configurar la credencial de Gemini en n8n y disponer dle workflow publicado con su URL de producción.

## Ejecución

### Procesar las consultas del inbox

Desde la carpeta principal del proyecto:
```
python -m app.processor
```

El procesador lee los archivos .txt de inbox/, utiliza el nombre de cada archivo como identificador y envía las consultas al Webhook de n8n.

Los resultados se guardan en el [registro](data/state.json).

### Ejecutar la interfaz web

Iniciar el servidor local:
```
Python -m app.web_server
```

Abrir el navegador:
```
http://127.0.0.1:8000
```

La interfaz envía las consultas al procesador Python, que se comunica con n8n y devuelve la respuesta validada.

El servidor escucha únicamente en la computadora local. Para detenerlo, utiliza Ctrl+C.

Las consultas realizadas desde la interfaz se procesan inmediatamente y no se incorporan al archivo de estados del procesamiento por lotes.

## Pruebas

Para ejecutar las pruebas automatizadas:
```
python -m unittest discover -s tests -v
```

Estas pruebas utilizan respuestas simuladas y no requieren realizar llamadas reales a Gemini.

Los resultados de las pruebas de integración, las consultas del lote y las comprobaciones de la interfaz se documentan en [El archivo de pruebas](docs/pruebas.md).

## Estructura del proyecto

| Ruta | Contenido |
|---|---|
| `app/` | Procesador Python y cliente HTTP para n8n. |
| `web/` | Interfaz web. |
| `tests/` | Pruebas automatizadas. |
| `inbox/` | Consultas de entrada en archivos `.txt` |
| `knowledge/` | Documentación insitucional. |
| `data/` | Archivo local de estados y resultados. |
| `docs/` | Diseño, bitácora y registro de pruebas. |
| `n8n/` | Notas de integración y futura exportación del workflow |
| `presentacion/` | Material de presentación. |

## Limitaciones conocidas

- El sistema utiliza exclusivamente la información disponible en la base de conocimientos; no consulta fuentes externas para completar respuestas.
- Las consultas que necesitan información no disponible o intervención humana se derivan a revisión.
- La interfaz web funciona localmente y no está desplegada como servicio público.
- Las consultas enviadas desde la interfaz no se almacenan en el historial del procesamiento por lotes.
- El funcionamiento depende de la disponibilidad del Webhook de n8n y del servicio de Gemini.

## Documentación de trabajo

- [Bitácora](docs/bitacora.md)
- [Presentación](presentacion/README.md)
