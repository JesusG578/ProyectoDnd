from __future__ import annotations

from typing import Any

# =============================================================================
# PROPIEDADES DE ARMAS (Cap. 6, p. 212-213)
# =============================================================================

WEAPON_PROPERTIES: list[dict[str, str]] = [
    {
        "id": "municion",
        "name_es": "Munición",
        "name_en": "Ammunition",
        "description": "Solo puedes atacar a distancia si dispones de la munición indicada. Cada ataque consume una unidad (necesitas una mano libre para cargar armas de una mano). Tras un combate puedes pasar 1 minuto para recuperar la mitad de la munición gastada.",
    },
    {
        "id": "sutileza",
        "name_es": "Sutileza",
        "name_en": "Finesse",
        "description": "Al atacar con un arma de Sutileza, eliges si usar tu modificador de Fuerza o de Destreza para las tiradas de ataque y daño (debes usar el mismo para ambas).",
    },
    {
        "id": "pesada",
        "name_es": "Pesada",
        "name_en": "Heavy",
        "description": "Tienes Desventaja en tiradas de ataque con un arma Pesada cuerpo a cuerpo si tu Fuerza es menor de 13, o con un arma Pesada a distancia si tu Destreza es menor de 13.",
    },
    {
        "id": "ligera",
        "name_es": "Ligera",
        "name_en": "Light",
        "description": "Cuando realizas la acción de Ataque y atacas con un arma Ligera, puedes hacer un ataque adicional como Acción Adicional más tarde en el mismo turno con un arma Ligera diferente (sin sumar tu modificador de característica positivo al daño).",
    },
    {
        "id": "recarga",
        "name_es": "Recarga",
        "name_en": "Loading",
        "description": "Solo puedes disparar una pieza de munición cuando usas una acción, Acción Adicional o Reacción para disparar, sin importar cuántos ataques puedas hacer normalmente.",
    },
    {
        "id": "rango",
        "name_es": "Rango",
        "name_en": "Range",
        "description": "Muestra dos números entre paréntesis en pies: alcance normal y alcance largo. Atacar más allá del alcance normal impone Desventaja; no puedes atacar más allá del alcance largo.",
    },
    {
        "id": "alcance",
        "name_es": "Alcance",
        "name_en": "Reach",
        "description": "Añade 5 pies a tu alcance al atacar con esta arma y al determinar tu alcance para Ataques de Oportunidad con ella.",
    },
    {
        "id": "arrojadiza",
        "name_es": "Arrojadiza",
        "name_en": "Thrown",
        "description": "Puedes lanzar el arma para hacer un ataque a distancia y desenfundarla como parte del ataque. Si es cuerpo a cuerpo, usa el mismo modificador de característica que usarías cuerpo a cuerpo.",
    },
    {
        "id": "dos-manos",
        "name_es": "Dos Manos",
        "name_en": "Two-Handed",
        "description": "Requiere ambas manos cuando atacas con ella.",
    },
    {
        "id": "versatil",
        "name_es": "Versátil",
        "name_en": "Versatile",
        "description": "Puede usarse con una o dos manos. El dado entre paréntesis indica el daño que inflige cuando se empuña con dos manos en un ataque cuerpo a cuerpo.",
    },
]

# =============================================================================
# PROPIEDADES DE MAESTRÍA DE ARMA D&D 2024 (Cap. 6, p. 213)
# =============================================================================

WEAPON_MASTERIES: list[dict[str, str]] = [
    {
        "id": "cortar",
        "name_es": "Cortar",
        "name_en": "Cleave",
        "description": "Si aciertas un ataque cuerpo a cuerpo con esta arma, puedes hacer un ataque cuerpo a cuerpo adicional contra una segunda criatura a 5 pies de la primera y dentro de tu alcance. Si acierta, inflige el daño del arma sin añadir tu modificador de característica positivo (una vez por turno).",
    },
    {
        "id": "rozar",
        "name_es": "Rozar",
        "name_en": "Graze",
        "description": "Si tu tirada de ataque con esta arma falla contra una criatura, le infliges daño del mismo tipo del arma igual al modificador de característica usado para el ataque.",
    },
    {
        "id": "tajo",
        "name_es": "Tajo",
        "name_en": "Nick",
        "description": "Cuando realizas el ataque adicional de la propiedad Ligera, puedes hacerlo como parte de la acción de Ataque en lugar de usar tu Acción Adicional (una vez por turno).",
    },
    {
        "id": "empujar",
        "name_es": "Empujar",
        "name_en": "Push",
        "description": "Si aciertas a una criatura con esta arma, puedes empujarla hasta 10 pies directamente alejándola de ti si es Grande o más pequeña.",
    },
    {
        "id": "drenar",
        "name_es": "Drenar",
        "name_en": "Sap",
        "description": "Si aciertas a una criatura con esta arma, esa criatura tiene Desventaja en su próxima tirada de ataque antes del inicio de tu próximo turno.",
    },
    {
        "id": "ralentizar",
        "name_es": "Ralentizar",
        "name_en": "Slow",
        "description": "Si aciertas a una criatura con esta arma e infliges daño, reduces su Velocidad en 10 pies hasta el inicio de tu próximo turno (no acumulable con otros impactos de Ralentizar).",
    },
    {
        "id": "derribar",
        "name_es": "Derribar",
        "name_en": "Topple",
        "description": "Si aciertas a una criatura con esta arma, puedes forzarla a superar una tirada de salvación de Constitución (CD 8 + modificador de característica del ataque + Bonificador de Competencia) o sufrir la condición Derribado.",
    },
    {
        "id": "hostigar",
        "name_es": "Hostigar",
        "name_en": "Vex",
        "description": "Si aciertas a una criatura con esta arma e infliges daño, tienes Ventaja en tu próxima tirada de ataque contra esa criatura antes del final de tu próximo turno.",
    },
]

_MASTERY_LABELS = {m["id"]: f"{m['name_es']} ({m['name_en']})" for m in WEAPON_MASTERIES}


def _cost_to_cp(cost_text: str | None) -> int | None:
    if not cost_text or cost_text in {"—", "Varía"}:
        return None
    clean = cost_text.replace(",", "").replace(".", "").strip()
    parts = clean.split()
    if len(parts) != 2 or not parts[0].isdigit():
        return None
    amount = int(parts[0])
    unit = parts[1].upper()
    multipliers = {"PC": 1, "PP": 10, "PE": 50, "PO": 100, "PPT": 1000}
    return amount * multipliers[unit] if unit in multipliers else None


def _weapon(
    item_id: str,
    name_es: str,
    name_en: str,
    subcategory: str,
    damage: str,
    damage_type: str,
    properties_text: list[str],
    property_ids: list[str],
    mastery_id: str,
    weight_text: str,
    weight_lb: float | None,
    cost_text: str,
) -> dict[str, Any]:
    props_summary = ", ".join(properties_text) if properties_text else "Sin propiedades especiales"
    mastery_label = _MASTERY_LABELS[mastery_id]
    return {
        "id": item_id,
        "name_es": name_es,
        "name_en": name_en,
        "kind": "Arma",
        "subcategory": subcategory,
        "cost_text": cost_text,
        "cost_cp": _cost_to_cp(cost_text),
        "weight_text": weight_text,
        "weight_lb": weight_lb,
        "summary": f"{subcategory} · {damage} {damage_type} · Maestría: {mastery_label}",
        "description": f"Arma de categoría {subcategory.lower()}. Inflige {damage} de daño {damage_type.lower()}. Propiedades: {props_summary}.",
        "page": 214,
        "details": {
            "damage": damage,
            "damage_type": damage_type,
            "properties": properties_text,
            "property_ids": property_ids,
            "mastery_id": mastery_id,
            "mastery_label": mastery_label,
        },
    }


def _armor(
    item_id: str,
    name_es: str,
    name_en: str,
    subcategory: str,
    armor_class: str,
    strength_req: str | None,
    stealth_disadvantage: bool,
    don_time: str,
    doff_time: str,
    weight_text: str,
    weight_lb: float,
    cost_text: str,
) -> dict[str, Any]:
    extras = []
    if strength_req:
        extras.append(f"Requiere {strength_req}")
    if stealth_disadvantage:
        extras.append("Desventaja en Sigilo")
    extra_str = f" · {' · '.join(extras)}" if extras else ""
    return {
        "id": item_id,
        "name_es": name_es,
        "name_en": name_en,
        "kind": "Armadura",
        "subcategory": subcategory,
        "cost_text": cost_text,
        "cost_cp": _cost_to_cp(cost_text),
        "weight_text": weight_text,
        "weight_lb": weight_lb,
        "summary": f"{subcategory} · CA {armor_class}{extra_str}",
        "description": f"{subcategory} con Clase de Armadura {armor_class}. Tiempo para ponérsela: {don_time}; para quitársela: {doff_time}.",
        "page": 218,
        "details": {
            "armor_class": armor_class,
            "strength_req": strength_req or "—",
            "stealth_disadvantage": stealth_disadvantage,
            "don_time": don_time,
            "doff_time": doff_time,
        },
    }


