# Grupo Fénix — Bitácora del proyecto

**Última actualización:** 14 de diciembre de 2026  
**Estado:** Prototipo integrado; validación final y presentación en curso.

## Qué construimos

Un asistente para responder consultas sobre el Centro Horizonte usando la base
sintética `knowledge/knowledge_base.md`. El prototipo procesa consultas desde
archivos `.txt` y desde una interfaz web local, con Python, n8n y Gemini. Los
resultados del lote se conservan en `data/state.json`.

```text
Consulta (.txt o web) → Python → Webhook n8n → Gemini
                              ↓                 ↓
                       estado local ← respuesta validada
```

## Equipo y responsabilidades

| Integrante | Actividades registradas |
|---|---|
| **Pía Silvera** | Bitácora, diseño de la interfaz web, pruebas visuales y coordinación de ajustes y pruebas del workflow. |
| **Gonzalo Vázquez** | Configuración de n8n y Gemini, pruebas del Webhook y exportación del workflow. |
| **Micaela Vera** | Organización del repositorio, documentación técnica, procesador Python, servidor web y pruebas automatizadas. |
| **Todo el equipo** | Revisión de resultados y preparación de la demostración. |

Horarios acordados: lunes y jueves de 10:00 a 11:30; coordinación por mensajes los martes.

## Avance por hitos

| Hito | Estado | Evidencia / límite |
|---|---|---|
| Diseñar | Completado | Alcance, flujo y política de estados en `docs/diseno.md`. |
| Preparar | Completado | Base de conocimientos, carpetas, configuración y entorno local. |
| Construir | Completado | Procesador, servidor web, interfaz y workflow exportado. |
| Integrar | Completado en entorno local | Python se comunica con n8n y valida el contrato. La URL de producción Cloud es independiente del workflow local exportado. |
| Probar | Completado con una limitación | 10 pruebas unitarias, 12 consultas públicas y 3 casos adicionales. La rama de error HTTP 500 del nodo Cloud no se probó. |
| Entregar | En curso | La presentación y defensa están a cargo de Pía. |

## Registro de sesiones

### 1 de diciembre de 2026 — Arranque y alcance

El equipo organizó el repositorio y revisó el material inicial. Se consideraron
canales como WhatsApp y Telegram y una tabla de sedes; al contrastarlos con el
alcance, se decidió priorizar el flujo principal y dejar esos canales fuera. Se
descartó un borrador de roles genéricos y se definieron las responsabilidades del
equipo.

### 8 de diciembre de 2026 — Diseño e interfaz web

Micaela y Pía avanzaron con el diseño y la interfaz. Se decidió validar en Python
que la consulta no esté vacía, sin agregar reglas generales de spam en esa etapa.
Pía creó la primera versión de `web/` y ajustó la vista móvil para pantallas de
320 píxeles.

### 9 de diciembre de 2026 — n8n y procesador Python

Gonzalo configuró el Webhook y Gemini. Micaela implementó la lectura de `inbox/`,
el guardado de `data/state.json` y la validación del resultado. Como Gemini
devolvía claves distintas o texto adicional, se ajustó el formato de salida para
respetar el contrato de seis campos y validar las fuentes sin duplicados.

### 11 de diciembre de 2026 — Web e instrucciones de derivación

Se integró el servidor web local y se ejecutó el lote público. La revisión detectó
que 009, 010 y 011 aparecían como `resolved` pese a que faltaba información sobre
disponibilidad presencial futura o pagos en cuotas. Se añadió `apply_review_policy()`
en Python para derivar esos casos y corregir los resultados guardados sin repetir
llamadas al servicio.

Pía pidió a la IA de n8n que actualizara las instrucciones del nodo **Responder
con Gemini** y el nodo **Devolver error**. Según el resultado compartido, cuatro
consultas que requerían revisión devolvieron `needs_review` y una consulta
respondible devolvió `resolved`. Los cambios de Cloud quedaron como borrador; la
rama de error HTTP 500 no se probó.

### 14 de diciembre de 2026 — Exportación y validación local

Se exportó el workflow para n8n local y se ejecutó de nuevo el conjunto público
completo: 8 consultas quedaron `resolved` y 4 `needs_review`. Una segunda ejecución
omitió las 12 consultas ya finalizadas. También se reportaron tres casos
adicionales y comprobaciones de estado corrupto, JSON inválido y fallo de conexión.
Al preparar `config.json` desde PowerShell se detectó un problema con UTF-8 BOM;
se resolvió guardando la configuración sin BOM y actualizando el ejemplo.

En esta revisión se identificó que el commit estaba bloqueado por conflictos de
merge en cuatro documentos; se integraron los historiales y se ubicó la exportación
del workflow dentro de `n8n/`.

## Próximos pasos

- Pía prepara la presentación y la demostración.
- Mantener sincronizados el workflow Cloud y la versión local exportada si se
  realizan nuevos cambios.
- Conservar la evidencia de las ejecuciones y la versión del modelo usada.
