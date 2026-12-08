"""Pruebas unitarias de las validaciones (PU-01 a PU-04)."""
import pytest

from app.services import ErrorValidacion, validar_descripcion, validar_estado, validar_titulo


# PU-01: título vacío o solo espacios
@pytest.mark.parametrize("titulo", ["", "   ", None, 123])
def test_titulo_vacio_o_invalido_se_rechaza(titulo):
    with pytest.raises(ErrorValidacion):
        validar_titulo(titulo)


def test_titulo_valido_se_limpia_de_espacios():
    assert validar_titulo("  Estudiar DevOps  ") == "Estudiar DevOps"


# PU-02: título de más de 100 caracteres
def test_titulo_muy_largo_se_rechaza():
    with pytest.raises(ErrorValidacion):
        validar_titulo("a" * 101)


def test_titulo_de_100_caracteres_se_acepta():
    assert len(validar_titulo("a" * 100)) == 100


# PU-03: los tres estados permitidos
@pytest.mark.parametrize("estado", ["pendiente", "en_progreso", "completada"])
def test_estados_validos_se_aceptan(estado):
    assert validar_estado(estado) == estado


# PU-04: estado inexistente
@pytest.mark.parametrize("estado", ["cancelada", "", None, "Pendiente"])
def test_estado_invalido_se_rechaza(estado):
    with pytest.raises(ErrorValidacion):
        validar_estado(estado)


def test_descripcion_opcional_y_limite():
    assert validar_descripcion(None) == ""
    with pytest.raises(ErrorValidacion):
        validar_descripcion("x" * 501)
