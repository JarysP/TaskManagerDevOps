"""Lógica de negocio: validaciones y operaciones CRUD sobre las tareas."""
from . import db
from .models import ESTADOS, Tarea

MAX_TITULO = 100
MAX_DESCRIPCION = 500


class ErrorValidacion(ValueError):
    """Dato enviado por el usuario que no cumple las reglas."""


class TareaNoEncontrada(LookupError):
    """La tarea solicitada no existe."""


# ---------- Validaciones (probadas con pruebas unitarias) ----------

def validar_titulo(titulo):
    if not isinstance(titulo, str) or not titulo.strip():
        raise ErrorValidacion("El título es obligatorio.")
    titulo = titulo.strip()
    if len(titulo) > MAX_TITULO:
        raise ErrorValidacion(f"El título no puede superar {MAX_TITULO} caracteres.")
    return titulo


def validar_descripcion(descripcion):
    if descripcion is None:
        return ""
    if not isinstance(descripcion, str):
        raise ErrorValidacion("La descripción debe ser texto.")
    descripcion = descripcion.strip()
    if len(descripcion) > MAX_DESCRIPCION:
        raise ErrorValidacion(
            f"La descripción no puede superar {MAX_DESCRIPCION} caracteres."
        )
    return descripcion


def validar_estado(estado):
    if estado not in ESTADOS:
        raise ErrorValidacion(
            "Estado no válido. Use: " + ", ".join(ESTADOS) + "."
        )
    return estado


# ---------- Operaciones CRUD ----------

def listar_tareas(estado=None):
    consulta = db.select(Tarea).order_by(Tarea.creada_en.desc(), Tarea.id.desc())
    if estado is not None:
        consulta = consulta.where(Tarea.estado == validar_estado(estado))
    return db.session.scalars(consulta).all()


def obtener_tarea(tarea_id):
    tarea = db.session.get(Tarea, tarea_id)
    if tarea is None:
        raise TareaNoEncontrada(f"No existe la tarea {tarea_id}.")
    return tarea


def crear_tarea(titulo, descripcion=None):
    tarea = Tarea(
        titulo=validar_titulo(titulo),
        descripcion=validar_descripcion(descripcion),
        estado="pendiente",
    )
    db.session.add(tarea)
    db.session.commit()
    return tarea


def editar_tarea(tarea_id, titulo, descripcion=None):
    tarea = obtener_tarea(tarea_id)
    tarea.titulo = validar_titulo(titulo)
    tarea.descripcion = validar_descripcion(descripcion)
    db.session.commit()
    return tarea


def cambiar_estado(tarea_id, estado):
    tarea = obtener_tarea(tarea_id)
    tarea.estado = validar_estado(estado)
    db.session.commit()
    return tarea


def eliminar_tarea(tarea_id):
    tarea = obtener_tarea(tarea_id)
    db.session.delete(tarea)
    db.session.commit()
