"""Punto de entrada.

Producción (Render):  gunicorn run:app
Desarrollo local:      python run.py
"""
from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
