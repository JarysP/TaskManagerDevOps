# Gestor de Tareas DevOps

<!-- Cuando el repositorio exista en GitHub, reemplazar USUARIO y descomentar la insignia de CI:
![CI](https://github.com/USUARIO/gestor-tareas-devops/actions/workflows/ci.yml/badge.svg)
-->

Sistema de Gestión de Tareas (CRUD) desarrollado como proyecto académico para aplicar prácticas **DevOps**:
control de versiones con Git y GitHub, integración continua con GitHub Actions, pruebas automatizadas con pytest,
despliegue continuo en Render y monitoreo básico.

- **Aplicación desplegada:** [Colocar enlace de Render]
- **Repositorio:** [Colocar enlace del repositorio]

## Funcionalidades

- Crear tareas con título (obligatorio) y descripción (opcional).
- Consultar y listar tareas, de la más reciente a la más antigua.
- Filtrar por estado: pendiente, en progreso, completada.
- Editar título y descripción.
- Cambiar el estado de una tarea.
- Eliminar tareas (con confirmación).
- Endpoint de salud `/health` para monitoreo.

## Tecnologías

| Capa | Tecnología |
| --- | --- |
| Lenguaje | Python 3.12 |
| Framework web | Flask 3.1 |
| Acceso a datos | Flask-SQLAlchemy (SQLite en local y pruebas, PostgreSQL en Render) |
| Servidor de producción | Gunicorn |
| Interfaz | HTML, CSS y JavaScript (fetch) |
| Pruebas | pytest + pytest-cov |
| CI | GitHub Actions |
| Despliegue y monitoreo | Render (plan gratuito): logs, métricas y health check |
| Seguridad | Dependabot, secret scanning de GitHub, variables de entorno |

## Estructura del repositorio

```text
.github/workflows/ci.yml   Pipeline de CI
.github/dependabot.yml     Alertas de dependencias
.github/ISSUE_TEMPLATE/    Plantillas de issues
app/                       Código de la aplicación (rutas, lógica, modelo, interfaz)
tests/                     Pruebas unitarias y de API
docs/                      Pruebas funcionales y evidencias
render.yaml                Blueprint de Render (infraestructura como código)
run.py                     Punto de entrada
```

## Ejecutar en local

Requisitos: Python 3.12 (3.10 o superior también funciona) y Git.

```bash
git clone [Colocar enlace del repositorio]
cd gestor-tareas-devops

python -m venv .venv
# Windows:  .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements-dev.txt
python run.py
```

Abrir http://127.0.0.1:5000 en el navegador. En local los datos se guardan en `instance/tareas.db` (SQLite).

## Ejecutar las pruebas

```bash
pytest                                   # todas las pruebas
pytest --cov=app --cov-report=term-missing   # con reporte de cobertura
```

## API REST

| Método | Ruta | Acción |
| --- | --- | --- |
| GET | `/api/tareas` | Listar (opcional `?estado=pendiente`) |
| GET | `/api/tareas/<id>` | Consultar una tarea |
| POST | `/api/tareas` | Crear `{"titulo": "...", "descripcion": "..."}` |
| PUT | `/api/tareas/<id>` | Editar título y descripción |
| PATCH | `/api/tareas/<id>/estado` | Cambiar estado `{"estado": "en_progreso"}` |
| DELETE | `/api/tareas/<id>` | Eliminar |
| GET | `/health` | Estado del servicio y la base de datos |

Estados válidos: `pendiente`, `en_progreso`, `completada`.

## Flujo de trabajo (GitHub Flow)

1. Crear un issue para cada funcionalidad o error.
2. Crear una rama: `git checkout -b feature/nombre`.
3. Hacer commits pequeños con prefijos: `feat:`, `fix:`, `test:`, `ci:`, `docs:`.
4. Subir la rama y abrir un pull request hacia `main` que mencione el issue (`Closes #N`).
5. GitHub Actions ejecuta las pruebas; solo se fusiona con la CI en verde.
6. Al fusionar en `main`, Render despliega automáticamente si los checks pasan.

## Despliegue en Render

1. Crear una cuenta gratuita en Render y conectar GitHub.
2. **New > Blueprint** y seleccionar este repositorio. Render lee `render.yaml` y crea el servicio web y la base de datos PostgreSQL.
3. El servicio usa `autoDeployTrigger: checksPass`: solo despliega si las pruebas de GitHub Actions pasan.

Limitaciones del plan gratuito (documentadas para el proyecto):

- El servicio se suspende tras 15 minutos sin tráfico y tarda alrededor de un minuto en volver.
- La base de datos gratuita vence 30 días después de crearse. Crearla cerca de la fecha de entrega.

## Monitoreo

- `GET /health` devuelve `{"status": "ok", "database": "ok"}` o código 503 si la base de datos falla.
- Cada petición se registra en los logs con método, ruta, código y duración (pestaña **Logs** de Render).
- CPU y memoria en la pestaña **Metrics** de Render.

## Enlaces del proyecto

- ENLACE DEL PROYECTO DEVOPS: [Colocar enlace del repositorio o proyecto]
- GRABACIÓN DE LA PRESENTACIÓN: [Colocar enlace de la grabación]
