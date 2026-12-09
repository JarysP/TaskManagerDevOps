# Gestor de Tareas DevOps

[![CI](https://github.com/JarysP/TaskManagerDevOps/actions/workflows/ci.yml/badge.svg)](https://github.com/JarysP/TaskManagerDevOps/actions/workflows/ci.yml)

Sistema de Gestión de Tareas (CRUD) desarrollado como proyecto académico para aplicar prácticas **DevOps**:
control de versiones con Git y GitHub, planificación con Issues y Projects, integración continua con GitHub Actions,
pruebas automatizadas con pytest y un despliegue continuo diseñado para Render.

| Parte del proyecto | Estado |
| --- | --- |
| Código, 32 pruebas automatizadas (98 % de cobertura) | Real |
| Integración continua en GitHub Actions, obligatoria para fusionar en `main` | Real |
| Issues, tablero de Projects, GitHub Flow, Dependabot y GitGuardian | Real |
| Pruebas funcionales PF-01 a PF-08 | Reales, en entorno local |
| Despliegue continuo en Render | **Simulado:** diseñado en `render.yaml`, no ejecutado |

- **Repositorio:** https://github.com/JarysP/TaskManagerDevOps
- **Aplicación desplegada:** no hay URL pública, porque el despliegue en Render se simuló.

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
| Acceso a datos | Flask-SQLAlchemy (SQLite en local y pruebas; PostgreSQL previsto en Render) |
| Servidor de producción | Gunicorn |
| Interfaz | HTML, CSS y JavaScript (fetch) |
| Pruebas | pytest + pytest-cov; Playwright para las pruebas funcionales |
| CI | GitHub Actions |
| Despliegue (diseñado) | Render, plan gratuito, mediante Blueprint |
| Seguridad | Dependabot, GitGuardian, rama `main` protegida, variables de entorno |

## Estructura del repositorio

```text
.github/workflows/ci.yml          Pipeline de CI
.github/dependabot.yml            Revisión semanal de dependencias
.github/ISSUE_TEMPLATE/           Plantillas de issues
gestor-tareas-devops/
  app/                            Código de la aplicación (rutas, lógica, modelo, interfaz)
  tests/                          Pruebas unitarias y de API
  docs/trazabilidad.md            Requisito → issue → endpoint → pruebas
  docs/pruebas-funcionales.md     Resultados de las pruebas funcionales
  render.yaml                     Blueprint de Render (infraestructura como código)
  run.py                          Punto de entrada
render.yaml                       Blueprint en la raíz (con rootDir), donde Render lo busca
```

## Ejecutar en local

Requisitos: Python 3.12 (3.10 o superior también funciona) y Git.

```bash
git clone https://github.com/JarysP/TaskManagerDevOps.git
cd TaskManagerDevOps/gestor-tareas-devops

python -m venv .venv
# Windows:  .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements-dev.txt
python run.py
```

Abrir http://127.0.0.1:5000 en el navegador. En local los datos se guardan en SQLite.

Para arrancar como lo haría Render: `gunicorn run:app` (en Linux o macOS).

## Ejecutar las pruebas

```bash
pytest                                       # todas las pruebas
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
2. Crear una rama, por ejemplo `fix/pytest-pythonpath` o `test/pruebas-funcionales`.
3. Hacer commits con prefijos de Conventional Commits: `feat:`, `fix:`, `test:`, `ci:`, `docs:`, `chore:`.
4. Abrir un pull request hacia `main` que mencione el issue (`Closes #N`).
5. GitHub Actions ejecuta las pruebas. La regla de protección de `main` no deja fusionar sin el check en verde.
6. Al fusionar, el issue se cierra y la tarjeta pasa a "Done" en el tablero.

Ejemplos reales: PR #4 (corrigió el fallo inicial del CI) y PR #15 (resultados de pruebas funcionales).

## Despliegue en Render (diseñado, no ejecutado)

`render.yaml` describe un servicio web gratuito que arranca con `gunicorn run:app`, una base de datos PostgreSQL
gratuita y la regla `autoDeployTrigger: checksPass`, que despliega solo si GitHub Actions pasa.
Render comprobaría `/health` antes de dar por bueno cada despliegue.

Para ponerlo en marcha bastaría con crear una cuenta gratuita en Render, conectar GitHub y elegir
**New > Blueprint** con este repositorio. Limitaciones del plan gratuito: el servicio se suspende tras
15 minutos sin tráfico y la base de datos gratuita vence a los 30 días.

## Monitoreo

- `GET /health` devuelve `{"status": "ok", "database": "ok"}`, o código 503 si la base de datos falla.
- Cada petición se registra en los logs con método, ruta, código y duración.

## Uso de inteligencia artificial

El código, las pruebas y la documentación se escribieron con ayuda de Claude (Anthropic). Los commits figuran a nombre
de JarysP porque se hicieron desde su cuenta, con su autorización.

## Enlaces del proyecto

- ENLACE DEL PROYECTO DEVOPS: https://github.com/JarysP/TaskManagerDevOps
- GRABACIÓN DE LA PRESENTACIÓN: [Colocar enlace de la grabación]
