# Pruebas funcionales manuales

Ejecutar en la aplicación desplegada (URL de Render) y guardar una captura por caso en `docs/evidencias/`.
Marcar el resultado **solo después** de ejecutar la prueba. No completar esta tabla con resultados supuestos.

| ID | Caso | Pasos | Resultado esperado | Resultado obtenido | Evidencia |
| --- | --- | --- | --- | --- | --- |
| PF-01 | Crear tarea | Escribir título y descripción, pulsar "Crear tarea" | Aparece en la lista como "Pendiente" | | |
| PF-02 | Validar título vacío | Dejar el título vacío y pulsar "Crear tarea" | Mensaje "El título es obligatorio." | | |
| PF-03 | Editar tarea | Pulsar "Editar", cambiar el título, "Guardar cambios" | La tarea muestra el título nuevo | | |
| PF-04 | Cambiar estado | Seleccionar "En progreso" y luego "Completada" | La etiqueta cambia de color; completada aparece tachada | | |
| PF-05 | Filtrar | Pulsar "Completadas" | Solo se ven las tareas completadas | | |
| PF-06 | Eliminar | Pulsar "Eliminar" y confirmar | La tarea desaparece de la lista | | |
| PF-07 | Persistencia | Recargar la página | Las tareas siguen ahí | | |
| PF-08 | Salud del servicio | Abrir `/health` | `{"database":"ok","status":"ok"}` | | |

Fecha de ejecución: __________  Responsable: __________
