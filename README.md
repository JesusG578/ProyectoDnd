# ProyectoDnd

API en Python construida con [FastAPI](https://fastapi.tiangolo.com/).

## Requisitos

- Python 3.10+

## Instalación y ejecución local

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

La documentación interactiva estará disponible en:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
