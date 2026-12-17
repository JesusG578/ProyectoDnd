# ProyectoDnd

Aplicación de compendio para D&D construida con [FastAPI](https://fastapi.tiangolo.com/) y ventana de escritorio con [pywebview](https://pywebview.flowrl.com/).

## Requisitos

- Python 3.10+ (Windows con Edge WebView2 para modo escritorio)

## Instalación

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Ejecución en modo desarrollo

- **En navegador (recarga automática):**
  ```powershell
  uvicorn app.main:app --reload
  ```
  - Interfaz: http://127.0.0.1:8000
  - Swagger UI: http://127.0.0.1:8000/docs

- **En ventana de escritorio:**
  ```powershell
  python launcher.py
  ```

## Generar el ejecutable (`.exe`)

```powershell
.\build_exe.ps1
```

Esto genera el ejecutable independiente en `dist\ProyectoDnd.exe`.
