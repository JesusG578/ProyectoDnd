from __future__ import annotations

import re
import unicodedata
from typing import Any


def slugify_category(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii").lower()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_text).strip("-")
    return slug or "otros"


def make_category_id(section_id: str, group_key: str, value: str) -> str:
    return f"{section_id}:{group_key}:{slugify_category(value)}"


def _group(
    section_id: str,
    group_key: str,
    group_label: str,
    match_mode: str,
    entries: list[tuple[str, str] | str],
    group_order: int,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for idx, entry in enumerate(entries, start=1):
        if isinstance(entry, tuple):
            value, label = entry
        else:
            value, label = entry, entry
        rows.append(
            {
                "id": make_category_id(section_id, group_key, value),
                "section_id": section_id,
                "group_key": group_key,
                "group_label": group_label,
                "match_mode": match_mode,
                "value": value,
                "label": label,
                "group_order": group_order,
                "sort_order": idx,
            }
        )
    return rows


# =============================================================================
# LISTA MAESTRA DE CATEGORÍAS DEL COMPENDIO D&D 2024 (7 SECCIONES)
# match_mode:
#   - "any": varias casillas dentro del mismo grupo actúan como OR
#   - "all": varias casillas dentro del mismo grupo actúan como AND (etiquetas compartidas)
# Entre grupos distintos siempre se combinan con AND.
# =============================================================================

# =============================================================================
# MANUALES / FUENTES DISPONIBLES (aplicado a las 7 secciones)
# =============================================================================

MANUAL_SOURCES: list[tuple[str, str]] = [
    ("5e-2024", "5e 2024"),
]

ALL_SECTIONS = [
    "clases",
    "razas",
    "trasfondos",
    "dotes",
    "conjuros",
    "equipo-armas",
    "objetos-magicos",
]

CATEGORIES_DATA: list[dict[str, Any]] = [
    *[
        row
        for sid in ALL_SECTIONS
        for row in _group(sid, "manual", "Manual", "any", MANUAL_SOURCES, group_order=0)
    ],
    # -------------------------------------------------------------------------
    # DOTES (Cap. 5)
    # -------------------------------------------------------------------------
    *_group(
        "dotes",
        "category",
        "Categoría de dote",
        "any",
        ["Origen", "General", "Estilo de Combate", "Hazaña Épica"],
        group_order=1,
    ),
    *_group(
        "dotes",
        "trait",
        "Atributos",
        "all",
        [
            ("repetible", "Repetible"),
            ("sin-prerrequisito", "Sin prerrequisito"),
            ("con-prerrequisito", "Con prerrequisito"),
        ],
        group_order=2,
    ),
    # -------------------------------------------------------------------------
    # EQUIPO Y ARMAS (Cap. 6)
    # -------------------------------------------------------------------------
    *_group(
        "equipo-armas",
        "kind",
        "Tipo principal",
        "any",
        ["Arma", "Armadura", "Herramienta", "Equipo de Aventura", "Montura y Vehículo"],
        group_order=1,
    ),
    *_group(
        "equipo-armas",
        "subcategory",
        "Subcategoría",
        "any",
        [
            "Cuerpo a cuerpo simple",
            "A distancia simple",
            "Cuerpo a cuerpo marcial",
            "A distancia marcial",
            "Armadura ligera",
            "Armadura media",
            "Armadura pesada",
            "Escudo",
            "Herramienta de artesano",
            "Otra herramienta",
            "Munición",
            "Foco de conjuración",
            "Consumible",
            "Paquete",
            "Equipo general",
            "Montura",
            "Vehículo terrestre",
            "Arneses y sillas",
            "Vehículo acuático/aéreo",
        ],
        group_order=2,
    ),
    *_group(
        "equipo-armas",
        "damage_type",
        "Tipo de daño",
        "any",
        ["Contundente", "Cortante", "Perforante"],
        group_order=3,
    ),
    *_group(
        "equipo-armas",
        "mastery",
        "Maestría de arma (2024)",
        "any",
        [
            ("cortar", "Cortar (Cleave)"),
            ("rozar", "Rozar (Graze)"),
            ("tajo", "Tajo (Nick)"),
            ("empujar", "Empujar (Push)"),
            ("drenar", "Drenar (Sap)"),
            ("ralentizar", "Ralentizar (Slow)"),
            ("derribar", "Derribar (Topple)"),
            ("hostigar", "Hostigar (Vex)"),
        ],
        group_order=4,
    ),
    *_group(
        "equipo-armas",
        "property",
        "Propiedades de arma",
        "all",
        [
            ("municion", "Munición"),
            ("sutileza", "Sutileza"),
            ("pesada", "Pesada"),
            ("ligera", "Ligera"),
            ("recarga", "Recarga"),
            ("rango", "Rango"),
            ("alcance", "Alcance"),
            ("arrojadiza", "Arrojadiza"),
            ("dos-manos", "Dos Manos"),
            ("versatil", "Versátil"),
        ],
        group_order=5,
    ),
    *_group(
        "equipo-armas",
        "armor_trait",
        "Rasgos de armadura",
        "all",
        [
            ("sigilo-desventaja", "Desventaja en Sigilo"),
            ("requiere-fuerza", "Requiere Fuerza"),
        ],
        group_order=6,
    ),
    *_group(
        "equipo-armas",
        "tool_ability",
        "Característica de herramienta",
        "any",
        ["Fuerza", "Destreza", "Inteligencia", "Sabiduría", "Carisma"],
        group_order=7,
    ),
    # -------------------------------------------------------------------------
    # CONJUROS (Cap. 7)
    # -------------------------------------------------------------------------
    *_group(
        "conjuros",
        "level",
        "Nivel de conjuro",
        "any",
        [
            ("0", "Truco (Nivel 0)"),
            ("1", "Nivel 1"),
            ("2", "Nivel 2"),
            ("3", "Nivel 3"),
            ("4", "Nivel 4"),
            ("5", "Nivel 5"),
            ("6", "Nivel 6"),
            ("7", "Nivel 7"),
            ("8", "Nivel 8"),
            ("9", "Nivel 9"),
        ],
        group_order=1,
    ),
    *_group(
        "conjuros",
        "school",
        "Escuela de magia",
        "any",
        [
            "Abjuración",
            "Adivinación",
            "Conjuración",
            "Encantamiento",
            "Evocación",
            "Ilusión",
            "Nigromancia",
            "Transmutación",
        ],
        group_order=2,
    ),
    *_group(
        "conjuros",
        "class",
        "Lista de clase",
        "any",
        [
            ("bardo", "Bardo"),
            ("brujo", "Brujo"),
            ("clerigo", "Clérigo"),
            ("druida", "Druida"),
            ("guardabosques", "Guardabosques"),
            ("hechicero", "Hechicero"),
            ("mago", "Mago"),
            ("paladin", "Paladín"),
        ],
        group_order=3,
    ),
    *_group(
        "conjuros",
        "tag",
        "Etiquetas y componentes",
        "all",
        [
            ("concentracion", "Concentración"),
            ("ritual", "Ritual"),
            ("v", "Verbal (V)"),
            ("s", "Somático (S)"),
            ("m", "Material (M)"),
        ],
        group_order=4,
    ),
    # -------------------------------------------------------------------------
    # OBJETOS MÁGICOS (Cap. 6 + DMG)
    # -------------------------------------------------------------------------
    *_group(
        "objetos-magicos",
        "item_type",
        "Tipo de objeto",
        "any",
        [
            "Arma",
            "Armadura",
            "Anillo",
            "Bastón",
            "Objeto Maravilloso",
            "Pergamino",
            "Poción",
            "Vara",
            "Varita",
        ],
        group_order=1,
    ),
    *_group(
        "objetos-magicos",
        "rarity",
        "Rareza",
        "any",
        ["Común", "Poco común", "Raro", "Muy raro", "Legendario", "Artefacto", "Varía"],
        group_order=2,
    ),
    *_group(
        "objetos-magicos",
        "attunement",
        "Sintonización",
        "any",
        [
            ("requiere", "Requiere sintonización"),
            ("no-requiere", "Sin sintonización"),
        ],
        group_order=3,
    ),
    # -------------------------------------------------------------------------
    # CLASES (Cap. 3)
    # -------------------------------------------------------------------------
    *_group(
        "clases",
        "hit_die",
        "Dado de golpe",
        "any",
        ["d6", "d8", "d10", "d12"],
        group_order=1,
    ),
    *_group(
        "clases",
        "primary_ability",
        "Característica principal",
        "any",
        ["Fuerza", "Destreza", "Constitución", "Inteligencia", "Sabiduría", "Carisma"],
        group_order=2,
    ),
    *_group(
        "clases",
        "caster_type",
        "Tipo de lanzamiento",
        "any",
        ["Lanzador completo", "Semilanzador", "Magia de pacto", "Marcial"],
        group_order=3,
    ),
    # -------------------------------------------------------------------------
    # RAZAS (Cap. 4)
    # -------------------------------------------------------------------------
    *_group(
        "razas",
        "size",
        "Tamaño",
        "any",
        ["Pequeño", "Mediano", "Pequeño o Mediano"],
        group_order=1,
    ),
    *_group(
        "razas",
        "trait",
        "Rasgos compartidos",
        "all",
        [
            ("vision-oscuridad", "Visión en la Oscuridad"),
            ("conjuros-innatos", "Conjuros innatos"),
            ("resistencia-dano", "Resistencia a daño"),
        ],
        group_order=2,
    ),
    # -------------------------------------------------------------------------
    # TRASFONDOS (Cap. 4)
    # -------------------------------------------------------------------------
    *_group(
        "trasfondos",
        "ability",
        "Características elegibles",
        "all",
        ["Fuerza", "Destreza", "Constitución", "Inteligencia", "Sabiduría", "Carisma"],
        group_order=1,
    ),
    *_group(
        "trasfondos",
        "origin_feat",
        "Dote de origen",
        "any",
        [
            ("alerta", "Alerta"),
            ("artesano", "Artesano"),
            ("sanador", "Sanador"),
            ("afortunado", "Afortunado"),
            ("iniciado-en-magia", "Iniciado en Magia"),
            ("musico", "Músico"),
            ("atacante-salvaje", "Atacante Salvaje"),
            ("experto", "Hábil"),
            ("luchador-de-taberna", "Luchador de Taberna"),
            ("robusto", "Robusto"),
        ],
        group_order=2,
    ),
]
