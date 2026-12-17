from __future__ import annotations

import json
import os
import shutil
import sqlite3
import sys
from collections import defaultdict
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator

SCHEMA_VERSION = "2"
SEED_VERSION = "2024.3.0"
DEFAULT_SOURCE = "5e 2024"

CLASS_LABELS = {
    "bardo": "Bardo",
    "brujo": "Brujo",
    "clerigo": "Clérigo",
    "druida": "Druida",
    "guardabosques": "Guardabosques",
    "hechicero": "Hechicero",
    "mago": "Mago",
    "paladin": "Paladín",
}

SCHEMA_SQL = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS meta (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

-- ============================================================================
-- 0. LISTA DE CATEGORÍAS Y ETIQUETAS COMPARTIDAS (TODAS LAS SECCIONES)
-- ============================================================================
CREATE TABLE IF NOT EXISTS categories (
    id TEXT PRIMARY KEY,
    section_id TEXT NOT NULL,
    group_key TEXT NOT NULL,
    group_label TEXT NOT NULL,
    match_mode TEXT NOT NULL DEFAULT 'any',
    value TEXT NOT NULL,
    label TEXT NOT NULL,
    group_order INTEGER NOT NULL DEFAULT 0,
    sort_order INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS idx_categories_section ON categories(section_id, group_order, sort_order);

CREATE TABLE IF NOT EXISTS item_categories (
    section_id TEXT NOT NULL,
    item_id TEXT NOT NULL,
    category_id TEXT NOT NULL REFERENCES categories(id) ON DELETE CASCADE,
    PRIMARY KEY (section_id, item_id, category_id)
);
CREATE INDEX IF NOT EXISTS idx_item_categories_cat ON item_categories(section_id, category_id);
CREATE INDEX IF NOT EXISTS idx_item_categories_item ON item_categories(section_id, item_id);

-- ============================================================================
-- 1. DOTES (Cap. 5)
-- ============================================================================
CREATE TABLE IF NOT EXISTS feats (
    id TEXT PRIMARY KEY,
    name_es TEXT NOT NULL,
    name_en TEXT NOT NULL,
    category TEXT NOT NULL,
    prerequisite TEXT,
    repeatable INTEGER NOT NULL DEFAULT 0,
    summary TEXT NOT NULL,
    benefits_json TEXT NOT NULL,
    source TEXT NOT NULL DEFAULT '5e 2024',
    page INTEGER
);
CREATE INDEX IF NOT EXISTS idx_feats_category ON feats(category);

-- ============================================================================
-- 2. EQUIPO Y ARMAS (Cap. 6)
-- ============================================================================
CREATE TABLE IF NOT EXISTS weapon_properties (
    id TEXT PRIMARY KEY,
    name_es TEXT NOT NULL,
    name_en TEXT NOT NULL,
    description TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS weapon_masteries (
    id TEXT PRIMARY KEY,
    name_es TEXT NOT NULL,
    name_en TEXT NOT NULL,
    description TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS equipment (
    id TEXT PRIMARY KEY,
    name_es TEXT NOT NULL,
    name_en TEXT NOT NULL,
    kind TEXT NOT NULL,
    subcategory TEXT NOT NULL,
    cost_text TEXT,
    cost_cp INTEGER,
    weight_text TEXT,
    weight_lb REAL,
    summary TEXT NOT NULL,
    description TEXT,
    details_json TEXT NOT NULL,
    source TEXT NOT NULL DEFAULT '5e 2024',
    page INTEGER
);
CREATE INDEX IF NOT EXISTS idx_equipment_kind ON equipment(kind);
CREATE INDEX IF NOT EXISTS idx_equipment_subcategory ON equipment(subcategory);

-- ============================================================================
-- 3. CONJUROS (Cap. 7 - Bilingüe ES/EN)
-- ============================================================================
CREATE TABLE IF NOT EXISTS spells (
    id TEXT PRIMARY KEY,
    name_es TEXT NOT NULL,
    name_en TEXT NOT NULL,
    level INTEGER NOT NULL,
    school TEXT NOT NULL,
    casting_time TEXT NOT NULL,
    range_text TEXT NOT NULL,
    components TEXT NOT NULL,
    material_desc TEXT,
    duration TEXT NOT NULL,
    concentration INTEGER NOT NULL DEFAULT 0,
    ritual INTEGER NOT NULL DEFAULT 0,
    summary TEXT NOT NULL,
    description TEXT NOT NULL,
    higher_levels TEXT,
    source TEXT NOT NULL DEFAULT '5e 2024',
    page INTEGER
);
CREATE INDEX IF NOT EXISTS idx_spells_level ON spells(level);
CREATE INDEX IF NOT EXISTS idx_spells_school ON spells(school);

CREATE TABLE IF NOT EXISTS spell_classes (
    spell_id TEXT NOT NULL REFERENCES spells(id) ON DELETE CASCADE,
    class_id TEXT NOT NULL,
    PRIMARY KEY (spell_id, class_id)
);

-- ============================================================================
-- 4. OBJETOS MÁGICOS (Cap. 6 + DMG futuro)
-- ============================================================================
CREATE TABLE IF NOT EXISTS magic_items (
    id TEXT PRIMARY KEY,
    name_es TEXT NOT NULL,
    name_en TEXT NOT NULL,
    item_type TEXT NOT NULL,
    rarity TEXT NOT NULL,
    requires_attunement INTEGER NOT NULL DEFAULT 0,
    attunement_req TEXT,
    cost_text TEXT,
    summary TEXT NOT NULL,
    description TEXT NOT NULL,
    source TEXT NOT NULL DEFAULT '5e 2024',
    page INTEGER
);
CREATE INDEX IF NOT EXISTS idx_magic_items_rarity ON magic_items(rarity);
CREATE INDEX IF NOT EXISTS idx_magic_items_type ON magic_items(item_type);

-- ============================================================================
-- 5. RAZAS / ESPECIES (Cap. 4)
-- ============================================================================
CREATE TABLE IF NOT EXISTS species (
    id TEXT PRIMARY KEY,
    name_es TEXT NOT NULL,
    name_en TEXT NOT NULL,
    creature_type TEXT NOT NULL,
    size TEXT NOT NULL,
    speed_ft INTEGER NOT NULL,
    darkvision_ft INTEGER NOT NULL DEFAULT 0,
    summary TEXT NOT NULL,
    description TEXT NOT NULL,
    source TEXT NOT NULL DEFAULT '5e 2024',
    page INTEGER
);

CREATE TABLE IF NOT EXISTS species_traits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    species_id TEXT NOT NULL REFERENCES species(id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    description TEXT NOT NULL,
    sort_order INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS species_spells (
    species_id TEXT NOT NULL REFERENCES species(id) ON DELETE CASCADE,
    spell_id TEXT NOT NULL REFERENCES spells(id) ON DELETE CASCADE,
    unlock_level INTEGER NOT NULL DEFAULT 1,
    notes TEXT,
    PRIMARY KEY (species_id, spell_id, unlock_level)
);

-- ============================================================================
-- 6. TRASFONDOS (Cap. 4 - enlazado a Dotes y Equipo)
-- ============================================================================
CREATE TABLE IF NOT EXISTS backgrounds (
    id TEXT PRIMARY KEY,
    name_es TEXT NOT NULL,
    name_en TEXT NOT NULL,
    abilities_json TEXT NOT NULL,
    feat_id TEXT REFERENCES feats(id),
    feat_notes TEXT,
    skills_json TEXT NOT NULL,
    tool_proficiency TEXT NOT NULL,
    equipment_option_a TEXT NOT NULL,
    equipment_option_b TEXT NOT NULL,
    summary TEXT NOT NULL,
    description TEXT NOT NULL,
    source TEXT NOT NULL DEFAULT '5e 2024',
    page INTEGER
);

-- ============================================================================
-- 7. CLASES Y SUBCLASES (Cap. 3)
-- ============================================================================
CREATE TABLE IF NOT EXISTS classes (
    id TEXT PRIMARY KEY,
    name_es TEXT NOT NULL,
    name_en TEXT NOT NULL,
    primary_ability TEXT NOT NULL,
    hit_die TEXT NOT NULL,
    saving_throws_json TEXT NOT NULL,
    skill_proficiencies TEXT NOT NULL,
    weapon_proficiencies TEXT NOT NULL,
    armor_training TEXT NOT NULL,
    starting_equipment TEXT NOT NULL,
    progression_json TEXT NOT NULL,
    summary TEXT NOT NULL,
    description TEXT NOT NULL,
    source TEXT NOT NULL DEFAULT '5e 2024',
    page INTEGER
);

CREATE TABLE IF NOT EXISTS subclasses (
    id TEXT PRIMARY KEY,
    class_id TEXT NOT NULL REFERENCES classes(id) ON DELETE CASCADE,
    name_es TEXT NOT NULL,
    name_en TEXT NOT NULL,
    summary TEXT NOT NULL,
    description TEXT NOT NULL,
    page INTEGER
);

CREATE TABLE IF NOT EXISTS class_features (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    class_id TEXT NOT NULL REFERENCES classes(id) ON DELETE CASCADE,
    subclass_id TEXT REFERENCES subclasses(id) ON DELETE CASCADE,
    level INTEGER NOT NULL,
    name TEXT NOT NULL,
    description TEXT NOT NULL,
    sort_order INTEGER NOT NULL DEFAULT 0
);
"""


def resolve_db_path() -> Path:
    """Devuelve la ruta escribible de la base de datos SQLite (dev o .exe)."""
    if getattr(sys, "frozen", False):
        local_app_data = os.environ.get("LOCALAPPDATA")
        base = Path(local_app_data) / "ProyectoDnd" if local_app_data else Path.home() / ".proyectodnd"
        base.mkdir(parents=True, exist_ok=True)
        target = base / "proyectodnd.db"

        if hasattr(sys, "_MEIPASS"):
            bundled = Path(sys._MEIPASS) / "data" / "proyectodnd.db"
            if bundled.is_file() and not target.exists():
                shutil.copy2(bundled, target)
        return target

    data_dir = Path(__file__).resolve().parent.parent / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    return data_dir / "proyectodnd.db"


@contextmanager
def get_connection(db_path: Path | None = None) -> Iterator[sqlite3.Connection]:
    path = db_path or resolve_db_path()
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def _get_meta(conn: sqlite3.Connection, key: str) -> str | None:
    row = conn.execute("SELECT value FROM meta WHERE key = ?", (key,)).fetchone()
    return str(row["value"]) if row else None


def _set_meta(conn: sqlite3.Connection, key: str, value: str) -> None:
    conn.execute(
        "INSERT INTO meta (key, value) VALUES (?, ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (key, value),
    )


def _resolve_seed_spells_path() -> Path:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS) / "app" / "seed" / "spells_data.json"
    return Path(__file__).resolve().parent / "seed" / "spells_data.json"


def _load_seed_spells() -> list[dict[str, Any]]:
    spells_path = _resolve_seed_spells_path()
    if not spells_path.is_file():
        return []
    return json.loads(spells_path.read_text(encoding="utf-8"))


def init_db(force_reseed: bool = False, db_path: Path | None = None) -> Path:
    """Inicializa el esquema SQLite y sincroniza los datos base del PHB 2024."""
    from app.seed.categories_data import CATEGORIES_DATA
    from app.seed.equipment_data import (
        EQUIPMENT_ITEMS,
        MAGIC_ITEMS_PHB,
        WEAPON_MASTERIES,
        WEAPON_PROPERTIES,
    )
    from app.seed.feats_data import FEATS_DATA

    path = db_path or resolve_db_path()
    with get_connection(path) as conn:
        conn.executescript(SCHEMA_SQL)
        current_seed = _get_meta(conn, "seed_version")

        if force_reseed or current_seed != SEED_VERSION:
            spells = _load_seed_spells()
            _seed_core_compendium(
                conn,
                categories=CATEGORIES_DATA,
                feats=FEATS_DATA,
                weapon_properties=WEAPON_PROPERTIES,
                weapon_masteries=WEAPON_MASTERIES,
                equipment_items=EQUIPMENT_ITEMS,
                magic_items=MAGIC_ITEMS_PHB,
                spells=spells,
            )
            _set_meta(conn, "schema_version", SCHEMA_VERSION)
            _set_meta(conn, "seed_version", SEED_VERSION)
            _set_meta(conn, "edition", DEFAULT_SOURCE)

    return path


def _seed_core_compendium(
    conn: sqlite3.Connection,
    *,
    categories: list[dict[str, Any]],
    feats: list[dict[str, Any]],
    weapon_properties: list[dict[str, Any]],
    weapon_masteries: list[dict[str, Any]],
    equipment_items: list[dict[str, Any]],
    magic_items: list[dict[str, Any]],
    spells: list[dict[str, Any]],
) -> None:
    from app.seed.categories_data import make_category_id

    # 1. Categorías maestras
    conn.execute("DELETE FROM item_categories")
    conn.execute("DELETE FROM categories")
    conn.executemany(
        """
        INSERT INTO categories (
            id, section_id, group_key, group_label, match_mode,
            value, label, group_order, sort_order
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (
                cat["id"],
                cat["section_id"],
                cat["group_key"],
                cat["group_label"],
                cat["match_mode"],
                cat["value"],
                cat["label"],
                cat["group_order"],
                cat["sort_order"],
            )
            for cat in categories
        ],
    )
    valid_cat_ids = {cat["id"] for cat in categories}

    # 2. Dotes
    conn.execute("DELETE FROM feats WHERE source IN ('PHB 2024', '5e 2024')")
    conn.executemany(
        """
        INSERT INTO feats (
            id, name_es, name_en, category, prerequisite, repeatable,
            summary, benefits_json, source, page
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (
                item["id"],
                item["name_es"],
                item["name_en"],
                item["category"],
                item.get("prerequisite"),
                1 if item.get("repeatable") else 0,
                item["summary"],
                json.dumps(item["benefits"], ensure_ascii=False),
                item.get("source", DEFAULT_SOURCE),
                item.get("page"),
            )
            for item in feats
        ],
    )

    # 3. Referencias de armas y equipo
    conn.execute("DELETE FROM weapon_properties")
    conn.executemany(
        "INSERT INTO weapon_properties (id, name_es, name_en, description) VALUES (?, ?, ?, ?)",
        [(p["id"], p["name_es"], p["name_en"], p["description"]) for p in weapon_properties],
    )

    conn.execute("DELETE FROM weapon_masteries")
    conn.executemany(
        "INSERT INTO weapon_masteries (id, name_es, name_en, description) VALUES (?, ?, ?, ?)",
        [(m["id"], m["name_es"], m["name_en"], m["description"]) for m in weapon_masteries],
    )

    conn.execute("DELETE FROM equipment WHERE source IN ('PHB 2024', '5e 2024')")
    conn.executemany(
        """
        INSERT INTO equipment (
            id, name_es, name_en, kind, subcategory, cost_text, cost_cp,
            weight_text, weight_lb, summary, description, details_json, source, page
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (
                item["id"],
                item["name_es"],
                item["name_en"],
                item["kind"],
                item["subcategory"],
                item.get("cost_text"),
                item.get("cost_cp"),
                item.get("weight_text"),
                item.get("weight_lb"),
                item["summary"],
                item.get("description"),
                json.dumps(item.get("details", {}), ensure_ascii=False),
                item.get("source", DEFAULT_SOURCE),
                item.get("page"),
            )
            for item in equipment_items
        ],
    )

    # 4. Objetos Mágicos base 5e 2024
    conn.execute("DELETE FROM magic_items WHERE source IN ('PHB 2024', '5e 2024')")
    conn.executemany(
        """
        INSERT INTO magic_items (
            id, name_es, name_en, item_type, rarity, requires_attunement,
            attunement_req, cost_text, summary, description, source, page
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (
                item["id"],
                item["name_es"],
                item["name_en"],
                item["item_type"],
                item["rarity"],
                1 if item.get("requires_attunement") else 0,
                item.get("attunement_req"),
                item.get("cost_text"),
                item["summary"],
                item["description"],
                item.get("source", DEFAULT_SOURCE),
                item.get("page"),
            )
            for item in magic_items
        ],
    )

    # 4b. Conjuros 5e 2024 (Cap. 7)
    conn.execute("DELETE FROM spells WHERE source IN ('PHB 2024', '5e 2024')")
    if spells:
        conn.executemany(
            """
            INSERT INTO spells (
                id, name_es, name_en, level, school, casting_time, range_text,
                components, material_desc, duration, concentration, ritual,
                summary, description, higher_levels, source, page
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    sp["id"],
                    sp["name_es"],
                    sp["name_en"],
                    int(sp["level"]),
                    sp["school"],
                    sp["casting_time"],
                    sp["range_text"],
                    sp["components"],
                    sp.get("material_desc"),
                    sp["duration"],
                    1 if sp.get("concentration") else 0,
                    1 if sp.get("ritual") else 0,
                    sp["summary"],
                    sp["description"],
                    sp.get("higher_levels"),
                    sp.get("source", DEFAULT_SOURCE),
                    sp.get("page"),
                )
                for sp in spells
            ],
        )
        spell_class_rows = [
            (sp["id"], class_id)
            for sp in spells
            for class_id in sp.get("class_ids", [])
        ]
        conn.executemany(
            "INSERT OR IGNORE INTO spell_classes (spell_id, class_id) VALUES (?, ?)",
            spell_class_rows,
        )

    # 5. Enlace multi-categoría (item_categories) para búsquedas filtradas
    links: set[tuple[str, str, str]] = set()

    def _add_link(section_id: str, item_id: str, group_key: str, value: str) -> None:
        cat_id = make_category_id(section_id, group_key, value)
        if cat_id in valid_cat_ids:
            links.add((section_id, item_id, cat_id))

    for feat in feats:
        _add_link("dotes", feat["id"], "manual", feat.get("source", DEFAULT_SOURCE))
        _add_link("dotes", feat["id"], "category", feat["category"])
        if feat.get("repeatable"):
            _add_link("dotes", feat["id"], "trait", "repetible")
        if feat.get("prerequisite"):
            _add_link("dotes", feat["id"], "trait", "con-prerrequisito")
        else:
            _add_link("dotes", feat["id"], "trait", "sin-prerrequisito")

    for eq in equipment_items:
        details = eq.get("details", {})
        _add_link("equipo-armas", eq["id"], "manual", eq.get("source", DEFAULT_SOURCE))
        _add_link("equipo-armas", eq["id"], "kind", eq["kind"])
        _add_link("equipo-armas", eq["id"], "subcategory", eq["subcategory"])

        if eq["kind"] == "Arma":
            if details.get("damage_type"):
                _add_link("equipo-armas", eq["id"], "damage_type", details["damage_type"])
            if details.get("mastery_id"):
                _add_link("equipo-armas", eq["id"], "mastery", details["mastery_id"])
            for prop_id in details.get("property_ids", []):
                _add_link("equipo-armas", eq["id"], "property", prop_id)
        elif eq["kind"] == "Armadura":
            if details.get("stealth_disadvantage"):
                _add_link("equipo-armas", eq["id"], "armor_trait", "sigilo-desventaja")
            if details.get("strength_req") and details["strength_req"] != "—":
                _add_link("equipo-armas", eq["id"], "armor_trait", "requiere-fuerza")
        elif eq["kind"] == "Herramienta":
            if details.get("ability"):
                _add_link("equipo-armas", eq["id"], "tool_ability", details["ability"])

    for mi in magic_items:
        _add_link("objetos-magicos", mi["id"], "manual", mi.get("source", DEFAULT_SOURCE))
        _add_link("objetos-magicos", mi["id"], "item_type", mi["item_type"])
        _add_link("objetos-magicos", mi["id"], "rarity", mi["rarity"])
        att_val = "requiere" if mi.get("requires_attunement") else "no-requiere"
        _add_link("objetos-magicos", mi["id"], "attunement", att_val)

    for sp in spells:
        _add_link("conjuros", sp["id"], "manual", sp.get("source", DEFAULT_SOURCE))
        _add_link("conjuros", sp["id"], "level", str(sp["level"]))
        _add_link("conjuros", sp["id"], "school", sp["school"])
        for class_id in sp.get("class_ids", []):
            _add_link("conjuros", sp["id"], "class", class_id)
        if sp.get("concentration"):
            _add_link("conjuros", sp["id"], "tag", "concentracion")
        if sp.get("ritual"):
            _add_link("conjuros", sp["id"], "tag", "ritual")
        comp_tokens = {tok.strip().lower() for tok in sp.get("components", "").split(",")}
        for comp_tag in ("v", "s", "m"):
            if comp_tag in comp_tokens:
                _add_link("conjuros", sp["id"], "tag", comp_tag)

    conn.executemany(
        "INSERT OR IGNORE INTO item_categories (section_id, item_id, category_id) VALUES (?, ?, ?)",
        sorted(links),
    )


def get_section_counts(db_path: Path | None = None) -> dict[str, int]:
    table_map = {
        "clases": "classes",
        "razas": "species",
        "trasfondos": "backgrounds",
        "conjuros": "spells",
        "dotes": "feats",
        "equipo-armas": "equipment",
        "objetos-magicos": "magic_items",
    }
    counts: dict[str, int] = {}
    with get_connection(db_path) as conn:
        for section_id, table in table_map.items():
            row = conn.execute(f"SELECT COUNT(*) AS total FROM {table}").fetchone()
            counts[section_id] = int(row["total"]) if row else 0
    return counts


def get_categories_catalog(
    section_id: str | None = None,
    *,
    only_with_items: bool = False,
    db_path: Path | None = None,
) -> list[dict[str, Any]]:
    """Devuelve grupos de categorías ordenados con conteo real de registros."""
    sql = """
        SELECT
            c.id,
            c.section_id,
            c.group_key,
            c.group_label,
            c.match_mode,
            c.value,
            c.label,
            c.group_order,
            c.sort_order,
            COUNT(ic.item_id) AS item_count
        FROM categories c
        LEFT JOIN item_categories ic
            ON ic.category_id = c.id AND ic.section_id = c.section_id
    """
    params: list[Any] = []
    if section_id:
        sql += " WHERE c.section_id = ?"
        params.append(section_id)
    sql += " GROUP BY c.id ORDER BY c.section_id, c.group_order, c.sort_order"

    with get_connection(db_path) as conn:
        rows = conn.execute(sql, params).fetchall()

    grouped: dict[tuple[str, str], dict[str, Any]] = {}
    for row in rows:
        count = int(row["item_count"])
        if only_with_items and count == 0:
            continue
        key = (row["section_id"], row["group_key"])
        if key not in grouped:
            grouped[key] = {
                "section_id": row["section_id"],
                "group_key": row["group_key"],
                "group_label": row["group_label"],
                "match_mode": row["match_mode"],
                "group_order": row["group_order"],
                "options": [],
            }
        grouped[key]["options"].append(
            {
                "id": row["id"],
                "value": row["value"],
                "label": row["label"],
                "count": count,
            }
        )

    return sorted(grouped.values(), key=lambda g: (g["section_id"], g["group_order"]))


def get_weapon_references(db_path: Path | None = None) -> dict[str, list[dict[str, Any]]]:
    with get_connection(db_path) as conn:
        props = [
            dict(row)
            for row in conn.execute(
                "SELECT id, name_es, name_en, description FROM weapon_properties ORDER BY name_es"
            ).fetchall()
        ]
        masteries = [
            dict(row)
            for row in conn.execute(
                "SELECT id, name_es, name_en, description FROM weapon_masteries ORDER BY name_es"
            ).fetchall()
        ]
    return {"properties": props, "masteries": masteries}


def _build_category_filter_clauses(
    conn: sqlite3.Connection,
    section_id: str,
    selected_categories: list[str],
    table_alias: str = "t",
) -> tuple[list[str], list[Any], list[dict[str, Any]]]:
    if not selected_categories:
        return [], [], []

    unique_ids = list(dict.fromkeys(cid.strip() for cid in selected_categories if cid.strip()))
    if not unique_ids:
        return [], [], []

    placeholders = ",".join("?" for _ in unique_ids)
    rows = conn.execute(
        f"""
        SELECT id, group_key, group_label, match_mode, label
        FROM categories
        WHERE section_id = ? AND id IN ({placeholders})
        ORDER BY group_order, sort_order
        """,
        [section_id, *unique_ids],
    ).fetchall()

    by_group: dict[str, list[sqlite3.Row]] = defaultdict(list)
    active_meta: list[dict[str, Any]] = []
    for row in rows:
        by_group[row["group_key"]].append(row)
        active_meta.append(
            {
                "id": row["id"],
                "group_key": row["group_key"],
                "group_label": row["group_label"],
                "label": row["label"],
            }
        )

    where_clauses: list[str] = []
    params: list[Any] = []
    for group_rows in by_group.values():
        mode = group_rows[0]["match_mode"]
        if mode == "all":
            for r in group_rows:
                where_clauses.append(
                    f"EXISTS (SELECT 1 FROM item_categories ic WHERE ic.section_id = ? AND ic.item_id = {table_alias}.id AND ic.category_id = ?)"
                )
                params.extend([section_id, r["id"]])
        else:
            in_marks = ",".join("?" for _ in group_rows)
            where_clauses.append(
                f"EXISTS (SELECT 1 FROM item_categories ic WHERE ic.section_id = ? AND ic.item_id = {table_alias}.id AND ic.category_id IN ({in_marks}))"
            )
            params.append(section_id)
            params.extend(r["id"] for r in group_rows)

    return where_clauses, params, active_meta


def query_section_items(
    section_id: str,
    *,
    q: str = "",
    selected_categories: list[str] | None = None,
    db_path: Path | None = None,
) -> dict[str, Any]:
    """Devuelve lista filtrada con búsqueda ES/EN y filtros multi-check por categorías."""
    query = q.strip().lower()
    like = f"%{query}%"
    cat_list = selected_categories or []

    section_specs = {
        "dotes": {
            "table": "feats",
            "search_cols": ["name_es", "name_en", "summary", "benefits_json"],
            "order": (
                "CASE t.category WHEN 'Origen' THEN 1 WHEN 'General' THEN 2 "
                "WHEN 'Estilo de Combate' THEN 3 WHEN 'Hazaña Épica' THEN 4 ELSE 5 END, t.name_es"
            ),
            "formatter": _format_feat_summary,
        },
        "equipo-armas": {
            "table": "equipment",
            "search_cols": ["name_es", "name_en", "summary", "subcategory", "details_json"],
            "order": (
                "CASE t.kind WHEN 'Arma' THEN 1 WHEN 'Armadura' THEN 2 "
                "WHEN 'Herramienta' THEN 3 WHEN 'Equipo de Aventura' THEN 4 "
                "WHEN 'Montura y Vehículo' THEN 5 ELSE 6 END, t.name_es"
            ),
            "formatter": _format_equipment_summary,
        },
        "objetos-magicos": {
            "table": "magic_items",
            "search_cols": ["name_es", "name_en", "summary", "description"],
            "order": "t.name_es",
            "formatter": _format_magic_item_summary,
        },
        "conjuros": {
            "table": "spells",
            "search_cols": ["name_es", "name_en", "summary", "description", "higher_levels", "material_desc"],
            "order": "t.level, t.name_es",
            "formatter": _format_spell_summary,
        },
        "razas": {
            "table": "species",
            "search_cols": ["name_es", "name_en", "summary", "description"],
            "order": "t.name_es",
            "formatter": _format_species_summary,
        },
        "trasfondos": {
            "table": "backgrounds",
            "search_cols": ["name_es", "name_en", "summary", "description"],
            "order": "t.name_es",
            "formatter": _format_background_summary,
        },
        "clases": {
            "table": "classes",
            "search_cols": ["name_es", "name_en", "summary", "description"],
            "order": "t.name_es",
            "formatter": _format_class_summary,
        },
    }

    if section_id not in section_specs:
        raise KeyError(f"Sección desconocida: {section_id}")

    spec = section_specs[section_id]

    with get_connection(db_path) as conn:
        where_clauses: list[str] = []
        params: list[Any] = []

        if query:
            col_checks = " OR ".join(f"LOWER(t.{col}) LIKE ?" for col in spec["search_cols"])
            where_clauses.append(f"({col_checks})")
            params.extend([like] * len(spec["search_cols"]))

        cat_clauses, cat_params, active_filters = _build_category_filter_clauses(
            conn, section_id, cat_list, table_alias="t"
        )
        where_clauses.extend(cat_clauses)
        params.extend(cat_params)

        sql = f"SELECT t.* FROM {spec['table']} t"
        if where_clauses:
            sql += " WHERE " + " AND ".join(where_clauses)
        sql += f" ORDER BY {spec['order']}"

        rows = conn.execute(sql, params).fetchall()
        items = [spec["formatter"](row) for row in rows]

    filter_groups = get_categories_catalog(section_id, only_with_items=True, db_path=db_path)
    return {
        "items": items,
        "total": len(items),
        "filter_groups": filter_groups,
        "active_filters": active_filters,
    }


def get_section_item_detail(
    section_id: str,
    item_id: str,
    *,
    db_path: Path | None = None,
) -> dict[str, Any] | None:
    with get_connection(db_path) as conn:
        item_cats = [
            dict(r)
            for r in conn.execute(
                """
                SELECT c.id, c.group_key, c.group_label, c.label
                FROM item_categories ic
                JOIN categories c ON c.id = ic.category_id
                WHERE ic.section_id = ? AND ic.item_id = ?
                ORDER BY c.group_order, c.sort_order
                """,
                (section_id, item_id),
            ).fetchall()
        ]

        if section_id == "dotes":
            row = conn.execute("SELECT * FROM feats WHERE id = ?", (item_id,)).fetchone()
            if not row:
                return None
            return {
                **_format_feat_summary(row),
                "prerequisite": row["prerequisite"],
                "repeatable": bool(row["repeatable"]),
                "benefits": json.loads(row["benefits_json"]),
                "categories": item_cats,
                "source": row["source"],
                "page": row["page"],
            }

        if section_id == "equipo-armas":
            row = conn.execute("SELECT * FROM equipment WHERE id = ?", (item_id,)).fetchone()
            if not row:
                return None
            details = json.loads(row["details_json"])
            mastery_detail = None
            if details.get("mastery_id"):
                mrow = conn.execute(
                    "SELECT id, name_es, name_en, description FROM weapon_masteries WHERE id = ?",
                    (details["mastery_id"],),
                ).fetchone()
                if mrow:
                    mastery_detail = dict(mrow)

            property_details: list[dict[str, Any]] = []
            for prop_id in details.get("property_ids", []):
                prow = conn.execute(
                    "SELECT id, name_es, name_en, description FROM weapon_properties WHERE id = ?",
                    (prop_id,),
                ).fetchone()
                if prow:
                    property_details.append(dict(prow))

            return {
                **_format_equipment_summary(row),
                "description": row["description"],
                "details": details,
                "mastery": mastery_detail,
                "property_details": property_details,
                "categories": item_cats,
                "source": row["source"],
                "page": row["page"],
            }

        if section_id == "objetos-magicos":
            row = conn.execute("SELECT * FROM magic_items WHERE id = ?", (item_id,)).fetchone()
            if not row:
                return None
            return {
                **_format_magic_item_summary(row),
                "requires_attunement": bool(row["requires_attunement"]),
                "attunement_req": row["attunement_req"],
                "cost_text": row["cost_text"],
                "description": row["description"],
                "categories": item_cats,
                "source": row["source"],
                "page": row["page"],
            }

        if section_id == "conjuros":
            row = conn.execute("SELECT * FROM spells WHERE id = ?", (item_id,)).fetchone()
            if not row:
                return None
            classes = [
                r["class_id"]
                for r in conn.execute(
                    "SELECT class_id FROM spell_classes WHERE spell_id = ? ORDER BY class_id",
                    (item_id,),
                ).fetchall()
            ]
            return {
                **_format_spell_summary(row),
                "casting_time": row["casting_time"],
                "range_text": row["range_text"],
                "components": row["components"],
                "material_desc": row["material_desc"],
                "duration": row["duration"],
                "concentration": bool(row["concentration"]),
                "ritual": bool(row["ritual"]),
                "description": row["description"],
                "higher_levels": row["higher_levels"],
                "classes": classes,
                "class_names": [CLASS_LABELS.get(cid, cid.capitalize()) for cid in classes],
                "categories": item_cats,
                "source": row["source"],
                "page": row["page"],
            }

        if section_id == "razas":
            row = conn.execute("SELECT * FROM species WHERE id = ?", (item_id,)).fetchone()
            if not row:
                return None
            traits = [
                dict(r)
                for r in conn.execute(
                    "SELECT name, description FROM species_traits WHERE species_id = ? ORDER BY sort_order, id",
                    (item_id,),
                ).fetchall()
            ]
            return {
                **_format_species_summary(row),
                "description": row["description"],
                "traits": traits,
                "categories": item_cats,
                "source": row["source"],
                "page": row["page"],
            }

        if section_id == "trasfondos":
            row = conn.execute("SELECT * FROM backgrounds WHERE id = ?", (item_id,)).fetchone()
            if not row:
                return None
            return {
                **_format_background_summary(row),
                "abilities": json.loads(row["abilities_json"]),
                "feat_id": row["feat_id"],
                "feat_notes": row["feat_notes"],
                "skills": json.loads(row["skills_json"]),
                "tool_proficiency": row["tool_proficiency"],
                "equipment_option_a": row["equipment_option_a"],
                "equipment_option_b": row["equipment_option_b"],
                "description": row["description"],
                "categories": item_cats,
                "source": row["source"],
                "page": row["page"],
            }

        if section_id == "clases":
            row = conn.execute("SELECT * FROM classes WHERE id = ?", (item_id,)).fetchone()
            if not row:
                return None
            subclasses = [
                dict(r)
                for r in conn.execute(
                    "SELECT id, name_es, name_en, summary, description, page FROM subclasses WHERE class_id = ? ORDER BY name_es",
                    (item_id,),
                ).fetchall()
            ]
            features = [
                dict(r)
                for r in conn.execute(
                    "SELECT level, subclass_id, name, description FROM class_features WHERE class_id = ? ORDER BY level, sort_order, id",
                    (item_id,),
                ).fetchall()
            ]
            return {
                **_format_class_summary(row),
                "saving_throws": json.loads(row["saving_throws_json"]),
                "skill_proficiencies": row["skill_proficiencies"],
                "weapon_proficiencies": row["weapon_proficiencies"],
                "armor_training": row["armor_training"],
                "starting_equipment": row["starting_equipment"],
                "progression": json.loads(row["progression_json"]),
                "description": row["description"],
                "subclasses": subclasses,
                "features": features,
                "categories": item_cats,
                "source": row["source"],
                "page": row["page"],
            }

    return None


def _format_feat_summary(row: sqlite3.Row) -> dict[str, Any]:
    badges = [row["category"]]
    if row["prerequisite"]:
        badges.append(row["prerequisite"])
    if row["repeatable"]:
        badges.append("Repetible")
    return {
        "id": row["id"],
        "name_es": row["name_es"],
        "name_en": row["name_en"],
        "category": row["category"],
        "summary": row["summary"],
        "badges": badges,
    }


def _format_equipment_summary(row: sqlite3.Row) -> dict[str, Any]:
    details = json.loads(row["details_json"])
    badges = [row["kind"]]
    if row["kind"] == "Arma" and details.get("damage"):
        badges.append(f"{details['damage']} {details.get('damage_type', '')}".strip())
        if details.get("mastery_label"):
            badges.append(f"Maestría: {details['mastery_label']}")
    elif row["kind"] == "Armadura" and details.get("armor_class"):
        badges.append(f"CA {details['armor_class']}")
    elif row["kind"] == "Herramienta" and details.get("ability"):
        badges.append(details["ability"])
    else:
        badges.append(row["subcategory"])

    if row["cost_text"]:
        badges.append(row["cost_text"])

    return {
        "id": row["id"],
        "name_es": row["name_es"],
        "name_en": row["name_en"],
        "kind": row["kind"],
        "subcategory": row["subcategory"],
        "cost_text": row["cost_text"],
        "weight_text": row["weight_text"],
        "summary": row["summary"],
        "badges": badges,
    }


def _format_magic_item_summary(row: sqlite3.Row) -> dict[str, Any]:
    badges = [row["item_type"], row["rarity"]]
    if row["requires_attunement"]:
        badges.append("Sintonización")
    if row["cost_text"]:
        badges.append(row["cost_text"])
    return {
        "id": row["id"],
        "name_es": row["name_es"],
        "name_en": row["name_en"],
        "item_type": row["item_type"],
        "rarity": row["rarity"],
        "summary": row["summary"],
        "badges": badges,
    }


def _format_spell_summary(row: sqlite3.Row) -> dict[str, Any]:
    level_label = "Truco" if row["level"] == 0 else f"Nivel {row['level']}"
    badges = [level_label, row["school"]]
    if row["concentration"]:
        badges.append("Concentración")
    if row["ritual"]:
        badges.append("Ritual")
    return {
        "id": row["id"],
        "name_es": row["name_es"],
        "name_en": row["name_en"],
        "level": row["level"],
        "school": row["school"],
        "summary": row["summary"],
        "badges": badges,
    }


def _format_species_summary(row: sqlite3.Row) -> dict[str, Any]:
    badges = [row["size"], f"{row['speed_ft']} pies"]
    if row["darkvision_ft"]:
        badges.append(f"Visión oscuridad {row['darkvision_ft']} pies")
    return {
        "id": row["id"],
        "name_es": row["name_es"],
        "name_en": row["name_en"],
        "creature_type": row["creature_type"],
        "size": row["size"],
        "speed_ft": row["speed_ft"],
        "darkvision_ft": row["darkvision_ft"],
        "summary": row["summary"],
        "badges": badges,
    }


def _format_background_summary(row: sqlite3.Row) -> dict[str, Any]:
    abilities = json.loads(row["abilities_json"])
    return {
        "id": row["id"],
        "name_es": row["name_es"],
        "name_en": row["name_en"],
        "summary": row["summary"],
        "badges": abilities[:3],
    }


def _format_class_summary(row: sqlite3.Row) -> dict[str, Any]:
    return {
        "id": row["id"],
        "name_es": row["name_es"],
        "name_en": row["name_en"],
        "primary_ability": row["primary_ability"],
        "hit_die": row["hit_die"],
        "summary": row["summary"],
        "badges": [row["hit_die"], row["primary_ability"]],
    }
