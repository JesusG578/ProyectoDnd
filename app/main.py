from __future__ import annotations

import sys
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.db import (
    get_categories_catalog,
    get_section_counts,
    get_section_item_detail,
    get_weapon_references,
    init_db,
    query_section_items,
)


def _resolve_static_dir() -> Path:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS) / "app" / "static"
    return Path(__file__).resolve().parent / "static"


STATIC_DIR = _resolve_static_dir()

MANUAL_SECTIONS: list[dict[str, Any]] = [
    {
        "id": "clases",
        "title": "Clases",
        "description": "Arquetipos, progresión de niveles, rasgos y subclases.",
        "search_placeholder": "Buscar clases...",
        "fields": ["Dado de golpe", "Competencias", "Subclases"],
    },
    {
        "id": "razas",
        "title": "Razas",
        "description": "Linajes, características innatas y herencia cultural.",
        "search_placeholder": "Buscar razas...",
        "fields": ["Tamaño", "Velocidad", "Rasgos raciales"],
    },
    {
        "id": "trasfondos",
        "title": "Trasfondos",
        "description": "Orígenes del personaje, dotes de origen y equipo inicial.",
        "search_placeholder": "Buscar trasfondos...",
        "fields": ["Características", "Dote de origen", "Habilidades"],
    },
    {
        "id": "dotes",
        "title": "Dotes",
        "description": "Dotes de Origen, Generales, Estilos de Combate y Hazañas Épicas.",
        "search_placeholder": "Buscar dotes en español o inglés...",
        "fields": ["Origen", "General", "Estilo de Combate", "Hazaña Épica"],
    },
    {
        "id": "conjuros",
        "title": "Conjuros",
        "description": "Grimorio bilingüe, escuelas de magia, componentes y efectos.",
        "search_placeholder": "Buscar conjuros (ES / EN)...",
        "fields": ["Nivel", "Escuela", "Componentes"],
    },
    {
        "id": "equipo-armas",
        "title": "Equipo y Armas",
        "description": "Armas con Maestría 2024, armaduras, herramientas y equipo básico.",
        "search_placeholder": "Buscar armas, armaduras, herramientas o equipo...",
        "fields": ["Armas", "Maestrías", "Armaduras", "Herramientas", "Equipo"],
    },
    {
        "id": "objetos-magicos",
        "title": "Objetos Mágicos",
        "description": "Pociones, pergaminos, artefactos y equipo encantado.",
        "search_placeholder": "Buscar objetos mágicos...",
        "fields": ["Rareza", "Tipo", "Sintonización"],
    },
]

VALID_SECTION_IDS = {section["id"] for section in MANUAL_SECTIONS}
SECTION_TITLES = {section["id"]: section["title"] for section in MANUAL_SECTIONS}


@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="ProyectoDnd",
    description="Compendio y API de D&D 2024",
    version="0.2.1",
    lifespan=lifespan,
)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/", include_in_schema=False)
def read_root():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/manuales/secciones")
def get_manual_sections():
    counts = get_section_counts()
    sections = [{**section, "count": counts.get(section["id"], 0)} for section in MANUAL_SECTIONS]
    return {"sections": sections}


@app.get("/api/manuales/categorias")
def get_manual_categories(
    section_id: str | None = Query(default=None, description="Filtrar por sección específica"),
):
    if section_id and section_id not in VALID_SECTION_IDS:
        raise HTTPException(status_code=404, detail="Sección no encontrada")

    groups = get_categories_catalog(section_id=section_id, only_with_items=False)
    by_section: list[dict[str, Any]] = []
    section_order = [section_id] if section_id else [s["id"] for s in MANUAL_SECTIONS]

    for sid in section_order:
        sec_groups = [g for g in groups if g["section_id"] == sid]
        total_categories = sum(len(g["options"]) for g in sec_groups)
        by_section.append(
            {
                "section_id": sid,
                "section_title": SECTION_TITLES[sid],
                "total_categories": total_categories,
                "groups": sec_groups,
            }
        )

    return {"sections": by_section}


@app.get("/api/manuales/referencias/armas")
def get_weapon_reference_rules():
    return get_weapon_references()


@app.get("/api/manuales/{section_id}")
def list_manual_section_items(
    section_id: str,
    q: str = Query(default="", description="Búsqueda por nombre ES/EN o texto"),
    cat: list[str] = Query(default=[], description="IDs de categorías seleccionadas (multi-check)"),
):
    if section_id not in VALID_SECTION_IDS:
        raise HTTPException(status_code=404, detail="Sección no encontrada")

    result = query_section_items(
        section_id,
        q=q,
        selected_categories=cat,
    )
    return {"section_id": section_id, **result}


@app.get("/api/manuales/{section_id}/{item_id}")
def get_manual_item(section_id: str, item_id: str):
    if section_id not in VALID_SECTION_IDS:
        raise HTTPException(status_code=404, detail="Sección no encontrada")

    detail = get_section_item_detail(section_id, item_id)
    if detail is None:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return {"section_id": section_id, "item": detail}


@app.get("/health")
def health_check():
    return {"status": "ok"}
