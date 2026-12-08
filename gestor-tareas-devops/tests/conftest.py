"""Configuración compartida de pytest: una base SQLite en memoria por prueba."""
import pytest

from app import create_app, db


@pytest.fixture
def app():
    app = create_app(
        {"TESTING": True, "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"}
    )
    with app.app_context():
        yield app
        db.session.remove()
        db.drop_all()
        db.engine.dispose()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def tarea_creada(client):
    resp = client.post("/api/tareas", json={"titulo": "Tarea base", "descripcion": "Inicial"})
    return resp.get_json()