def _tool(
    item_id: str,
    name_es: str,
    name_en: str,
    subcategory: str,
    ability: str,
    utilize: str,
    craft: str | None,
    variants: str | None,
    weight_text: str,
    weight_lb: float | None,
    cost_text: str,
    page: int,
) -> dict[str, Any]:
    return {
        "id": item_id,
        "name_es": name_es,
        "name_en": name_en,
        "kind": "Herramienta",
        "subcategory": subcategory,
        "cost_text": cost_text,
        "cost_cp": _cost_to_cp(cost_text),
        "weight_text": weight_text,
        "weight_lb": weight_lb,
        "summary": f"{subcategory} ({ability}) · {utilize}",
        "description": f"Característica asociada: {ability}. Acción Utilizar: {utilize}.",
        "page": page,
        "details": {
            "ability": ability,
            "utilize": utilize,
            "craft": craft or "—",
            "variants": variants,
        },
    }


def _gear(
    item_id: str,
    name_es: str,
    name_en: str,
    subcategory: str,
    cost_text: str,
    weight_text: str,
    weight_lb: float | None,
    description: str,
    page: int,
    *,
    variants: list[dict[str, str]] | None = None,
    contents: list[str] | None = None,
) -> dict[str, Any]:
    first_sentence = description.split(".")[0].strip() + "."
    return {
        "id": item_id,
        "name_es": name_es,
        "name_en": name_en,
        "kind": "Equipo de Aventura",
        "subcategory": subcategory,
        "cost_text": cost_text,
        "cost_cp": _cost_to_cp(cost_text),
        "weight_text": weight_text,
        "weight_lb": weight_lb,
        "summary": first_sentence,
        "description": description,
        "page": page,
        "details": {
            "variants": variants or [],
            "contents": contents or [],
        },
    }


def _mount_vehicle(
    item_id: str,
    name_es: str,
    name_en: str,
    subcategory: str,
    cost_text: str,
    weight_text: str,
    weight_lb: float | None,
    summary: str,
    description: str,
    page: int,
    details: dict[str, Any],
) -> dict[str, Any]:
    return {
        "id": item_id,
        "name_es": name_es,
        "name_en": name_en,
        "kind": "Montura y Vehículo",
        "subcategory": subcategory,
        "cost_text": cost_text,
        "cost_cp": _cost_to_cp(cost_text),
        "weight_text": weight_text,
        "weight_lb": weight_lb,
        "summary": summary,
        "description": description,
        "page": page,
        "details": details,
    }


# =============================================================================
# CATÁLOGO COMPLETO DE EQUIPAMIENTO Y ARMAS D&D 2024 (Cap. 6)
# =============================================================================

