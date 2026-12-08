// Interfaz del Gestor de Tareas: consume la API REST con fetch.
const API = "/api/tareas";
const NOMBRES = { pendiente: "Pendiente", en_progreso: "En progreso", completada: "Completada" };

const form = document.getElementById("form-tarea");
const campoId = document.getElementById("tarea-id");
const campoTitulo = document.getElementById("titulo");
const campoDesc = document.getElementById("descripcion");
const btnGuardar = document.getElementById("btn-guardar");
const btnCancelar = document.getElementById("btn-cancelar");
const tituloForm = document.getElementById("titulo-form");
const mensaje = document.getElementById("mensaje");
const lista = document.getElementById("lista");
const vacio = document.getElementById("vacio");
const plantilla = document.getElementById("plantilla-tarea");

let filtroActual = "";

function mostrarMensaje(texto, tipo = "error") {
  mensaje.textContent = texto;
  mensaje.className = "mensaje " + tipo;
  mensaje.hidden = false;
  setTimeout(() => { mensaje.hidden = true; }, 4000);
}

async function pedir(url, opciones = {}) {
  const resp = await fetch(url, {
    headers: { "Content-Type": "application/json" },
    ...opciones,
  });
  if (resp.status === 204) return null;
  const datos = await resp.json();
  if (!resp.ok) throw new Error(datos.error || "Error inesperado");
  return datos;
}

async function cargarTareas() {
  const url = filtroActual ? `${API}?estado=${filtroActual}` : API;
  try {
    const tareas = await pedir(url);
    lista.replaceChildren(...tareas.map(crearElemento));
    vacio.hidden = tareas.length > 0;
  } catch (e) {
    mostrarMensaje(e.message);
  }
}

function crearElemento(tarea) {
  const li = plantilla.content.firstElementChild.cloneNode(true);
  // textContent evita inyectar HTML escrito por el usuario (seguridad básica)
  li.querySelector(".tarea-titulo").textContent = tarea.titulo;
  li.querySelector(".tarea-desc").textContent = tarea.descripcion;
  li.querySelector(".tarea-fecha").textContent =
    "Creada: " + new Date(tarea.creada_en).toLocaleString("es-DO");
  const etiqueta = li.querySelector(".estado");
  etiqueta.textContent = NOMBRES[tarea.estado];
  etiqueta.classList.add(tarea.estado);
  if (tarea.estado === "completada") li.classList.add("hecha");

  const select = li.querySelector(".sel-estado");
  select.value = tarea.estado;
  select.addEventListener("change", () => cambiarEstado(tarea.id, select.value));
  li.querySelector(".btn-editar").addEventListener("click", () => iniciarEdicion(tarea));
  li.querySelector(".btn-eliminar").addEventListener("click", () => eliminar(tarea));
  return li;
}

async function cambiarEstado(id, estado) {
  try {
    await pedir(`${API}/${id}/estado`, { method: "PATCH", body: JSON.stringify({ estado }) });
    mostrarMensaje("Estado actualizado.", "ok");
  } catch (e) {
    mostrarMensaje(e.message);
  }
  cargarTareas();
}

async function eliminar(tarea) {
  if (!confirm(`¿Eliminar la tarea "${tarea.titulo}"?`)) return;
  try {
    await pedir(`${API}/${tarea.id}`, { method: "DELETE" });
    mostrarMensaje("Tarea eliminada.", "ok");
    if (campoId.value === String(tarea.id)) salirEdicion();
  } catch (e) {
    mostrarMensaje(e.message);
  }
  cargarTareas();
}

function iniciarEdicion(tarea) {
  campoId.value = tarea.id;
  campoTitulo.value = tarea.titulo;
  campoDesc.value = tarea.descripcion;
  tituloForm.textContent = "Editar tarea";
  btnGuardar.textContent = "Guardar cambios";
  btnCancelar.hidden = false;
  campoTitulo.focus();
}

function salirEdicion() {
  form.reset();
  campoId.value = "";
  tituloForm.textContent = "Nueva tarea";
  btnGuardar.textContent = "Crear tarea";
  btnCancelar.hidden = true;
}

form.addEventListener("submit", async (evento) => {
  evento.preventDefault();
  const cuerpo = JSON.stringify({ titulo: campoTitulo.value, descripcion: campoDesc.value });
  const id = campoId.value;
  try {
    if (id) {
      await pedir(`${API}/${id}`, { method: "PUT", body: cuerpo });
      mostrarMensaje("Tarea actualizada.", "ok");
    } else {
      await pedir(API, { method: "POST", body: cuerpo });
      mostrarMensaje("Tarea creada.", "ok");
    }
    salirEdicion();
    cargarTareas();
  } catch (e) {
    mostrarMensaje(e.message);
  }
});

btnCancelar.addEventListener("click", salirEdicion);

document.querySelectorAll(".filtro").forEach((boton) => {
  boton.addEventListener("click", () => {
    document.querySelectorAll(".filtro").forEach((b) => b.classList.remove("activo"));
    boton.classList.add("activo");
    filtroActual = boton.dataset.estado;
    cargarTareas();
  });
});

cargarTareas();
