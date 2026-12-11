from fastapi import FastAPI

app = FastAPI(
    title="ProyectoDnd API",
    description="API en Python con FastAPI",
    version="0.1.0",
)


@app.get("/")
def read_root():
    return {"message": "ProyectoDnd API funcionando"}


@app.get("/health")
def health_check():
    return {"status": "ok"}
