"""Fábrica de la aplicación Flask del Sistema de Gestión de Tareas."""
import logging
import os
import time

from flask import Flask, g, request
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def _database_url():
    """Lee DATABASE_URL; si no existe usa SQLite local.

    Render entrega URLs que empiezan con "postgres://" o "postgresql://".
    SQLAlchemy necesita indicar el driver psycopg (versión 3).
    """
    url = os.environ.get("DATABASE_URL", "sqlite:///tareas.db")
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql+psycopg://", 1)
    elif url.startswith("postgresql://"):
        url = url.replace("postgresql://", "postgresql+psycopg://", 1)
    return url


def create_app(config=None):
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = _database_url()
    app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {"pool_pre_ping": True}
    app.json.ensure_ascii = False
    if config:
        app.config.update(config)

    db.init_app(app)

    from . import routes

    app.register_blueprint(routes.bp)

    with app.app_context():
        db.create_all()

    _configurar_logs(app)
    return app


def _configurar_logs(app):
    """Registra cada petición: método, ruta, código y duración (monitoreo)."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )
    logger = logging.getLogger("gestor_tareas")

    @app.before_request
    def _inicio():
        g.inicio = time.perf_counter()

    @app.after_request
    def _registrar(response):
        duracion_ms = (time.perf_counter() - g.get("inicio", time.perf_counter())) * 1000
        logger.info(
            "%s %s -> %s (%.1f ms)",
            request.method,
            request.path,
            response.status_code,
            duracion_ms,
        )
        return response
