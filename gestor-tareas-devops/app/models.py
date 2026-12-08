"""Modelo de datos: una sola entidad, Tarea."""
from datetime import datetime, timezone

from . import db

ESTADOS = ("pendiente", "en_progreso", "completada")


def _ahora():
    return datetime.now(timezone.utc)


def _iso_utc(fecha):
    # SQLite no guarda la zona horaria; se asume UTC para que el navegador
    # convierta bien la hora a la zona local del usuario.
    if fecha.tzinfo is None:
        fecha = fecha.replace(tzinfo=timezone.utc)
    return fecha.isoformat()


class Tarea(db.Model):
    __tablename__ = "tareas"

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.String(500), nullable=False, default="")
    estado = db.Column(db.String(20), nullable=False, default="pendiente")
    creada_en = db.Column(db.DateTime(timezone=True), nullable=False, default=_ahora)
    actualizada_en = db.Column(
        db.DateTime(timezone=True), nullable=False, default=_ahora, onupdate=_ahora
    )

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "descripcion": self.descripcion,
            "estado": self.estado,
            "creada_en": _iso_utc(self.creada_en),
            "actualizada_en": _iso_utc(self.actualizada_en),
        }
