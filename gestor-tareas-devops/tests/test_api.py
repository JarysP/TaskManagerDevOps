"""Pruebas de la API REST (PA-01 a PA-09)."""


# PA-01: crear tarea con título
def test_crear_tarea(client):
    resp = client.post("/api/tareas", json={"titulo": "Preparar exposición"})
    assert resp.status_code == 201
    datos = resp.get_json()
    assert datos["titulo"] == "Preparar exposición"
    assert datos["estado"] == "pendiente"
    assert datos["descripcion"] == ""
    assert "creada_en" in datos


# PA-02: crear sin título
def test_crear_sin_titulo_devuelve_400(client):
    resp = client.post("/api/tareas", json={"descripcion": "sin título"})
    assert resp.status_code == 400
    assert "título" in resp.get_json()["error"]


def test_crear_con_cuerpo_no_json_devuelve_400(client):
    resp = client.post("/api/tareas", data="texto", content_type="text/plain")
    assert resp.status_code == 400


# PA-03: listar y filtrar por estado
def test_listar_y_filtrar(client):
    a = client.post("/api/tareas", json={"titulo": "A"}).get_json()
    client.post("/api/tareas", json={"titulo": "B"})
    client.patch(f"/api/tareas/{a['id']}/estado", json={"estado": "completada"})

    todas = client.get("/api/tareas").get_json()
    assert len(todas) == 2

    completadas = client.get("/api/tareas?estado=completada").get_json()
    assert [t["titulo"] for t in completadas] == ["A"]

    pendientes = client.get("/api/tareas?estado=pendiente").get_json()
    assert [t["titulo"] for t in pendientes] == ["B"]


def test_filtro_con_estado_invalido_devuelve_400(client):
    assert client.get("/api/tareas?estado=cancelada").status_code == 400


# PA-04: consultar tarea inexistente
def test_consultar_inexistente_devuelve_404(client):
    assert client.get("/api/tareas/999").status_code == 404


def test_consultar_existente(client, tarea_creada):
    resp = client.get(f"/api/tareas/{tarea_creada['id']}")
    assert resp.status_code == 200
    assert resp.get_json()["titulo"] == "Tarea base"


# PA-05: editar título y descripción
def test_editar_tarea(client, tarea_creada):
    resp = client.put(
        f"/api/tareas/{tarea_creada['id']}",
        json={"titulo": "Título nuevo", "descripcion": "Descripción nueva"},
    )
    assert resp.status_code == 200
    datos = resp.get_json()
    assert datos["titulo"] == "Título nuevo"
    assert datos["descripcion"] == "Descripción nueva"


def test_editar_con_titulo_vacio_devuelve_400(client, tarea_creada):
    resp = client.put(f"/api/tareas/{tarea_creada['id']}", json={"titulo": " "})
    assert resp.status_code == 400


def test_editar_inexistente_devuelve_404(client):
    assert client.put("/api/tareas/999", json={"titulo": "x"}).status_code == 404


# PA-06: cambiar estado
def test_cambiar_estado(client, tarea_creada):
    url = f"/api/tareas/{tarea_creada['id']}/estado"
    for estado in ["en_progreso", "completada", "pendiente"]:
        resp = client.patch(url, json={"estado": estado})
        assert resp.status_code == 200
        assert resp.get_json()["estado"] == estado


# PA-07: estado inválido
def test_cambiar_a_estado_invalido_devuelve_400(client, tarea_creada):
    resp = client.patch(f"/api/tareas/{tarea_creada['id']}/estado", json={"estado": "cancelada"})
    assert resp.status_code == 400


# PA-08: eliminar y luego consultar
def test_eliminar_tarea(client, tarea_creada):
    url = f"/api/tareas/{tarea_creada['id']}"
    assert client.delete(url).status_code == 204
    assert client.get(url).status_code == 404
    assert client.delete(url).status_code == 404


# PA-09: endpoint de salud
def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"


def test_pagina_principal(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert "Gestor de Tareas" in resp.get_data(as_text=True)
