# Pruebas funcionales

**Entorno:** la aplicación se ejecutó en local con `gunicorn run:app` (el mismo comando de arranque definido en `render.yaml`) y SQLite, en `http://127.0.0.1:8000`.
**Despliegue en Render:** diseñado en `render.yaml` pero **no ejecutado** (simulación). Estas pruebas no se hicieron sobre una URL pública.
**Método:** un script de Playwright usa la página web como lo haría una persona y guarda una captura por caso. El resultado obtenido es lo que el script observó en la página.

| ID | Caso | Resultado esperado | Resultado obtenido | Estado | Evidencia |
| --- | --- | --- | --- | --- | --- |
| PF-01 | Crear tarea | Aparece en la lista como "Pendiente" | La tarea aparece en la lista con estado "Pendiente" | Pasa | pf01-crear-tarea.png |
| PF-02 | Validar título vacío | Mensaje "El título es obligatorio." | Se muestra "El título es obligatorio." | Pasa | pf02-titulo-vacio.png |
| PF-03 | Editar tarea | La tarea muestra el título nuevo | Muestra "Revisar pipeline de CI" | Pasa | pf03-editar-tarea.png |
| PF-04 | Cambiar estado | Cambia la etiqueta; completada aparece tachada | Pasa a "En progreso" y luego a "Completada", con el título tachado | Pasa | pf04a-estado-en-progreso.png, pf04b-estado-completada.png |
| PF-05 | Filtrar | Solo se ven las completadas | Con "Completadas" solo se ve "Preparar exposición DevOps" | Pasa | pf05-filtro-completadas.png |
| PF-06 | Eliminar | La tarea desaparece de la lista | La lista pasa de 2 a 1 tarea | Pasa | pf06-eliminar-tarea.png |
| PF-07 | Persistencia | Las tareas siguen tras recargar | Tras recargar sigue "Preparar exposición DevOps" | Pasa | pf07-persistencia-recarga.png |
| PF-08 | Salud del servicio | `{"database":"ok","status":"ok"}` | `/health` responde `{"database":"ok","status":"ok"}` | Pasa | pf08-health.png |

**Fecha de ejecución:** 9 de diciembre de 2026. **Resultado:** 8 de 8 casos pasan.
**Ejecutado por:** script automatizado preparado por Claude, a pedido del equipo.

Las capturas y el archivo `resultados.json` con la salida del script se entregan en el paquete de evidencias de la Fase 4.
