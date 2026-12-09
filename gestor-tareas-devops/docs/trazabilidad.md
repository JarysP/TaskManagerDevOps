# Matriz de trazabilidad

Relaciona cada requisito con su issue en GitHub, el código que lo implementa y las pruebas automatizadas que lo verifican. Todas las pruebas se ejecutan en el pipeline de CI (`.github/workflows/ci.yml`) en cada push y pull request.

| Requisito | Issue | Implementación | Pruebas automatizadas |
|---|---|---|---|
| RF-01 Crear tarea | #5 | `POST /api/tareas` | `test_crear_tarea`, `test_crear_sin_titulo_devuelve_400`, `test_crear_con_cuerpo_no_json_devuelve_400` |
| RF-02 Listar tareas | #6 | `GET /api/tareas` | `test_listar_y_filtrar` |
| RF-03 Filtrar por estado | #7 | `GET /api/tareas?estado=` | `test_listar_y_filtrar`, `test_filtro_con_estado_invalido_devuelve_400` |
| RF-04 Consultar una tarea | #8 | `GET /api/tareas/<id>` | `test_consultar_existente`, `test_consultar_inexistente_devuelve_404` |
| RF-05 Editar tarea | #9 | `PUT /api/tareas/<id>` | `test_editar_tarea`, `test_editar_con_titulo_vacio_devuelve_400`, `test_editar_inexistente_devuelve_404` |
| RF-06 Cambiar estado | #10 | `PATCH /api/tareas/<id>/estado` | `test_cambiar_estado`, `test_cambiar_a_estado_invalido_devuelve_400` |
| RF-07 Eliminar tarea | #11 | `DELETE /api/tareas/<id>` | `test_eliminar_tarea` |
| CI con GitHub Actions | #12 | `.github/workflows/ci.yml` y `pytest.ini` (PR #4) | Las 32 pruebas del proyecto |
| CD en Render | #13 | `render.yaml` | Pendiente (Fase 4) |
| Pruebas funcionales en producción | #14 | `docs/pruebas-funcionales.md` | Pendiente (Fase 4) |