EQUIPMENT_ITEMS: list[dict[str, Any]] = [
    # -------------------------------------------------------------------------
    # ARMAS SIMPLES CUERPO A CUERPO (10)
    # -------------------------------------------------------------------------
    _weapon("garrote", "Garrote", "Club", "Cuerpo a cuerpo simple", "1d4", "Contundente", ["Ligera"], ["ligera"], "ralentizar", "2 lb.", 2.0, "1 PP"),
    _weapon("daga", "Daga", "Dagger", "Cuerpo a cuerpo simple", "1d4", "Perforante", ["Sutileza", "Ligera", "Arrojadiza (20/60 pies)"], ["sutileza", "ligera", "arrojadiza", "rango"], "tajo", "1 lb.", 1.0, "2 PO"),
    _weapon("gran-garrote", "Gran Garrote", "Greatclub", "Cuerpo a cuerpo simple", "1d8", "Contundente", ["Dos Manos"], ["dos-manos"], "empujar", "10 lb.", 10.0, "2 PP"),
    _weapon("hacha-de-mano", "Hacha de Mano", "Handaxe", "Cuerpo a cuerpo simple", "1d6", "Cortante", ["Ligera", "Arrojadiza (20/60 pies)"], ["ligera", "arrojadiza", "rango"], "hostigar", "2 lb.", 2.0, "5 PO"),
    _weapon("jabalina", "Jabalina", "Javelin", "Cuerpo a cuerpo simple", "1d6", "Perforante", ["Arrojadiza (30/120 pies)"], ["arrojadiza", "rango"], "ralentizar", "2 lb.", 2.0, "5 PP"),
    _weapon("martillo-ligero", "Martillo Ligero", "Light Hammer", "Cuerpo a cuerpo simple", "1d4", "Contundente", ["Ligera", "Arrojadiza (20/60 pies)"], ["ligera", "arrojadiza", "rango"], "tajo", "2 lb.", 2.0, "2 PO"),
    _weapon("maza", "Maza", "Mace", "Cuerpo a cuerpo simple", "1d6", "Contundente", [], [], "drenar", "4 lb.", 4.0, "5 PO"),
    _weapon("baston", "Bastón", "Quarterstaff", "Cuerpo a cuerpo simple", "1d6", "Contundente", ["Versátil (1d8)"], ["versatil"], "derribar", "4 lb.", 4.0, "2 PP"),
    _weapon("hoz", "Hoz", "Sickle", "Cuerpo a cuerpo simple", "1d4", "Cortante", ["Ligera"], ["ligera"], "tajo", "2 lb.", 2.0, "1 PO"),
    _weapon("lanza", "Lanza", "Spear", "Cuerpo a cuerpo simple", "1d6", "Perforante", ["Arrojadiza (20/60 pies)", "Versátil (1d8)"], ["arrojadiza", "rango", "versatil"], "drenar", "3 lb.", 3.0, "1 PO"),
    # -------------------------------------------------------------------------
    # ARMAS SIMPLES A DISTANCIA (4)
    # -------------------------------------------------------------------------
    _weapon("dardo", "Dardo", "Dart", "A distancia simple", "1d4", "Perforante", ["Sutileza", "Arrojadiza (20/60 pies)"], ["sutileza", "arrojadiza", "rango"], "hostigar", "1/4 lb.", 0.25, "5 PC"),
    _weapon("ballesta-ligera", "Ballesta Ligera", "Light Crossbow", "A distancia simple", "1d8", "Perforante", ["Munición (80/320 pies; Virotes)", "Recarga", "Dos Manos"], ["municion", "rango", "recarga", "dos-manos"], "ralentizar", "5 lb.", 5.0, "25 PO"),
    _weapon("arco-corto", "Arco Corto", "Shortbow", "A distancia simple", "1d6", "Perforante", ["Munición (80/320 pies; Flechas)", "Dos Manos"], ["municion", "rango", "dos-manos"], "hostigar", "2 lb.", 2.0, "25 PO"),
    _weapon("honda", "Honda", "Sling", "A distancia simple", "1d4", "Contundente", ["Munición (30/120 pies; Balas de honda)"], ["municion", "rango"], "ralentizar", "—", 0.0, "1 PP"),
    # -------------------------------------------------------------------------
    # ARMAS MARCIALES CUERPO A CUERPO (18)
    # -------------------------------------------------------------------------
    _weapon("hacha-de-batalla", "Hacha de Batalla", "Battleaxe", "Cuerpo a cuerpo marcial", "1d8", "Cortante", ["Versátil (1d10)"], ["versatil"], "derribar", "4 lb.", 4.0, "10 PO"),
    _weapon("mayal", "Mayal", "Flail", "Cuerpo a cuerpo marcial", "1d8", "Contundente", [], [], "drenar", "2 lb.", 2.0, "10 PO"),
    _weapon("guja", "Guja", "Glaive", "Cuerpo a cuerpo marcial", "1d10", "Cortante", ["Pesada", "Alcance", "Dos Manos"], ["pesada", "alcance", "dos-manos"], "rozar", "6 lb.", 6.0, "20 PO"),
    _weapon("gran-hacha", "Gran Hacha", "Greataxe", "Cuerpo a cuerpo marcial", "1d12", "Cortante", ["Pesada", "Dos Manos"], ["pesada", "dos-manos"], "cortar", "7 lb.", 7.0, "30 PO"),
    _weapon("espadon", "Espadón", "Greatsword", "Cuerpo a cuerpo marcial", "2d6", "Cortante", ["Pesada", "Dos Manos"], ["pesada", "dos-manos"], "rozar", "6 lb.", 6.0, "50 PO"),
    _weapon("alabarda", "Alabarda", "Halberd", "Cuerpo a cuerpo marcial", "1d10", "Cortante", ["Pesada", "Alcance", "Dos Manos"], ["pesada", "alcance", "dos-manos"], "cortar", "6 lb.", 6.0, "20 PO"),
    _weapon("lanza-de-caballeria", "Lanza de Caballería", "Lance", "Cuerpo a cuerpo marcial", "1d10", "Perforante", ["Pesada", "Alcance", "Dos Manos (salvo montado)"], ["pesada", "alcance", "dos-manos"], "derribar", "6 lb.", 6.0, "10 PO"),
    _weapon("espada-larga", "Espada Larga", "Longsword", "Cuerpo a cuerpo marcial", "1d8", "Cortante", ["Versátil (1d10)"], ["versatil"], "drenar", "3 lb.", 3.0, "15 PO"),
    _weapon("mazo-de-guerra", "Mazo", "Maul", "Cuerpo a cuerpo marcial", "2d6", "Contundente", ["Pesada", "Dos Manos"], ["pesada", "dos-manos"], "derribar", "10 lb.", 10.0, "10 PO"),
    _weapon("lucero-del-alba", "Lucero del Alba", "Morningstar", "Cuerpo a cuerpo marcial", "1d8", "Perforante", [], [], "drenar", "4 lb.", 4.0, "15 PO"),
    _weapon("pica", "Pica", "Pike", "Cuerpo a cuerpo marcial", "1d10", "Perforante", ["Pesada", "Alcance", "Dos Manos"], ["pesada", "alcance", "dos-manos"], "empujar", "18 lb.", 18.0, "5 PO"),
    _weapon("estoque", "Estoque", "Rapier", "Cuerpo a cuerpo marcial", "1d8", "Perforante", ["Sutileza"], ["sutileza"], "hostigar", "2 lb.", 2.0, "25 PO"),
    _weapon("cimitarra", "Cimitarra", "Scimitar", "Cuerpo a cuerpo marcial", "1d6", "Cortante", ["Sutileza", "Ligera"], ["sutileza", "ligera"], "tajo", "3 lb.", 3.0, "25 PO"),
    _weapon("espada-corta", "Espada Corta", "Shortsword", "Cuerpo a cuerpo marcial", "1d6", "Perforante", ["Sutileza", "Ligera"], ["sutileza", "ligera"], "hostigar", "2 lb.", 2.0, "10 PO"),
    _weapon("tridente", "Tridente", "Trident", "Cuerpo a cuerpo marcial", "1d8", "Perforante", ["Arrojadiza (20/60 pies)", "Versátil (1d10)"], ["arrojadiza", "rango", "versatil"], "derribar", "4 lb.", 4.0, "5 PO"),
    _weapon("martillo-de-guerra", "Martillo de Guerra", "Warhammer", "Cuerpo a cuerpo marcial", "1d8", "Contundente", ["Versátil (1d10)"], ["versatil"], "empujar", "5 lb.", 5.0, "15 PO"),
    _weapon("pico-de-guerra", "Pico de Guerra", "War Pick", "Cuerpo a cuerpo marcial", "1d8", "Perforante", ["Versátil (1d10)"], ["versatil"], "drenar", "2 lb.", 2.0, "5 PO"),
    _weapon("latigo", "Látigo", "Whip", "Cuerpo a cuerpo marcial", "1d4", "Cortante", ["Sutileza", "Alcance"], ["sutileza", "alcance"], "ralentizar", "3 lb.", 3.0, "2 PO"),
    # -------------------------------------------------------------------------
    # ARMAS MARCIALES A DISTANCIA (6)
    # -------------------------------------------------------------------------
    _weapon("cerbatana", "Cerbatana", "Blowgun", "A distancia marcial", "1", "Perforante", ["Munición (25/100 pies; Agujas)", "Recarga"], ["municion", "rango", "recarga"], "hostigar", "1 lb.", 1.0, "10 PO"),
    _weapon("ballesta-de-mano", "Ballesta de Mano", "Hand Crossbow", "A distancia marcial", "1d6", "Perforante", ["Munición (30/120 pies; Virotes)", "Ligera", "Recarga"], ["municion", "rango", "ligera", "recarga"], "hostigar", "3 lb.", 3.0, "75 PO"),
    _weapon("ballesta-pesada", "Ballesta Pesada", "Heavy Crossbow", "A distancia marcial", "1d10", "Perforante", ["Munición (100/400 pies; Virotes)", "Pesada", "Recarga", "Dos Manos"], ["municion", "rango", "pesada", "recarga", "dos-manos"], "empujar", "18 lb.", 18.0, "50 PO"),
    _weapon("arco-largo", "Arco Largo", "Longbow", "A distancia marcial", "1d8", "Perforante", ["Munición (150/600 pies; Flechas)", "Pesada", "Dos Manos"], ["municion", "rango", "pesada", "dos-manos"], "ralentizar", "2 lb.", 2.0, "50 PO"),
    _weapon("mosquete", "Mosquete", "Musket", "A distancia marcial", "1d12", "Perforante", ["Munición (40/120 pies; Balas)", "Recarga", "Dos Manos"], ["municion", "rango", "recarga", "dos-manos"], "ralentizar", "10 lb.", 10.0, "500 PO"),
    _weapon("pistola", "Pistola", "Pistol", "A distancia marcial", "1d10", "Perforante", ["Munición (30/90 pies; Balas)", "Recarga"], ["municion", "rango", "recarga"], "hostigar", "3 lb.", 3.0, "250 PO"),
    # -------------------------------------------------------------------------
    # ARMADURAS Y ESCUDO (13) — p. 218
    # -------------------------------------------------------------------------
    _armor("armadura-acolchada", "Armadura Acolchada", "Padded Armor", "Armadura ligera", "11 + mod. DES", None, True, "1 minuto", "1 minuto", "8 lb.", 8.0, "5 PO"),
    _armor("armadura-de-cuero", "Armadura de Cuero", "Leather Armor", "Armadura ligera", "11 + mod. DES", None, False, "1 minuto", "1 minuto", "10 lb.", 10.0, "10 PO"),
    _armor("armadura-de-cuero-tachonado", "Armadura de Cuero Tachonado", "Studded Leather Armor", "Armadura ligera", "12 + mod. DES", None, False, "1 minuto", "1 minuto", "13 lb.", 13.0, "45 PO"),
    _armor("armadura-de-pieles", "Armadura de Pieles", "Hide Armor", "Armadura media", "12 + mod. DES (máx. 2)", None, False, "5 minutos", "1 minuto", "12 lb.", 12.0, "10 PO"),
    _armor("camisote-de-mallas", "Camisote de Mallas", "Chain Shirt", "Armadura media", "13 + mod. DES (máx. 2)", None, False, "5 minutos", "1 minuto", "20 lb.", 20.0, "50 PO"),
    _armor("cota-de-escamas", "Cota de Escamas", "Scale Mail", "Armadura media", "14 + mod. DES (máx. 2)", None, True, "5 minutos", "1 minuto", "45 lb.", 45.0, "50 PO"),
    _armor("coraza", "Coraza", "Breastplate", "Armadura media", "14 + mod. DES (máx. 2)", None, False, "5 minutos", "1 minuto", "20 lb.", 20.0, "400 PO"),
    _armor("semiarmadura", "Semiarmadura", "Half Plate Armor", "Armadura media", "15 + mod. DES (máx. 2)", None, True, "5 minutos", "1 minuto", "40 lb.", 40.0, "750 PO"),
    _armor("cota-de-anillas", "Cota de Anillas", "Ring Mail", "Armadura pesada", "14", None, True, "10 minutos", "5 minutos", "40 lb.", 40.0, "30 PO"),
    _armor("cota-de-mallas", "Cota de Mallas", "Chain Mail", "Armadura pesada", "16", "FUE 13", True, "10 minutos", "5 minutos", "55 lb.", 55.0, "75 PO"),
    _armor("armadura-de-bandas", "Armadura de Bandas", "Splint Armor", "Armadura pesada", "17", "FUE 15", True, "10 minutos", "5 minutos", "60 lb.", 60.0, "200 PO"),
    _armor("armadura-de-placas", "Armadura de Placas", "Plate Armor", "Armadura pesada", "18", "FUE 15", True, "10 minutos", "5 minutos", "65 lb.", 65.0, "1,500 PO"),
    _armor("escudo", "Escudo", "Shield", "Escudo", "+2", None, False, "1 acción", "1 acción", "6 lb.", 6.0, "10 PO"),
    # -------------------------------------------------------------------------
    # HERRAMIENTAS DE ARTESANO (17) — p. 219-220
    # -------------------------------------------------------------------------
    _tool("suministros-de-alquimista", "Suministros de Alquimista", "Alchemist's Supplies", "Herramienta de artesano", "Inteligencia", "Identificar una sustancia (CD 15) o iniciar un fuego (CD 15).", "Ácido, Fuego de Alquimista, Bolsa de Componentes, Aceite, Papel, Perfume.", None, "8 lb.", 8.0, "50 PO", 219),
    _tool("suministros-de-cervecero", "Suministros de Cervecero", "Brewer's Supplies", "Herramienta de artesano", "Inteligencia", "Detectar bebida envenenada (CD 15) o identificar alcohol (CD 10).", "Antitoxina.", None, "9 lb.", 9.0, "20 PO", 219),
    _tool("suministros-de-caligrafia", "Suministros de Caligrafía", "Calligrapher's Supplies", "Herramienta de artesano", "Destreza", "Escribir texto con adornos que protejan contra falsificación (CD 15).", "Tinta, Pergamino de Conjuro.", None, "5 lb.", 5.0, "10 PO", 219),
    _tool("herramientas-de-carpintero", "Herramientas de Carpintero", "Carpenter's Tools", "Herramienta de artesano", "Fuerza", "Sellar o abrir una puerta o contenedor (CD 20).", "Garrote, Gran Garrote, Bastón, Barril, Cofre, Escalera, Pértiga, Ariete Portátil, Antorcha.", None, "6 lb.", 6.0, "8 PO", 219),
    _tool("herramientas-de-cartografo", "Herramientas de Cartógrafo", "Cartographer's Tools", "Herramienta de artesano", "Sabiduría", "Trazar un mapa de una pequeña área (CD 15).", "Mapa.", None, "6 lb.", 6.0, "15 PO", 219),
    _tool("herramientas-de-zapatero", "Herramientas de Zapatero", "Cobbler's Tools", "Herramienta de artesano", "Destreza", "Modificar calzado para dar Ventaja en la próxima prueba de Acrobacias del portador (CD 10).", "Kit de Escalador.", None, "5 lb.", 5.0, "5 PO", 219),
    _tool("utensilios-de-cocina", "Utensilios de Cocina", "Cook's Utensils", "Herramienta de artesano", "Sabiduría", "Mejorar el sabor de la comida (CD 10) o detectar comida en mal estado o envenenada (CD 15).", "Raciones.", None, "8 lb.", 8.0, "1 PO", 219),
    _tool("herramientas-de-vidriero", "Herramientas de Vidriero", "Glassblower's Tools", "Herramienta de artesano", "Inteligencia", "Discernir qué objeto de vidrio ha contenido una sustancia en las últimas 24 horas (CD 15).", "Botella de Vidrio, Lupa, Catalejo, Vial.", None, "5 lb.", 5.0, "30 PO", 219),
    _tool("herramientas-de-joyero", "Herramientas de Joyero", "Jeweler's Tools", "Herramienta de artesano", "Inteligencia", "Discernir el valor de una gema (CD 15).", "Foco Arcano, Símbolo Sagrado.", None, "2 lb.", 2.0, "25 PO", 219),
    _tool("herramientas-de-curtidor", "Herramientas de Curtidor", "Leatherworker's Tools", "Herramienta de artesano", "Destreza", "Añadir un diseño a un objeto de cuero (CD 10).", "Honda, Látigo, Armadura de Pieles, Armadura de Cuero, Cuero Tachonado, Mochila, Estuche de Virotes, Estuche de Mapas/Pergaminos, Pergamino, Bolsa, Carcaj, Cantimplora.", None, "5 lb.", 5.0, "5 PO", 219),
    _tool("herramientas-de-albanil", "Herramientas de Albañil", "Mason's Tools", "Herramienta de artesano", "Fuerza", "Cincelar un símbolo o agujero en piedra (CD 10).", "Polipasto.", None, "8 lb.", 8.0, "10 PO", 220),
    _tool("suministros-de-pintura", "Suministros de Pintura", "Painter's Supplies", "Herramienta de artesano", "Sabiduría", "Pintar una imagen reconocible de algo que hayas visto (CD 10).", "Foco Druídico, Símbolo Sagrado.", None, "5 lb.", 5.0, "10 PO", 220),
    _tool("herramientas-de-alfarero", "Herramientas de Alfarero", "Potter's Tools", "Herramienta de artesano", "Inteligencia", "Discernir qué contuvo un objeto de cerámica en las últimas 24 horas (CD 15).", "Jarra, Lámpara.", None, "3 lb.", 3.0, "10 PO", 220),
    _tool("herramientas-de-herrero", "Herramientas de Herrero", "Smith's Tools", "Herramienta de artesano", "Fuerza", "Forzar la apertura de una puerta o contenedor (CD 20).", "Cualquier arma cuerpo a cuerpo (excepto Garrote, Gran Garrote, Bastón y Látigo), Armadura Media (excepto Pieles), Armadura Pesada, Bolitas de Metal, Cubo, Abrojos, Cadena, Palanca, Balas de Arma de Fuego, Garfio, Olla de Hierro, Clavos de Hierro, Balas de Honda.", None, "8 lb.", 8.0, "20 PO", 220),
    _tool("herramientas-de-inventor", "Herramientas de Inventor", "Tinker's Tools", "Herramienta de artesano", "Destreza", "Ensamblar un objeto Diminuto de chatarra que se desmorona tras 1 minuto (CD 20).", "Mosquete, Pistola, Campana, Linterna de Ojo de Buey, Linterna con Capucha, Trampa de Caza, Cerradura, Grilletes, Espejo, Pala, Silbato de Señal, Caja de Yesca.", None, "10 lb.", 10.0, "50 PO", 220),
    _tool("herramientas-de-tejedor", "Herramientas de Tejedor", "Weaver's Tools", "Herramienta de artesano", "Destreza", "Remendar un desgarro en ropa (CD 10) o coser un diseño Diminuto (CD 10).", "Armadura Acolchada, Cesta, Saco de Dormir, Manta, Ropa Elegante, Red, Túnica, Cuerda, Saco, Cordel, Tienda, Ropa de Viajero.", None, "5 lb.", 5.0, "1 PO", 220),
    _tool("herramientas-de-tallador-de-madera", "Herramientas de Tallador de Madera", "Woodcarver's Tools", "Herramienta de artesano", "Destreza", "Tallar un patrón en madera (CD 10).", "Garrote, Gran Garrote, Bastón, Armas a Distancia (excepto Pistola, Mosquete y Honda), Foco Arcano, Flechas, Virotes, Foco Druídico, Pluma, Agujas.", None, "5 lb.", 5.0, "1 PO", 220),
    # -------------------------------------------------------------------------
    # OTRAS HERRAMIENTAS (7) — p. 220
    # -------------------------------------------------------------------------
    _tool("kit-de-disfraz", "Kit de Disfraz", "Disguise Kit", "Otra herramienta", "Carisma", "Aplicar maquillaje (CD 10).", "Disfraz.", None, "3 lb.", 3.0, "25 PO", 220),
    _tool("kit-de-falsificacion", "Kit de Falsificación", "Forgery Kit", "Otra herramienta", "Destreza", "Imitar 10 palabras o menos de la escritura de otra persona (CD 15) o duplicar un sello de cera (CD 20).", None, None, "5 lb.", 5.0, "15 PO", 220),
    _tool("set-de-juego", "Set de Juego", "Gaming Set", "Otra herramienta", "Sabiduría", "Discernir si alguien hace trampa (CD 10) o ganar la partida (CD 20).", None, "Dados (1 PP), Ajedrez de Dragones (1 PO), Naipes (5 PP), Apuesta de los Tres Dragones (1 PO).", "—", None, "Varía", 220),
    _tool("kit-de-herboristeria", "Kit de Herboristería", "Herbalism Kit", "Otra herramienta", "Inteligencia", "Identificar una planta (CD 10).", "Antitoxina, Vela, Kit de Sanador, Poción de Curación.", None, "3 lb.", 3.0, "5 PO", 220),
    _tool("instrumento-musical", "Instrumento Musical", "Musical Instrument", "Otra herramienta", "Carisma", "Tocar una melodía conocida (CD 10) o improvisar una canción (CD 15).", None, "Gaita (30 PO, 6 lb.), Tambor (6 PO, 3 lb.), Dulcimer (25 PO, 10 lb.), Flauta (2 PO, 1 lb.), Cuerno (3 PO, 2 lb.), Laúd (35 PO, 2 lb.), Lira (30 PO, 2 lb.), Flauta de Pan (12 PO, 2 lb.), Chirimía (2 PO, 1 lb.), Viola (30 PO, 1 lb.).", "Varía", None, "Varía", 220),
    _tool("herramientas-de-navegacion", "Herramientas de Navegación", "Navigator's Tools", "Otra herramienta", "Sabiduría", "Trazar una ruta (CD 10) o determinar la posición observando las estrellas (CD 15).", None, None, "2 lb.", 2.0, "25 PO", 220),
    _tool("kit-de-envenenador", "Kit de Envenenador", "Poisoner's Kit", "Otra herramienta", "Inteligencia", "Detectar un objeto envenenado (CD 10).", "Veneno Básico.", None, "2 lb.", 2.0, "50 PO", 220),
    _tool("herramientas-de-ladron", "Herramientas de Ladrón", "Thieves' Tools", "Otra herramienta", "Destreza", "Forzar una cerradura (CD 15) o desactivar una trampa (CD 15).", None, None, "1 lb.", 1.0, "25 PO", 220),
    # -------------------------------------------------------------------------
    # EQUIPO DE AVENTURA — MUNICIÓN, FOCOS Y PAQUETES (p. 221-228)
    # -------------------------------------------------------------------------
    _gear(
        "municion", "Munición", "Ammunition", "Munición", "Varía", "Varía", None,
        "Munición necesaria para armas con la propiedad Munición. El almacenamiento (carcaj, estuche o bolsa) se compra por separado.",
        221,
        variants=[
            {"name": "Flechas (20)", "weight": "1 lb.", "cost": "1 PO", "note": "Almacenamiento: Carcaj"},
            {"name": "Virotes de ballesta (20)", "weight": "1 lb.", "cost": "1 PO", "note": "Almacenamiento: Estuche"},
            {"name": "Balas de arma de fuego (10)", "weight": "2 lb.", "cost": "3 PO", "note": "Almacenamiento: Bolsa"},
            {"name": "Balas de honda (20)", "weight": "1 lb.", "cost": "4 PC", "note": "Almacenamiento: Bolsa"},
            {"name": "Agujas de cerbatana (50)", "weight": "1 lb.", "cost": "1 PO", "note": "Almacenamiento: Bolsa"},
        ],
    ),
    _gear(
        "foco-arcano", "Foco Arcano", "Arcane Focus", "Foco de conjuración", "Varía", "Varía", None,
        "Objeto tallado o adornado con gemas para canalizar magia arcana. Un Hechicero, Brujo o Mago puede usarlo como Foco de Conjuración.",
        223,
        variants=[
            {"name": "Cristal", "weight": "1 lb.", "cost": "10 PO"},
            {"name": "Orbe", "weight": "3 lb.", "cost": "20 PO"},
            {"name": "Vara", "weight": "2 lb.", "cost": "10 PO"},
            {"name": "Bastón (sirve como Bastón)", "weight": "4 lb.", "cost": "5 PO"},
            {"name": "Varita", "weight": "1 lb.", "cost": "10 PO"},
        ],
    ),
    _gear(
        "foco-druidico", "Foco Druídico", "Druidic Focus", "Foco de conjuración", "Varía", "Varía", None,
        "Objeto natural tallado o pintado para canalizar magia primigenia. Un Druida o Guardabosques puede usarlo como Foco de Conjuración.",
        224,
        variants=[
            {"name": "Rama de muérdago", "weight": "—", "cost": "1 PO"},
            {"name": "Bastón de madera (sirve como Bastón)", "weight": "4 lb.", "cost": "5 PO"},
            {"name": "Varita de tejo", "weight": "1 lb.", "cost": "10 PO"},
        ],
    ),
    _gear(
        "simbolo-sagrado", "Símbolo Sagrado", "Holy Symbol", "Foco de conjuración", "Varía", "Varía", None,
        "Emblema o reliquia divina que un Clérigo o Paladín puede usar como Foco de Conjuración.",
        225,
        variants=[
            {"name": "Amuleto (llevado o sostenido)", "weight": "1 lb.", "cost": "5 PO"},
            {"name": "Emblema (en tela o escudo)", "weight": "—", "cost": "5 PO"},
            {"name": "Relicario (sostenido)", "weight": "2 lb.", "cost": "5 PO"},
        ],
    ),
    _gear("bolsa-de-componentes", "Bolsa de Componentes", "Component Pouch", "Foco de conjuración", "25 PO", "2 lb.", 2.0, "Bolsa impermeable con compartimentos que contienen todos los componentes materiales sin coste de tus conjuros.", 224),
    # Consumibles y alquimia básica
    _gear("acido", "Ácido", "Acid", "Consumible", "25 PO", "1 lb.", 1.0, "Al atacar puedes reemplazar un ataque lanzando un frasco a 20 pies. El objetivo debe superar salvación de Destreza (CD 8 + mod. DES + competencia) o sufrir 2d6 de daño por Ácido.", 221),
    _gear("fuego-de-alquimista", "Fuego de Alquimista", "Alchemist's Fire", "Consumible", "50 PO", "1 lb.", 1.0, "Al atacar puedes reemplazar un ataque lanzando un frasco a 20 pies. Salvación de Destreza (CD 8 + mod. DES + competencia) o 1d4 de daño por Fuego y comienza a arder.", 221),
    _gear("antitoxina", "Antitoxina", "Antitoxin", "Consumible", "50 PO", "—", 0.0, "Como Acción Adicional, bebes un frasco para obtener Ventaja en tiradas de salvación para evitar o terminar la condición Envenenado durante 1 hora.", 221),
    _gear("agua-bendita", "Agua Bendita", "Holy Water", "Consumible", "25 PO", "1 lb.", 1.0, "Al atacar puedes reemplazar un ataque lanzándola a 20 pies. Salvación de Destreza (CD 8 + mod. DES + competencia) o 2d8 de daño Radiante si el objetivo es un Infernal o No-Muerto.", 225),
    _gear("aceite", "Aceite", "Oil", "Consumible", "1 PP", "1 lb.", 1.0, "Empapa a una criatura (lanzado a 20 pies, +5 daño de fuego al arder durante 1 minuto), cubre un área de 5 pies (5 daño de fuego por 2 turnos) o sirve como combustible 6 horas en lámpara/linterna.", 226),
    _gear("perfume", "Perfume", "Perfume", "Consumible", "5 PO", "—", 0.0, "Vial de 4 onzas. Durante 1 hora tras aplicarlo tienes Ventaja en pruebas de Carisma (Persuasión) para influir en un humanoide indiferente a 5 pies.", 226),
    _gear("veneno-basico", "Veneno Básico", "Poison, Basic", "Consumible", "100 PO", "—", 0.0, "Como Acción Adicional cubre un arma o hasta 3 piezas de munición. El próximo impacto perforante o cortante en 1 minuto inflige 1d4 de daño adicional por Veneno.", 226),
    _gear("raciones", "Raciones", "Rations", "Consumible", "5 PP", "2 lb.", 2.0, "Alimentos secos listos para viajar (carne seca, frutos secos, galleta dura y nueces) equivalentes a un día de comida.", 227),
    # Paquetes de equipo (7)
    _gear("paquete-de-ladron", "Paquete de Ladrón", "Burglar's Pack", "Paquete", "16 PO", "42 lb.", 42.0, "Conjunto completo para infiltración y exploración urbana.", 223, contents=["Mochila", "Bolitas de metal", "Campana", "10 velas", "Palanca", "Linterna con capucha", "7 frascos de aceite", "5 días de raciones", "Cuerda", "Caja de yesca", "Cantimplora"]),
    _gear("paquete-de-diplomatico", "Paquete de Diplomático", "Diplomat's Pack", "Paquete", "39 PO", "39 lb.", 39.0, "Equipo orientado a negociaciones, viajes formales y documentación.", 224, contents=["Cofre", "Ropa elegante", "Tinta", "5 plumas", "Lámpara", "2 estuches de mapas/pergaminos", "4 frascos de aceite", "5 hojas de papel", "5 hojas de pergamino", "Perfume", "Caja de yesca"]),
    _gear("paquete-de-explorador-de-mazmorras", "Paquete de Explorador de Mazmorras", "Dungeoneer's Pack", "Paquete", "12 PO", "55 lb.", 55.0, "Suministros básicos para adentrarse en ruinas y subterráneos.", 224, contents=["Mochila", "Abrojos", "Palanca", "2 frascos de aceite", "10 días de raciones", "Cuerda", "Caja de yesca", "10 antorchas", "Cantimplora"]),
    _gear("paquete-de-artista", "Paquete de Artista", "Entertainer's Pack", "Paquete", "40 PO", "58.5 lb.", 58.5, "Equipo de actuación e iluminación para artistas itinerantes.", 224, contents=["Mochila", "Saco de dormir", "Campana", "Linterna de ojo de buey", "3 disfraces", "Espejo", "8 frascos de aceite", "9 días de raciones", "Caja de yesca", "Cantimplora"]),
    _gear("paquete-de-explorador", "Paquete de Explorador", "Explorer's Pack", "Paquete", "10 PO", "55 lb.", 55.0, "Equipo esencial para viajes largos por tierras salvajes.", 224, contents=["Mochila", "Saco de dormir", "2 frascos de aceite", "10 días de raciones", "Cuerda", "Caja de yesca", "10 antorchas", "Cantimplora"]),
    _gear("paquete-de-sacerdote", "Paquete de Sacerdote", "Priest's Pack", "Paquete", "33 PO", "29 lb.", 29.0, "Suministros ceremoniales y de viaje para clérigos y devotos.", 227, contents=["Mochila", "Manta", "Agua bendita", "Lámpara", "7 días de raciones", "Túnica", "Caja de yesca"]),
    _gear("paquete-de-erudito", "Paquete de Erudito", "Scholar's Pack", "Paquete", "40 PO", "22 lb.", 22.0, "Material de estudio e investigación de campo.", 227, contents=["Mochila", "Libro", "Tinta", "Pluma", "Lámpara", "10 frascos de aceite", "10 hojas de pergamino", "Caja de yesca"]),
    # Equipo general de aventura (ordenado alfabéticamente)
    _gear("mochila", "Mochila", "Backpack", "Equipo general", "2 PO", "5 lb.", 5.0, "Puede cargar hasta 30 libras dentro de 1 pie cúbico. También puede servir como alforja.", 223),
    _gear("bolitas-de-metal", "Bolitas de Metal", "Ball Bearings", "Equipo general", "1 PO", "2 lb.", 2.0, "Como acción de Utilizar, cubre un área de 10 pies cuadrados a 10 pies de ti. Quien entre debe superar salvación de Destreza CD 10 o caer Derribado.", 223),
    _gear("barril", "Barril", "Barrel", "Equipo general", "2 PO", "70 lb.", 70.0, "Contiene hasta 40 galones de líquido o hasta 4 pies cúbicos de productos secos.", 223),
    _gear("cesta", "Cesta", "Basket", "Equipo general", "4 PP", "2 lb.", 2.0, "Contiene hasta 40 libras dentro de 2 pies cúbicos.", 223),
    _gear("saco-de-dormir", "Saco de Dormir", "Bedroll", "Equipo general", "1 PO", "7 lb.", 7.0, "Para una criatura Pequeña o Mediana. Mientras estás dentro superas automáticamente las tiradas de salvación contra frío extremo.", 223),
    _gear("campana", "Campana", "Bell", "Equipo general", "1 PO", "—", 0.0, "Al hacerla sonar como acción de Utilizar, produce un sonido audible hasta a 60 pies.", 223),
    _gear("manta", "Manta", "Blanket", "Equipo general", "5 PP", "3 lb.", 3.0, "Envuelto en ella tienes Ventaja en tiradas de salvación contra frío extremo.", 223),
    _gear("polipasto", "Polipasto", "Block and Tackle", "Equipo general", "1 PO", "5 lb.", 5.0, "Te permite levantar hasta cuatro veces el peso que normalmente podrías levantar.", 223),
    _gear("libro", "Libro", "Book", "Equipo general", "25 PO", "5 lb.", 5.0, "Consultar un libro de no ficción preciso otorga un bono de +5 a pruebas de Inteligencia (Arcano, Historia, Naturaleza o Religión) sobre ese tema.", 223),
    _gear("botella-de-vidrio", "Botella de Vidrio", "Bottle, Glass", "Equipo general", "2 PO", "2 lb.", 2.0, "Contiene hasta 1½ pintas de líquido.", 223),
    _gear("cubo", "Cubo", "Bucket", "Equipo general", "5 PC", "2 lb.", 2.0, "Contiene hasta medio pie cúbico de contenido.", 223),
    _gear("abrojos", "Abrojos", "Caltrops", "Equipo general", "1 PO", "2 lb.", 2.0, "Como acción de Utilizar, cubren un área de 5 pies cuadrados a 5 pies. Quien entre debe superar salvación de Destreza CD 15 o recibir 1 daño perforante y reducir su Velocidad a 0 hasta el inicio de su próximo turno.", 223),
    _gear("vela", "Vela", "Candle", "Equipo general", "1 PC", "—", 0.0, "Arde durante 1 hora emitiendo Luz Brillante en 5 pies y Luz Tenue en 5 pies adicionales.", 223),
    _gear("estuche-de-virotes", "Estuche de Virotes de Ballesta", "Case, Crossbow Bolt", "Equipo general", "1 PO", "1 lb.", 1.0, "Contiene hasta 20 virotes de ballesta.", 223),
    _gear("estuche-de-mapas-pergaminos", "Estuche de Mapas o Pergaminos", "Case, Map or Scroll", "Equipo general", "1 PO", "1 lb.", 1.0, "Contiene hasta 10 hojas de papel o 5 hojas de pergamino.", 223),
    _gear("cadena", "Cadena", "Chain", "Equipo general", "5 PO", "10 lb.", 10.0, "Como acción de Utilizar ata a una criatura a 5 pies (Agarrada, Incapacitada o Apresada) con Atletismo CD 13. Escapar requiere Acrobacias CD 18 o romperla con Atletismo CD 20.", 223),
    _gear("cofre", "Cofre", "Chest", "Equipo general", "5 PO", "25 lb.", 25.0, "Contiene hasta 12 pies cúbicos de contenido.", 224),
    _gear("kit-de-escalador", "Kit de Escalador", "Climber's Kit", "Equipo general", "25 PO", "12 lb.", 12.0, "Incluye pitones, guantes, puntas y arnés. Como acción de Utilizar te anclas para no caer más de 25 pies desde el punto de anclaje.", 224),
    _gear("ropa-elegante", "Ropa Elegante", "Clothes, Fine", "Equipo general", "15 PO", "6 lb.", 6.0, "Prendas costosas y adornadas requeridas en ciertos eventos y entornos nobles.", 224),
    _gear("ropa-de-viajero", "Ropa de Viajero", "Clothes, Traveler's", "Equipo general", "2 PO", "4 lb.", 4.0, "Prendas resistentes diseñadas para viajar por todo tipo de entornos.", 224),
    _gear("disfraz", "Disfraz", "Costume", "Equipo general", "5 PO", "4 lb.", 4.0, "Mientras lo llevas puesto, tienes Ventaja en pruebas de habilidad para hacerte pasar por la persona o tipo de persona representada.", 224),
    _gear("palanca", "Palanca", "Crowbar", "Equipo general", "2 PO", "5 lb.", 5.0, "Otorga Ventaja en las pruebas de Fuerza donde pueda aplicarse efecto de palanca.", 224),
    _gear("frasco", "Frasco", "Flask", "Equipo general", "2 PC", "1 lb.", 1.0, "Contiene hasta 1 pinta de líquido.", 224),
    _gear("garfio-de-escalada", "Garfio de Escalada", "Grappling Hook", "Equipo general", "2 PO", "4 lb.", 4.0, "Como acción de Utilizar se lanza a un punto de agarre a 50 pies (prueba de Destreza Acrobacias CD 15 para engancharlo).", 224),
    _gear("kit-de-sanador", "Kit de Sanador", "Healer's Kit", "Equipo general", "5 PO", "3 lb.", 3.0, "Tiene 10 usos. Como acción de Utilizar estabiliza automáticamente a una criatura inconsciente con 0 PG sin prueba de Medicina.", 224),
    _gear("trampa-de-caza", "Trampa de Caza", "Hunting Trap", "Equipo general", "5 PO", "25 lb.", 25.0, "Anillo dentado con cadena. Al pisarlo, salvación de Destreza CD 13 o 1d4 perforante y Velocidad 0; liberarse requiere Atletismo CD 13.", 225),
    _gear("tinta", "Tinta", "Ink", "Equipo general", "10 PO", "—", 0.0, "Botella de 1 onza suficiente para escribir unas 500 páginas.", 225),
    _gear("pluma", "Pluma", "Ink Pen", "Equipo general", "2 PC", "—", 0.0, "Se usa junto con tinta para escribir o dibujar.", 225),
    _gear("jarra", "Jarra", "Jug", "Equipo general", "2 PC", "4 lb.", 4.0, "Contiene hasta 1 galón de líquido.", 225),
    _gear("escalera", "Escalera", "Ladder", "Equipo general", "1 PP", "25 lb.", 25.0, "Escalera rígida de 10 pies de altura.", 225),
    _gear("lampara", "Lámpara", "Lamp", "Equipo general", "5 PP", "1 lb.", 1.0, "Quema aceite para emitir Luz Brillante en 15 pies y Luz Tenue en 30 pies adicionales.", 225),
    _gear("linterna-de-ojo-de-buey", "Linterna de Ojo de Buey", "Lantern, Bullseye", "Equipo general", "10 PO", "2 lb.", 2.0, "Quema aceite para emitir Luz Brillante en un cono de 60 pies y Luz Tenue en 60 pies adicionales.", 225),
    _gear("linterna-con-capucha", "Linterna con Capucha", "Lantern, Hooded", "Equipo general", "5 PO", "2 lb.", 2.0, "Emite Luz Brillante en 30 pies y Luz Tenue en 30 pies adicionales. Bajar o subir la capucha como Acción Adicional la reduce a 5 pies de Luz Tenue.", 225),
    _gear("cerradura", "Cerradura", "Lock", "Equipo general", "10 PO", "1 lb.", 1.0, "Incluye llave. Forzarla con Herramientas de Ladrón requiere Destreza (Juego de Manos) CD 15.", 225),
    _gear("lupa", "Lupa", "Magnifying Glass", "Equipo general", "100 PO", "—", 0.0, "Otorga Ventaja en pruebas de habilidad para tasar o inspeccionar objetos pequeños; puede iniciar fuego con luz solar y yesca en 5 minutos.", 225),
    _gear("grilletes", "Grilletes", "Manacles", "Equipo general", "2 PO", "6 lb.", 6.0, "Atan a una criatura Pequeña o Mediana a 5 pies (Juego de Manos CD 13). Escapar requiere Juego de Manos CD 20, abrir con herramientas CD 15 o romperlos con Atletismo CD 25.", 225),
    _gear("mapa", "Mapa", "Map", "Equipo general", "1 PO", "—", 0.0, "Consultar un mapa preciso otorga +5 a pruebas de Sabiduría (Supervivencia) para orientarte en el área representada.", 226),
    _gear("espejo", "Espejo", "Mirror", "Equipo general", "5 PO", "1/2 lb.", 0.5, "Espejo de acero de mano útil para asomarse a esquinas o reflejar señales de luz.", 226),
    _gear("red", "Red", "Net", "Equipo general", "1 PO", "3 lb.", 3.0, "Reemplaza un ataque lanzándola a 15 pies. Salvación de Destreza (CD 8 + DES + competencia) o condición Apresado (criaturas Enormes o mayores superan automáticamente). Escapar: Atletismo CD 10 o destruir la red (CA 10, 5 PG).", 226),
    _gear("papel", "Papel", "Paper", "Equipo general", "2 PP", "—", 0.0, "Una hoja de papel con espacio para unas 250 palabras escritas a mano.", 226),
    _gear("pergamino", "Pergamino", "Parchment", "Equipo general", "1 PP", "—", 0.0, "Una hoja de pergamino con espacio para unas 250 palabras escritas a mano.", 226),
    _gear("pertiga", "Pértiga", "Pole", "Equipo general", "5 PC", "7 lb.", 7.0, "Mide 10 pies de largo. Permite tantear a 10 pies y otorga Ventaja en Atletismo al usarla para saltar.", 227),
    _gear("olla-de-hierro", "Olla de Hierro", "Pot, Iron", "Equipo general", "2 PO", "10 lb.", 10.0, "Contiene hasta 1 galón de contenido.", 227),
    _gear("bolsa", "Bolsa", "Pouch", "Equipo general", "5 PP", "1 lb.", 1.0, "Contiene hasta 6 libras en un quinto de pie cúbico.", 227),
    _gear("carcaj", "Carcaj", "Quiver", "Equipo general", "1 PO", "1 lb.", 1.0, "Contiene hasta 20 flechas.", 227),
    _gear("ariete-portatil", "Ariete Portátil", "Ram, Portable", "Equipo general", "4 PO", "35 lb.", 35.0, "Otorga +4 a pruebas de Fuerza para derribar puertas (con ayuda de otro personaje, además tienes Ventaja).", 227),
    _gear("tunica", "Túnica", "Robe", "Equipo general", "1 PO", "4 lb.", 4.0, "Prenda vocacional o ceremonial.", 227),
    _gear("cuerda", "Cuerda", "Rope", "Equipo general", "1 PO", "5 lb.", 5.0, "Cuerda de 50 pies. Permite atar nudos (Juego de Manos CD 10) o inmovilizar criaturas (escapar: Acrobacias CD 15; romperla: Atletismo CD 20).", 227),
    _gear("saco", "Saco", "Sack", "Equipo general", "1 PC", "1/2 lb.", 0.5, "Contiene hasta 30 libras en 1 pie cúbico.", 227),
    _gear("pala", "Pala", "Shovel", "Equipo general", "2 PO", "5 lb.", 5.0, "Trabajando 1 hora permite cavar un agujero de 5 pies de lado en tierra o suelo blando.", 227),
    _gear("silbato-de-senal", "Silbato de Señal", "Signal Whistle", "Equipo general", "5 PC", "—", 0.0, "Como acción de Utilizar emite un sonido audible hasta a 600 pies.", 227),
    _gear("clavos-de-hierro", "Clavos de Hierro (10)", "Spikes, Iron", "Equipo general", "1 PO", "5 lb.", 5.0, "Paquete de 10 clavos que se pueden clavar en madera o tierra para bloquear puertas o atar cuerdas.", 227),
    _gear("catalejo", "Catalejo", "Spyglass", "Equipo general", "1,000 PO", "1 lb.", 1.0, "Aumenta al doble el tamaño aparente de los objetos vistos a través de él.", 228),
    _gear("cordel", "Cordel", "String", "Equipo general", "1 PP", "—", 0.0, "Cordel de 10 pies de largo que permite hacer nudos como acción de Utilizar.", 228),
    _gear("tienda", "Tienda de Campaña", "Tent", "Equipo general", "2 PO", "20 lb.", 20.0, "Refugio de tela con capacidad para dos criaturas Pequeñas o Medianas.", 228),
    _gear("caja-de-yesca", "Caja de Yesca", "Tinderbox", "Equipo general", "5 PP", "1 lb.", 1.0, "Pedernal, acero y yesca. Enciende una vela, lámpara, linterna o antorcha como Acción Adicional (otros fuegos en 1 minuto).", 228),
    _gear("antorcha", "Antorcha", "Torch", "Equipo general", "1 PC", "1 lb.", 1.0, "Arde 1 hora emitiendo Luz Brillante en 20 pies y Luz Tenue en 20 pies adicionales. Como arma cuerpo a cuerpo simple inflige 1 de daño por Fuego.", 228),
    _gear("vial", "Vial", "Vial", "Equipo general", "1 PO", "—", 0.0, "Contiene hasta 4 onzas de líquido.", 228),
    _gear("cantimplora", "Cantimplora", "Waterskin", "Equipo general", "2 PP", "5 lb. (llena)", 5.0, "Contiene hasta 4 pintas de agua.", 228),
    # -------------------------------------------------------------------------
    # MONTURAS Y VEHÍCULOS (p. 228-229)
    # -------------------------------------------------------------------------
    _mount_vehicle("camello", "Camello", "Camel", "Montura", "50 PO", "—", None, "Montura · Carga: 450 lb.", "Animal de carga y monta resistente a desiertos. Capacidad de carga: 450 lb.", 228, {"carry_capacity": "450 lb."}),
    _mount_vehicle("elefante", "Elefante", "Elephant", "Montura", "200 PO", "—", None, "Montura · Carga: 1,320 lb.", "Montura de gran porte y fuerza excepcional. Capacidad de carga: 1,320 lb.", 228, {"carry_capacity": "1,320 lb."}),
    _mount_vehicle("caballo-de-tiro", "Caballo de Tiro", "Draft Horse", "Montura", "50 PO", "—", None, "Montura · Carga: 540 lb.", "Caballo robusto entrenado para tirar carros y carretas. Capacidad de carga: 540 lb.", 228, {"carry_capacity": "540 lb."}),
    _mount_vehicle("caballo-de-monta", "Caballo de Monta", "Riding Horse", "Montura", "75 PO", "—", None, "Montura · Carga: 480 lb.", "Caballo ágil para viajes y desplazamientos rápidos. Capacidad de carga: 480 lb.", 228, {"carry_capacity": "480 lb."}),
    _mount_vehicle("mastin", "Mastín", "Mastiff", "Montura", "25 PO", "—", None, "Montura · Carga: 195 lb.", "Perro de gran tamaño apto como montura para criaturas Pequeñas. Capacidad de carga: 195 lb.", 228, {"carry_capacity": "195 lb."}),
    _mount_vehicle("mula", "Mula / Burro", "Mule", "Montura", "8 PO", "—", None, "Montura · Carga: 420 lb.", "Animal resistente de carga para expediciones. Capacidad de carga: 420 lb.", 228, {"carry_capacity": "420 lb."}),
    _mount_vehicle("poni", "Poni", "Pony", "Montura", "30 PO", "—", None, "Montura · Carga: 225 lb.", "Montura compacta ideal para criaturas Pequeñas. Capacidad de carga: 225 lb.", 228, {"carry_capacity": "225 lb."}),
    _mount_vehicle("caballo-de-guerra", "Caballo de Guerra", "Warhorse", "Montura", "400 PO", "—", None, "Montura · Carga: 540 lb.", "Caballo entrenado para combate. Capacidad de carga: 540 lb.", 228, {"carry_capacity": "540 lb."}),
    # Arneses, sillas y vehículos tirados
    _mount_vehicle("carruaje", "Carruaje", "Carriage", "Vehículo terrestre", "100 PO", "600 lb.", 600.0, "Vehículo terrestre · 600 lb.", "Carruaje cerrado tirado por animales de tiro.", 229, {"vehicle_type": "Vehículo tirado"}),
    _mount_vehicle("carreta", "Carreta", "Cart", "Vehículo terrestre", "15 PO", "200 lb.", 200.0, "Vehículo terrestre · 200 lb.", "Carreta ligera de dos ruedas para carga o transporte.", 229, {"vehicle_type": "Vehículo tirado"}),
    _mount_vehicle("cuadriga", "Carro de Guerra (Cuádriga)", "Chariot", "Vehículo terrestre", "250 PO", "100 lb.", 100.0, "Vehículo terrestre · 100 lb.", "Carro ligero de combate tirado por caballos.", 229, {"vehicle_type": "Vehículo tirado"}),
    _mount_vehicle("silla-de-montar-exotica", "Silla de Montar Exótica", "Saddle, Exotic", "Arneses y sillas", "60 PO", "40 lb.", 40.0, "Necesaria para monturas acuáticas o voladoras.", "Incluye bocado, brida y riendas. Obligatoria para montar criaturas acuáticas o voladoras.", 229, {"vehicle_type": "Silla de montar"}),
    _mount_vehicle("silla-de-montar-militar", "Silla de Montar Militar", "Saddle, Military", "Arneses y sillas", "20 PO", "30 lb.", 30.0, "Otorga Ventaja en pruebas para permanecer montado.", "Incluye bocado, brida y riendas. Da Ventaja en pruebas de habilidad para no caer de la montura.", 229, {"vehicle_type": "Silla de montar"}),
    _mount_vehicle("silla-de-montar-comun", "Silla de Montar de Viaje", "Saddle, Riding", "Arneses y sillas", "10 PO", "25 lb.", 25.0, "Silla estándar con bocado, brida y riendas.", "Silla estándar para monturas terrestres.", 229, {"vehicle_type": "Silla de montar"}),
    _mount_vehicle("trineo", "Trineo", "Sled", "Vehículo terrestre", "20 PO", "300 lb.", 300.0, "Vehículo terrestre · 300 lb.", "Vehículo de patines para desplazarse sobre nieve o hielo.", 229, {"vehicle_type": "Vehículo tirado"}),
    _mount_vehicle("vagon", "Vagón / Carreta Grande", "Wagon", "Vehículo terrestre", "35 PO", "400 lb.", 400.0, "Vehículo terrestre · 400 lb.", "Vehículo de cuatro ruedas para transporte pesado de suministros.", 229, {"vehicle_type": "Vehículo tirado"}),
    # Vehículos acuáticos y aéreos
    _mount_vehicle("aeronave", "Aeronave", "Airship", "Vehículo acuático/aéreo", "40,000 PO", "—", None, "8 mph · Tripulación 10 · CA 13 · PG 300", "Navío volador para transporte aéreo de larga distancia.", 229, {"speed": "8 mph", "crew": 10, "passengers": 20, "cargo": "1 ton.", "ac": 13, "hp": 300, "damage_threshold": "—"}),
    _mount_vehicle("galera", "Galera", "Galley", "Vehículo acuático/aéreo", "30,000 PO", "—", None, "4 mph · Tripulación 80 · CA 15 · PG 500", "Gran buque de remos y vela con umbral de daño 20.", 229, {"speed": "4 mph", "crew": 80, "passengers": 0, "cargo": "150 ton.", "ac": 15, "hp": 500, "damage_threshold": "20"}),
    _mount_vehicle("barco-de-quilla", "Barco de Quilla", "Keelboat", "Vehículo acuático/aéreo", "3,000 PO", "—", None, "1 mph · Tripulación 1 · CA 15 · PG 100", "Embarcación fluvial y costera manejable por una sola persona.", 229, {"speed": "1 mph", "crew": 1, "passengers": 6, "cargo": "1/2 ton.", "ac": 15, "hp": 100, "damage_threshold": "10"}),
    _mount_vehicle("drakkar", "Barco Largo (Drakkar)", "Longship", "Vehículo acuático/aéreo", "10,000 PO", "—", None, "3 mph · Tripulación 40 · CA 15 · PG 300", "Navío ágil de remos y vela con capacidad para 150 pasajeros.", 229, {"speed": "3 mph", "crew": 40, "passengers": 150, "cargo": "10 ton.", "ac": 15, "hp": 300, "damage_threshold": "15"}),
    _mount_vehicle("bote-de-remos", "Bote de Remos", "Rowboat", "Vehículo acuático/aéreo", "50 PO", "100 lb.", 100.0, "1½ mph · Tripulación 1 · CA 11 · PG 50", "Bote ligero para lagos y ríos; puede transportarse fuera del agua.", 229, {"speed": "1½ mph", "crew": 1, "passengers": 3, "cargo": "—", "ac": 11, "hp": 50, "damage_threshold": "—"}),
    _mount_vehicle("velero", "Velero", "Sailing Ship", "Vehículo acuático/aéreo", "10,000 PO", "—", None, "2 mph · Tripulación 20 · CA 15 · PG 300", "Barco oceánico de vela para comercio y expediciones.", 229, {"speed": "2 mph", "crew": 20, "passengers": 20, "cargo": "100 ton.", "ac": 15, "hp": 300, "damage_threshold": "15"}),
    _mount_vehicle("barco-de-guerra", "Barco de Guerra", "Warship", "Vehículo acuático/aéreo", "25,000 PO", "—", None, "2½ mph · Tripulación 60 · CA 15 · PG 500", "Navío militar reforzado con umbral de daño 20.", 229, {"speed": "2½ mph", "crew": 60, "passengers": 60, "cargo": "200 ton.", "ac": 15, "hp": 500, "damage_threshold": "20"}),
]

