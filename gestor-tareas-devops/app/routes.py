"""Rutas HTTP: API REST en JSON, endpoint de salud y página web."""
from flask import Blueprint, jsonify, render_template, request
from sqlalchemy import text

from . import db, services

bp = Blueprint("tareas", __name__)


def _error(mensaje, codigo):
    return jsonify({"error": mensaje}), codigo


@bp.errorhandler(services.ErrorValidacion)
def _validacion(err):
    return _error(str(err), 400)


@bp.errorhandler(services.TareaNoEncontrada)
def _no_encontrada(err):
    return _error(str(err), 404)


def _cuerpo_json():
    datos = request.get_json(silent=True)
    if not isinstance(datos, dict):
        raise services.ErrorValidacion("El cuerpo debe ser un objeto JSON.")
    return datos


# ---------- Página web ----------

@bp.get("/")
def inicio():
    return render_template("index.html")


# ---------- Monitoreo ----------

@bp.get("/health")
def health():
    try:
        db.session.execute(text("SELECT 1"))
    except Exception:  # la base de datos no responde
        return jsonify({"status": "error", "database": "no disponible"}), 503
    return jsonify({"status": "ok", "database": "ok"})


# ---------- API REST ----------

@bp.get("/api/tareas")
def listar():
    estado = request.args.get("estado") or None
    tareas = services.listar_tareas(estado)
    return jsonify([t.to_dict() for t in tareas])


@bp.get("/api/tareas/<int:tarea_id>")
def consultar(tarea_id):
    return jsonify(services.obtener_tarea(tarea_id).to_dict())


@bp.post("/api/tareas")
def crear():
    datos = _cuerpo_json()
    tarea = services.crear_tarea(datos.get("titulo"), datos.get("descripcion"))
    return jsonify(tarea.to_dict()), 201


@bp.put("/api/tareas/<int:tarea_id>")
def editar(tarea_id):
    datos = _cuerpo_json()
    tarea = services.editar_tarea(tarea_id, datos.get("titulo"), datos.get("descripcion"))
    return jsonify(tarea.to_dict())


@bp.patch("/api/tareas/<int:tarea_id>/estado")
def cambiar_estado(tarea_id):
    datos = _cuerpo_json()
    tarea = services.cambiar_estado(tarea_id, datos.get("estado"))
    return jsonify(tarea.to_dict())


@bp.delete("/api/tareas/<int:tarea_id>")
def eliminar(tarea_id):
    services.eliminar_tarea(tarea_id)
    return "", 204