# =============================================================================
# OBJETOS MÁGICOS INCLUIDOS EN EL MANUAL DEL JUGADOR 2024 (Cap. 6, p. 227)
# =============================================================================

MAGIC_ITEMS_PHB: list[dict[str, Any]] = [
    {
        "id": "pocion-de-curacion",
        "name_es": "Poción de Curación",
        "name_en": "Potion of Healing",
        "item_type": "Poción",
        "rarity": "Común",
        "requires_attunement": False,
        "attunement_req": None,
        "cost_text": "50 PO",
        "summary": "Como Acción Adicional, recupera 2d4 + 2 Puntos de Golpe al beberla o administrarla.",
        "description": "Objeto mágico consumible (1/2 lb.). Como Acción Adicional, puedes beber esta poción o administrársela a otra criatura a 5 pies de ti. Quien beba el fluido rojo recupera 2d4 + 2 Puntos de Golpe. Puede elaborarse con un Kit de Herboristería en 1 día y 25 PO de materiales.",
        "page": 227,
    },
    {
        "id": "pergamino-de-conjuro-truco",
        "name_es": "Pergamino de Conjuro (Truco)",
        "name_en": "Spell Scroll (Cantrip)",
        "item_type": "Pergamino",
        "rarity": "Común",
        "requires_attunement": False,
        "attunement_req": None,
        "cost_text": "30 PO",
        "summary": "Contiene un truco lanzable sin componentes materiales (CD 13, ataque +5).",
        "description": "Lleva escritas las palabras de un truco elegido por su creador. Si el conjuro figura en la lista de tu clase, puedes leer el pergamino y lanzarlo con su tiempo normal sin componentes materiales (CD de salvación 13, bonificador de ataque +5). El pergamino se desintegra al completar el lanzamiento. Fabricación: 1 día, 15 PO.",
        "page": 227,
    },
    {
        "id": "pergamino-de-conjuro-nivel-1",
        "name_es": "Pergamino de Conjuro (Nivel 1)",
        "name_en": "Spell Scroll (Level 1)",
        "item_type": "Pergamino",
        "rarity": "Común",
        "requires_attunement": False,
        "attunement_req": None,
        "cost_text": "50 PO",
        "summary": "Contiene un conjuro de nivel 1 lanzable sin gastar espacio ni componentes (CD 13, ataque +5).",
        "description": "Lleva escritas las palabras de un conjuro de nivel 1 elegido por su creador. Si el conjuro figura en la lista de tu clase, puedes leer el pergamino y lanzarlo con su tiempo normal sin gastar espacio ni componentes materiales (CD de salvación 13, bonificador de ataque +5). El pergamino se desintegra al completar el lanzamiento. Fabricación: 1 día, 25 PO.",
        "page": 227,
    },
]
