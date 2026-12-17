from __future__ import annotations

from typing import Any

# Catálogo completo de las 75 Dotes del Manual del Jugador D&D 2024 (Cap. 5)
# Categorías: Origen (10), General (43), Estilo de Combate (10), Hazaña Épica (12)

FEATS_DATA: list[dict[str, Any]] = [
    # =========================================================================
    # DOTES DE ORIGEN (10)
    # =========================================================================
    {
        "id": "alerta",
        "name_es": "Alerta",
        "name_en": "Alert",
        "category": "Origen",
        "prerequisite": None,
        "repeatable": False,
        "summary": "Añade tu bonificador de competencia a la iniciativa e intercámbiala con un aliado.",
        "page": 200,
        "benefits": [
            {
                "title": "Competencia en Iniciativa",
                "text": "Cuando lanzas la tirada de Iniciativa, puedes añadir tu Bonificador de Competencia a la tirada.",
            },
            {
                "title": "Intercambio de Iniciativa",
                "text": "Inmediatamente después de lanzar la tirada de Iniciativa, puedes intercambiar tu Iniciativa con la de un aliado dispuesto en el mismo combate. No puedes hacer este intercambio si tú o el aliado tienen la condición de Incapacitado.",
            },
        ],
    },
    {
        "id": "artesano",
        "name_es": "Artesano",
        "name_en": "Crafter",
        "category": "Origen",
        "prerequisite": None,
        "repeatable": False,
        "summary": "Competencia en 3 herramientas de artesano, 20% de descuento y fabricación rápida tras descanso largo.",
        "page": 200,
        "benefits": [
            {
                "title": "Competencia con Herramientas",
                "text": "Obtienes competencia con tres Herramientas de Artesano diferentes de tu elección de la tabla de Fabricación Rápida.",
            },
            {
                "title": "Descuento",
                "text": "Siempre que compres un objeto no mágico, recibes un descuento del 20 por ciento en él.",
            },
            {
                "title": "Fabricación Rápida",
                "text": "Cuando terminas un Descanso Largo, puedes fabricar una pieza de equipo de la tabla de Fabricación Rápida (carpintero, curtidor, albañil, alfarero, herrero, inventor, tejedor o tallador de madera) si tienes competencia con esas herramientas. El objeto dura hasta que termines otro Descanso Largo, momento en el cual se desmorona.",
            },
        ],
    },
    {
        "id": "sanador",
        "name_es": "Sanador",
        "name_en": "Healer",
        "category": "Origen",
        "prerequisite": None,
        "repeatable": False,
        "summary": "Usa un Kit de Sanador para curar con Dados de Golpe y repite resultados de 1 al curar.",
        "page": 201,
        "benefits": [
            {
                "title": "Médico de Batalla",
                "text": "Si tienes un Kit de Sanador, puedes gastar un uso de este y atender a una criatura a 5 pies de ti como una acción de Utilizar. Esa criatura puede gastar uno de sus Dados de Puntos de Golpe, y tú tiras ese dado. La criatura recupera Puntos de Golpe iguales al resultado más tu Bonificador de Competencia.",
            },
            {
                "title": "Repeticiones de Sanación",
                "text": "Siempre que tires un dado para determinar la cantidad de Puntos de Golpe que restauras con un conjuro o con Médico de Batalla, puedes repetir el dado si sale un 1, y debes usar la nueva tirada.",
            },
        ],
    },
    {
        "id": "afortunado",
        "name_es": "Afortunado",
        "name_en": "Lucky",
        "category": "Origen",
        "prerequisite": None,
        "repeatable": False,
        "summary": "Puntos de Suerte iguales a tu bonificador de competencia para darte Ventaja o imponer Desventaja.",
        "page": 201,
        "benefits": [
            {
                "title": "Puntos de Suerte",
                "text": "Tienes una cantidad de Puntos de Suerte igual a tu Bonificador de Competencia y recuperas los puntos gastados cuando terminas un Descanso Largo.",
            },
            {
                "title": "Ventaja",
                "text": "Cuando tiras un d20 para una Prueba de D20, puedes gastar 1 Punto de Suerte para darte Ventaja en la tirada.",
            },
            {
                "title": "Desventaja",
                "text": "Cuando una criatura tira un d20 para una tirada de ataque contra ti, puedes gastar 1 Punto de Suerte para imponer Desventaja en esa tirada.",
            },
        ],
    },
    {
        "id": "iniciado-en-magia",
        "name_es": "Iniciado en Magia",
        "name_en": "Magic Initiate",
        "category": "Origen",
        "prerequisite": None,
        "repeatable": True,
        "summary": "Aprende dos trucos y un conjuro de nivel 1 de la lista de Clérigo, Druida o Mago.",
        "page": 201,
        "benefits": [
            {
                "title": "Dos Trucos",
                "text": "Aprendes dos trucos de tu elección de la lista de conjuros del Clérigo, Druida o Mago. Inteligencia, Sabiduría o Carisma es tu característica de lanzamiento de conjuros para esta dote (elige al seleccionarla).",
            },
            {
                "title": "Conjuro de Nivel 1",
                "text": "Elige un conjuro de nivel 1 de la misma lista. Siempre lo tienes preparado y puedes lanzarlo una vez sin gastar un espacio de conjuro (recuperas este uso tras un Descanso Largo). También puedes lanzarlo usando cualquier espacio de conjuro que tengas.",
            },
            {
                "title": "Cambio de Conjuro",
                "text": "Siempre que ganes un nuevo nivel, puedes reemplazar uno de los conjuros elegidos por otro del mismo nivel de la lista escogida.",
            },
            {
                "title": "Repetible",
                "text": "Puedes tomar esta dote más de una vez, pero debes elegir una lista de conjuros diferente cada vez.",
            },
        ],
    },
    {
        "id": "musico",
        "name_es": "Músico",
        "name_en": "Musician",
        "category": "Origen",
        "prerequisite": None,
        "repeatable": False,
        "summary": "Competencia con 3 instrumentos musicales y otorga Inspiración Heroica tras un descanso.",
        "page": 201,
        "benefits": [
            {
                "title": "Entrenamiento en Instrumentos",
                "text": "Obtienes competencia con tres Instrumentos Musicales de tu elección.",
            },
            {
                "title": "Canción Motivadora",
                "text": "Al finalizar un Descanso Corto o Largo, puedes tocar una canción con un Instrumento Musical con el que tengas competencia para dar Inspiración Heroica a un número de aliados que te escuchen igual a tu Bonificador de Competencia.",
            },
        ],
    },
    {
        "id": "atacante-salvaje",
        "name_es": "Atacante Salvaje",
        "name_en": "Savage Attacker",
        "category": "Origen",
        "prerequisite": None,
        "repeatable": False,
        "summary": "Una vez por turno, tira dos veces los dados de daño de tu arma y elige el mejor resultado.",
        "page": 201,
        "benefits": [
            {
                "title": "Golpe Devastador",
                "text": "Una vez por turno, cuando golpeas a un objetivo con un arma, puedes lanzar los dados de daño del arma dos veces y usar cualquiera de las dos tiradas contra el objetivo.",
            },
        ],
    },
    {
        "id": "experto",
        "name_es": "Hábil",
        "name_en": "Skilled",
        "category": "Origen",
        "prerequisite": None,
        "repeatable": True,
        "summary": "Obtienes competencia en cualquier combinación de tres habilidades o herramientas.",
        "page": 201,
        "benefits": [
            {
                "title": "Competencias",
                "text": "Obtienes competencia en cualquier combinación de tres habilidades o herramientas de tu elección.",
            },
            {
                "title": "Repetible",
                "text": "Puedes tomar esta dote más de una vez.",
            },
        ],
    },
    {
        "id": "luchador-de-taberna",
        "name_es": "Luchador de Taberna",
        "name_en": "Tavern Brawler",
        "category": "Origen",
        "prerequisite": None,
        "repeatable": False,
        "summary": "Golpe desarmado de 1d4 + FUE, repite 1 en daño desarmado, armas improvisadas y empuje.",
        "page": 202,
        "benefits": [
            {
                "title": "Golpe Desarmado Mejorado",
                "text": "Cuando golpeas con tu Golpe Desarmado e infliges daño, puedes causar daño contundente igual a 1d4 más tu modificador de Fuerza en lugar del daño normal.",
            },
            {
                "title": "Repeticiones de Daño",
                "text": "Siempre que tires un dado de daño para tu Golpe Desarmado, puedes repetir el dado si sale un 1, y debes usar la nueva tirada.",
            },
            {
                "title": "Armas Improvisadas",
                "text": "Tienes competencia con armas improvisadas.",
            },
            {
                "title": "Empuje",
                "text": "Una vez por turno, cuando golpeas a una criatura con un Golpe Desarmado como parte de la acción de Ataque en tu turno, puedes hacerle daño y además empujarla 5 pies alejándola de ti.",
            },
        ],
    },
    {
        "id": "robusto",
        "name_es": "Robusto",
        "name_en": "Tough",
        "category": "Origen",
        "prerequisite": None,
        "repeatable": False,
        "summary": "Aumenta tus Puntos de Golpe máximos en 2 por cada nivel de personaje.",
        "page": 202,
        "benefits": [
            {
                "title": "Puntos de Golpe Adicionales",
                "text": "Tu máximo de Puntos de Golpe aumenta en una cantidad igual al doble de tu nivel de personaje cuando obtienes esta dote. Siempre que ganes un nivel después, tu máximo de Puntos de Golpe aumenta en 2 Puntos de Golpe adicionales.",
            },
        ],
    },
    # =========================================================================
    # DOTES GENERALES (43)
    # =========================================================================
    {
        "id": "mejora-de-puntuacion-de-caracteristica",
        "name_es": "Mejora de Puntuación de Característica",
        "name_en": "Ability Score Improvement",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": True,
        "summary": "Aumenta una característica en +2 o dos características en +1 (máximo 20).",
        "page": 202,
        "benefits": [
            {
                "title": "Mejora de Característica",
                "text": "Aumenta una puntuación de característica de tu elección en 2, o aumenta dos puntuaciones de característica de tu elección en 1. Esta dote no puede aumentar una puntuación por encima de 20.",
            },
            {
                "title": "Repetible",
                "text": "Puedes tomar esta dote más de una vez.",
            },
        ],
    },
    {
        "id": "actor",
        "name_es": "Actor",
        "name_en": "Actor",
        "category": "General",
        "prerequisite": "Nivel 4+, Carisma 13+",
        "repeatable": False,
        "summary": "+1 Carisma, Ventaja al suplantar con disfraz e imitación convincente de voces y sonidos.",
        "page": 202,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Carisma en 1, hasta un máximo de 20.",
            },
            {
                "title": "Imitación",
                "text": "Mientras estás disfrazado como una persona real o ficticia, tienes Ventaja en las pruebas de Carisma (Engaño o Interpretación) para convencer a otros de que eres esa persona.",
            },
            {
                "title": "Mimetismo",
                "text": "Puedes imitar los sonidos de otras criaturas, incluido el habla. Una criatura que escuche la imitación debe tener éxito en una prueba de Sabiduría (Perspicacia) (CD 8 más tu modificador de Carisma y Bonificador de Competencia) para notar que es fingido.",
            },
        ],
    },
    {
        "id": "atleta",
        "name_es": "Atleta",
        "name_en": "Athlete",
        "category": "General",
        "prerequisite": "Nivel 4+, Fuerza o Destreza 13+",
        "repeatable": False,
        "summary": "+1 FUE o DES, Velocidad de Escalada, levantarse con 5 pies y saltos con carrera corta.",
        "page": 202,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza o Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Velocidad de Escalada",
                "text": "Obtienes una Velocidad de Escalada igual a tu Velocidad.",
            },
            {
                "title": "Levantarse",
                "text": "Cuando tienes la condición de Derribado, puedes enderezarte usando solo 5 pies de movimiento.",
            },
            {
                "title": "Saltos",
                "text": "Puedes realizar un Salto Largo o Alto en carrera después de moverte solo 5 pies.",
            },
        ],
    },
    {
        "id": "cargador",
        "name_es": "Cargador",
        "name_en": "Charger",
        "category": "General",
        "prerequisite": "Nivel 4+, Fuerza o Destreza 13+",
        "repeatable": False,
        "summary": "+1 FUE o DES, +10 pies al Correr y +1d8 de daño o empuje de 10 pies tras cargar.",
        "page": 202,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza o Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Carrera Mejorada",
                "text": "Cuando tomas la acción de Correr, tu Velocidad aumenta en 10 pies durante esa acción.",
            },
            {
                "title": "Ataque Cargador",
                "text": "Una vez por turno, si te mueves al menos 10 pies en línea recta hacia un objetivo inmediatamente antes de golpearlo con un ataque cuerpo a cuerpo como parte de la acción de Ataque, elige: ganar un bono de 1d8 a la tirada de daño, o empujar al objetivo hasta 10 pies si no es más de un tamaño mayor que tú.",
            },
        ],
    },
    {
        "id": "chef",
        "name_es": "Chef",
        "name_en": "Chef",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": False,
        "summary": "+1 CON o SAB, utensilios de cocina, curación extra en descansos cortos y golosinas con PG temporales.",
        "page": 202,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Constitución o Sabiduría en 1, hasta un máximo de 20.",
            },
            {
                "title": "Utensilios de Cocina",
                "text": "Obtienes competencia con Utensilios de Cocina si aún no la tienes.",
            },
            {
                "title": "Comida Reconfortante",
                "text": "Durante un Descanso Corto, puedes cocinar para un número de criaturas igual a 4 más tu Bonificador de Competencia. Quien coma y gaste Dados de Golpe recupera 1d8 Puntos de Golpe adicionales.",
            },
            {
                "title": "Golosinas Fortalecedoras",
                "text": "Con 1 hora de trabajo o al terminar un Descanso Largo, puedes cocinar una cantidad de golosinas igual a tu Bonificador de Competencia (duran 8 horas). Comer una como Acción Adicional otorga Puntos de Golpe Temporales iguales a tu Bonificador de Competencia.",
            },
        ],
    },
    {
        "id": "experto-en-ballestas",
        "name_es": "Experto en Ballestas",
        "name_en": "Crossbow Expert",
        "category": "General",
        "prerequisite": "Nivel 4+, Destreza 13+",
        "repeatable": False,
        "summary": "+1 DES, ignora Recarga en ballestas, dispara a quemarropa sin desventaja y suma modificador con ballesta ligera.",
        "page": 203,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Ignorar Recarga",
                "text": "Ignoras la propiedad Recarga de la Ballesta Ligera, Ballesta Pesada y Ballesta de Mano. Si sostienes una de ellas, puedes cargarla aunque no tengas una mano libre.",
            },
            {
                "title": "Disparo en Combate Cercano",
                "text": "Estar a 5 pies de un enemigo no impone Desventaja en tus tiradas de ataque con ballestas.",
            },
            {
                "title": "Combate con Dos Armas",
                "text": "Cuando realizas el ataque adicional de la propiedad Ligera con una ballesta, puedes añadir tu modificador de característica al daño de ese ataque si aún no lo añades.",
            },
        ],
    },
    {
        "id": "aplastador",
        "name_es": "Aplastador",
        "name_en": "Crusher",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": False,
        "summary": "+1 FUE o CON, mueve 5 pies al infligir daño contundente y otorga Ventaja tras un crítico.",
        "page": 203,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza o Constitución en 1, hasta un máximo de 20.",
            },
            {
                "title": "Empuje",
                "text": "Una vez por turno, cuando golpeas a una criatura con un ataque que causa daño contundente, puedes moverla 5 pies a un espacio desocupado si el objetivo no es más de un tamaño mayor que tú.",
            },
            {
                "title": "Crítico Mejorado",
                "text": "Cuando logras un Golpe Crítico que inflige daño contundente a una criatura, las tiradas de ataque contra esa criatura tienen Ventaja hasta el inicio de tu siguiente turno.",
            },
        ],
    },
    {
        "id": "duelista-defensivo",
        "name_es": "Duelista Defensivo",
        "name_en": "Defensive Duelist",
        "category": "General",
        "prerequisite": "Nivel 4+, Destreza 13+",
        "repeatable": False,
        "summary": "+1 DES y Reacción para sumar tu bonificador de competencia a tu CA con arma sutil.",
        "page": 203,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Parada",
                "text": "Si sostienes un arma con Sutileza y otra criatura te golpea con un ataque cuerpo a cuerpo, puedes usar tu Reacción para sumar tu Bonificador de Competencia a tu Clase de Armadura contra ataques cuerpo a cuerpo hasta el inicio de tu siguiente turno, haciendo potencialmente que el ataque falle.",
            },
        ],
    },
    {
        "id": "empunador-doble",
        "name_es": "Empuñador Doble",
        "name_en": "Dual Wielder",
        "category": "General",
        "prerequisite": "Nivel 4+, Fuerza o Destreza 13+",
        "repeatable": False,
        "summary": "+1 FUE o DES, ataque adicional con arma cuerpo a cuerpo no a dos manos y desenfunde doble.",
        "page": 203,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza o Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Empuñadura Doble Mejorada",
                "text": "Cuando tomas la acción de Ataque en tu turno y atacas con un arma Ligera, puedes realizar un ataque adicional como Acción Adicional más tarde en el mismo turno con un arma diferente cuerpo a cuerpo que no tenga la propiedad Dos Manos (sin añadir modificador positivo al daño).",
            },
            {
                "title": "Desenfunde Rápido",
                "text": "Puedes sacar o guardar dos armas que no tengan la propiedad Dos Manos cuando normalmente solo podrías sacar o guardar una.",
            },
        ],
    },
    {
        "id": "duradero",
        "name_es": "Duradero",
        "name_en": "Durable",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": False,
        "summary": "+1 CON, Ventaja en salvaciones contra muerte y curación rápida como Acción Adicional.",
        "page": 203,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Constitución en 1, hasta un máximo de 20.",
            },
            {
                "title": "Desafiar a la Muerte",
                "text": "Tienes Ventaja en las Tiradas de Salvación contra la Muerte.",
            },
            {
                "title": "Recuperación Rápida",
                "text": "Como Acción Adicional, puedes gastar uno de tus Dados de Puntos de Golpe, lanzar el dado y recuperar una cantidad de Puntos de Golpe igual a la tirada.",
            },
        ],
    },
    {
        "id": "adepto-elemental",
        "name_es": "Adepto Elemental",
        "name_en": "Elemental Adept",
        "category": "General",
        "prerequisite": "Nivel 4+, Lanzamiento de Conjuros o Magia de Pacto",
        "repeatable": True,
        "summary": "+1 INT/SAB/CAR, tus conjuros de un elemento ignoran Resistencia y tratan 1 como 2.",
        "page": 203,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Inteligencia, Sabiduría o Carisma en 1, hasta un máximo de 20.",
            },
            {
                "title": "Maestría Energética",
                "text": "Elige un tipo de daño: Ácido, Frío, Fuego, Relámpago o Trueno. Los conjuros que lanzas ignoran la Resistencia a ese daño y puedes tratar cualquier 1 en un dado de daño de ese tipo como un 2.",
            },
            {
                "title": "Repetible",
                "text": "Puedes tomar esta dote más de una vez, eligiendo un tipo de daño distinto cada vez.",
            },
        ],
    },
    {
        "id": "tocado-por-los-fey",
        "name_es": "Tocado por los Fey",
        "name_en": "Fey-Touched",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": False,
        "summary": "+1 INT/SAB/CAR y aprendes Paso Brumoso más un conjuro de nivel 1 de Adivinación o Encantamiento.",
        "page": 204,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Inteligencia, Sabiduría o Carisma en 1, hasta un máximo de 20.",
            },
            {
                "title": "Magia Feérica",
                "text": "Elige un conjuro de nivel 1 de Adivinación o Encantamiento. Siempre tienes preparados ese conjuro y Paso Brumoso, y puedes lanzar cada uno una vez sin gastar espacio de conjuro por Descanso Largo (o usando tus espacios de conjuro). La característica de lanzamiento es la aumentada con esta dote.",
            },
        ],
    },
    {
        "id": "agarrador",
        "name_es": "Agarrador",
        "name_en": "Grappler",
        "category": "General",
        "prerequisite": "Nivel 4+, Fuerza o Destreza 13+",
        "repeatable": False,
        "summary": "+1 FUE o DES, golpea y agarra a la vez, Ventaja contra presas y movimiento completo al arrastrar.",
        "page": 204,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza o Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Golpe y Agarre",
                "text": "Una vez por turno, cuando golpeas a una criatura con un Golpe Desarmado como parte de la acción de Ataque, puedes aplicar tanto la opción de Daño como la de Agarre.",
            },
            {
                "title": "Ventaja en Ataque",
                "text": "Tienes Ventaja en las tiradas de ataque contra una criatura a la que tengas Agarrada.",
            },
            {
                "title": "Luchador Rápido",
                "text": "Tu Velocidad no se reduce a la mitad cuando mueves a una criatura que tienes Agarrada si es de tu tamaño o más pequeña.",
            },
        ],
    },
    {
        "id": "maestro-de-armas-grandes",
        "name_es": "Maestro de Armas Grandes",
        "name_en": "Great Weapon Master",
        "category": "General",
        "prerequisite": "Nivel 4+, Fuerza 13+",
        "repeatable": False,
        "summary": "+1 FUE, añade tu bonificador de competencia al daño de armas Pesadas y ataque extra al rematar o hacer crítico.",
        "page": 204,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Maestría en Armas Pesadas",
                "text": "Cuando golpeas a una criatura con un arma Pesada como parte de la acción de Ataque en tu turno, infliges daño extra igual a tu Bonificador de Competencia.",
            },
            {
                "title": "Tajo Adicional",
                "text": "Inmediatamente después de lograr un Golpe Crítico con un arma cuerpo a cuerpo o reducir a una criatura a 0 Puntos de Golpe con ella, puedes realizar un ataque con la misma arma como Acción Adicional.",
            },
        ],
    },
    {
        "id": "armado-pesado",
        "name_es": "Armado Pesado",
        "name_en": "Heavily Armored",
        "category": "General",
        "prerequisite": "Nivel 4+, Entrenamiento en Armadura Media",
        "repeatable": False,
        "summary": "+1 CON o FUE y entrenamiento con armaduras pesadas.",
        "page": 204,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Constitución o Fuerza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Entrenamiento en Armadura",
                "text": "Obtienes entrenamiento con armaduras pesadas.",
            },
        ],
    },
    {
        "id": "maestro-en-armadura-pesada",
        "name_es": "Maestro en Armadura Pesada",
        "name_en": "Heavy Armor Master",
        "category": "General",
        "prerequisite": "Nivel 4+, Entrenamiento en Armadura Pesada",
        "repeatable": False,
        "summary": "+1 CON o FUE y reduce el daño físico recibido en armadura pesada según tu bonificador de competencia.",
        "page": 204,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Constitución o Fuerza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Reducción de Daño",
                "text": "Cuando recibes un ataque mientras llevas armadura pesada, cualquier daño contundente, perforante o cortante que cause ese ataque se reduce en una cantidad igual a tu Bonificador de Competencia.",
            },
        ],
    },
    {
        "id": "lider-inspirador",
        "name_es": "Líder Inspirador",
        "name_en": "Inspiring Leader",
        "category": "General",
        "prerequisite": "Nivel 4+, Sabiduría o Carisma 13+",
        "repeatable": False,
        "summary": "+1 SAB o CAR y otorga Puntos de Golpe Temporales hasta a 6 aliados tras un descanso.",
        "page": 204,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Sabiduría o Carisma en 1, hasta un máximo de 20.",
            },
            {
                "title": "Actuación Motivadora",
                "text": "Cuando terminas un Descanso Corto o Largo, puedes realizar una actuación inspiradora. Elige hasta seis aliados (puedes incluirte) a 30 pies; cada uno gana Puntos de Golpe Temporales iguales a tu nivel de personaje más el modificador de la característica aumentada.",
            },
        ],
    },
    {
        "id": "mente-aguda",
        "name_es": "Mente Aguda",
        "name_en": "Keen Mind",
        "category": "General",
        "prerequisite": "Nivel 4+, Inteligencia 13+",
        "repeatable": False,
        "summary": "+1 INT, competencia o pericia en una habilidad de saber y acción de Estudiar como Acción Adicional.",
        "page": 200,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Inteligencia en 1, hasta un máximo de 20.",
            },
            {
                "title": "Conocimiento",
                "text": "Elige una de estas habilidades: Arcano, Historia, Investigación, Naturaleza o Religión. Si no tienes competencia en ella, la obtienes; si ya la tienes, obtienes Pericia en ella.",
            },
            {
                "title": "Estudio Rápido",
                "text": "Puedes realizar la acción de Estudiar como una Acción Adicional.",
            },
        ],
    },
    {
        "id": "armado-ligero",
        "name_es": "Armado Ligero",
        "name_en": "Lightly Armored",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": False,
        "summary": "+1 FUE o DES y entrenamiento con armaduras ligeras y escudos.",
        "page": 200,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza o Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Entrenamiento en Armadura",
                "text": "Obtienes entrenamiento con armaduras ligeras y escudos.",
            },
        ],
    },
    {
        "id": "cazador-de-magos",
        "name_es": "Cazador de Magos",
        "name_en": "Mage Slayer",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": False,
        "summary": "+1 FUE o DES, impone Desventaja al romper Concentración y éxito automático en salvación mental por descanso.",
        "page": 200,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza o Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Romper Concentración",
                "text": "Cuando infliges daño a una criatura que está manteniendo Concentración, esa criatura tiene Desventaja en la tirada de salvación que hace para mantenerla.",
            },
            {
                "title": "Mente Protegida",
                "text": "Si fallas una tirada de salvación de Inteligencia, Sabiduría o Carisma, puedes elegir tener éxito en su lugar. Una vez usado este beneficio, debes terminar un Descanso Corto o Largo para volver a usarlo.",
            },
        ],
    },
    {
        "id": "entrenamiento-en-armas-marciales",
        "name_es": "Entrenamiento en Armas Marciales",
        "name_en": "Martial Weapon Training",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": False,
        "summary": "+1 FUE o DES y competencia con todas las armas marciales.",
        "page": 200,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza o Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Competencia con Armas",
                "text": "Obtienes competencia con armas marciales.",
            },
        ],
    },
    {
        "id": "maestro-en-armadura-media",
        "name_es": "Maestro en Armadura Media",
        "name_en": "Medium Armor Master",
        "category": "General",
        "prerequisite": "Nivel 4+, Entrenamiento en Armadura Media",
        "repeatable": False,
        "summary": "+1 FUE o DES y suma hasta +3 de Destreza a tu CA con armadura media.",
        "page": 200,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza o Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Portador Diestro",
                "text": "Mientras llevas armadura media, puedes añadir 3 en lugar de 2 a tu Clase de Armadura si tienes una puntuación de Destreza de 16 o superior.",
            },
        ],
    },
    {
        "id": "armado-moderado",
        "name_es": "Armado Moderado",
        "name_en": "Moderately Armored",
        "category": "General",
        "prerequisite": "Nivel 4+, Entrenamiento en Armadura Ligera",
        "repeatable": False,
        "summary": "+1 FUE o DES y entrenamiento con armaduras medias.",
        "page": 200,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza o Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Entrenamiento en Armadura",
                "text": "Obtienes entrenamiento con armaduras medias.",
            },
        ],
    },
    {
        "id": "combatiente-montado",
        "name_es": "Combatiente Montado",
        "name_en": "Mounted Combatant",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": False,
        "summary": "+1 FUE/DES/SAB, Ventaja cuerpo a cuerpo desde montura y protección defensiva para tu montura.",
        "page": 200,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza, Destreza o Sabiduría en 1, hasta un máximo de 20.",
            },
            {
                "title": "Golpe Montado",
                "text": "Mientras vas montado, tienes Ventaja en tiradas de ataque cuerpo a cuerpo contra cualquier criatura desmontada dentro de 5 pies de tu montura que sea al menos un tamaño menor que ella.",
            },
            {
                "title": "Esquivar de un Salto",
                "text": "Si tu montura sufre un efecto que permite tirada de salvación de Destreza para mitad de daño, no recibe daño si tiene éxito y solo la mitad si falla.",
            },
            {
                "title": "Desviar Ataque",
                "text": "Mientras vas montado, puedes forzar que un ataque dirigido a tu montura te apunte a ti en su lugar.",
            },
        ],
    },
    {
        "id": "observador",
        "name_es": "Observador",
        "name_en": "Observant",
        "category": "General",
        "prerequisite": "Nivel 4+, Inteligencia o Sabiduría 13+",
        "repeatable": False,
        "summary": "+1 INT o SAB, competencia/pericia en Perspicacia, Investigación o Percepción y Buscar como Acción Adicional.",
        "page": 200,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Inteligencia o Sabiduría en 1, hasta un máximo de 20.",
            },
            {
                "title": "Observador Agudo",
                "text": "Elige Perspicacia, Investigación o Percepción. Si no tienes competencia en ella, la obtienes; si ya la tienes, obtienes Pericia en ella.",
            },
            {
                "title": "Búsqueda Rápida",
                "text": "Puedes realizar la acción de Buscar como una Acción Adicional.",
            },
        ],
    },
    {
        "id": "perforador",
        "name_es": "Perforador",
        "name_en": "Piercer",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": False,
        "summary": "+1 FUE o DES, repite un dado de daño perforante por turno y añade un dado extra en críticos.",
        "page": 205,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza o Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Perforación",
                "text": "Una vez por turno, cuando golpeas a una criatura con un ataque que causa daño perforante, puedes volver a tirar uno de los dados de daño del ataque y debes usar la nueva tirada.",
            },
            {
                "title": "Crítico Mejorado",
                "text": "Cuando logras un Golpe Crítico que causa daño perforante a una criatura, puedes lanzar un dado de daño adicional al determinar el daño perforante extra.",
            },
        ],
    },
    {
        "id": "envenenador",
        "name_es": "Envenenador",
        "name_en": "Poisoner",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": False,
        "summary": "+1 DES o INT, tu veneno ignora Resistencia y preparas dosis potentes con el Kit de Envenenador.",
        "page": 205,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Destreza o Inteligencia en 1, hasta un máximo de 20.",
            },
            {
                "title": "Veneno Potente",
                "text": "Cuando haces una tirada de daño por veneno, esta ignora la Resistencia al daño por veneno.",
            },
            {
                "title": "Preparar Veneno",
                "text": "Obtienes competencia con el Kit de Envenenador. Con 1 hora de trabajo y 50 PO de materiales, preparas dosis iguales a tu Bonificador de Competencia. Aplicar veneno como Acción Adicional otorga +2d8 de daño por veneno y condición Envenenado hasta el final de tu próximo turno si el objetivo falla salvación de Constitución (CD 8 + mod. característica aumentada + competencia).",
            },
        ],
    },
    {
        "id": "maestro-en-armas-de-asta",
        "name_es": "Maestro de Armas de Asta",
        "name_en": "Polearm Master",
        "category": "General",
        "prerequisite": "Nivel 4+, Fuerza o Destreza 13+",
        "repeatable": False,
        "summary": "+1 FUE o DES, ataque adicional de 1d4 con el asta y Reacción cuando un enemigo entra en tu alcance.",
        "page": 205,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza o Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Golpe con Asta",
                "text": "Inmediatamente después de atacar con un bastón, una lanza o un arma Pesada con Alcance mediante la acción de Ataque, puedes usar una Acción Adicional para atacar cuerpo a cuerpo con el extremo opuesto (1d4 daño contundente).",
            },
            {
                "title": "Golpe Reactivo",
                "text": "Mientras sostienes un bastón, una lanza o un arma Pesada con Alcance, puedes usar una Reacción para realizar un ataque cuerpo a cuerpo contra una criatura que entre en el alcance de esa arma.",
            },
        ],
    },
    {
        "id": "resiliente",
        "name_es": "Resiliente",
        "name_en": "Resilient",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": False,
        "summary": "+1 a una característica elegida y competencia en sus tiradas de salvación.",
        "page": 205,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Elige una característica en la que no tengas competencia en tiradas de salvación y auméntala en 1, hasta un máximo de 20.",
            },
            {
                "title": "Competencia en Tiradas de Salvación",
                "text": "Obtienes competencia en tiradas de salvación con la característica elegida.",
            },
        ],
    },
    {
        "id": "lanzador-de-rituales",
        "name_es": "Lanzador de Rituales",
        "name_en": "Ritual Caster",
        "category": "General",
        "prerequisite": "Nivel 4+, Inteligencia, Sabiduría o Carisma 13+",
        "repeatable": False,
        "summary": "+1 INT/SAB/CAR, prepara conjuros de nivel 1 con etiqueta Ritual y lanza uno en tiempo regular por descanso largo.",
        "page": 205,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Inteligencia, Sabiduría o Carisma en 1, hasta un máximo de 20.",
            },
            {
                "title": "Conjuros Rituales",
                "text": "Elige una cantidad de conjuros de nivel 1 con la etiqueta Ritual igual a tu Bonificador de Competencia; siempre los tienes preparados (añades uno más cuando aumenta tu bonificador). La característica de lanzamiento es la aumentada por esta dote.",
            },
            {
                "title": "Ritual Rápido",
                "text": "Una vez por Descanso Largo, puedes lanzar un conjuro Ritual que tengas preparado usando su tiempo de lanzamiento regular en lugar del tiempo extendido de Ritual, sin gastar espacio de conjuro.",
            },
        ],
    },
    {
        "id": "centinela",
        "name_es": "Centinela",
        "name_en": "Sentinel",
        "category": "General",
        "prerequisite": "Nivel 4+, Fuerza o Destreza 13+",
        "repeatable": False,
        "summary": "+1 FUE o DES, Ataque de Oportunidad contra Desenganchar o ataques a aliados, y reduce velocidad a 0.",
        "page": 206,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza o Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Guardián",
                "text": "Inmediatamente después de que una criatura a 5 pies de ti tome la acción de Desenganchar o golpee a un objetivo diferente a ti con un ataque, puedes realizar un Ataque de Oportunidad contra ella.",
            },
            {
                "title": "Detención",
                "text": "Cuando golpeas a una criatura con un Ataque de Oportunidad, su Velocidad se convierte en 0 durante el resto del turno actual.",
            },
        ],
    },
    {
        "id": "tocado-por-las-sombras",
        "name_es": "Tocado por las Sombras",
        "name_en": "Shadow-Touched",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": False,
        "summary": "+1 INT/SAB/CAR y aprendes Invisibilidad más un conjuro de nivel 1 de Ilusión o Nigromancia.",
        "page": 206,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Inteligencia, Sabiduría o Carisma en 1, hasta un máximo de 20.",
            },
            {
                "title": "Magia de Sombras",
                "text": "Elige un conjuro de nivel 1 de Ilusión o Nigromancia. Siempre tienes preparados ese conjuro e Invisibilidad, y puedes lanzar cada uno una vez sin gastar espacio de conjuro por Descanso Largo (o usando tus espacios de conjuro). La característica de lanzamiento es la aumentada con esta dote.",
            },
        ],
    },
    {
        "id": "tirador-experto",
        "name_es": "Tirador Experto",
        "name_en": "Sharpshooter",
        "category": "General",
        "prerequisite": "Nivel 4+, Destreza 13+",
        "repeatable": False,
        "summary": "+1 DES, ignora Cobertura Media/Tres Cuartos y elimina desventaja a quemarropa y larga distancia.",
        "page": 206,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Ignorar Cobertura",
                "text": "Tus ataques a distancia con armas ignoran Cobertura Media y Cobertura Tres Cuartos.",
            },
            {
                "title": "Disparo en Combate Cercano",
                "text": "Estar a 5 pies de un enemigo no impone Desventaja en tus tiradas de ataque con armas a distancia.",
            },
            {
                "title": "Disparos a Larga Distancia",
                "text": "Atacar a larga distancia no impone Desventaja en tus tiradas de ataque con armas a distancia.",
            },
        ],
    },
    {
        "id": "maestro-de-escudo",
        "name_es": "Maestro de Escudo",
        "name_en": "Shield Master",
        "category": "General",
        "prerequisite": "Nivel 4+, Entrenamiento con Escudo",
        "repeatable": False,
        "summary": "+1 FUE, empuja o derriba con tu Escudo al atacar y evita daño en salvaciones de Destreza exitosas.",
        "page": 206,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Golpe con Escudo",
                "text": "Una vez por turno, si aciertas un ataque cuerpo a cuerpo a 5 pies como parte de la acción de Ataque y llevas Escudo, puedes forzar una tirada de salvación de Fuerza (CD 8 + mod. Fuerza + competencia) para empujar al objetivo 5 pies o derribarlo.",
            },
            {
                "title": "Interposición con el Escudo",
                "text": "Si sufres un efecto con tirada de salvación de Destreza para mitad de daño y tienes éxito mientras sostienes un Escudo, puedes usar tu Reacción para no recibir daño.",
            },
        ],
    },
    {
        "id": "experto-en-habilidades",
        "name_es": "Experto en Habilidades",
        "name_en": "Skill Expert",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": False,
        "summary": "+1 a una característica, competencia en una habilidad y Pericia en otra.",
        "page": 206,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta una puntuación de característica de tu elección en 1, hasta un máximo de 20.",
            },
            {
                "title": "Competencia en Habilidades",
                "text": "Obtienes competencia en una habilidad de tu elección.",
            },
            {
                "title": "Pericia",
                "text": "Elige una habilidad en la que tengas competencia pero no Pericia; obtienes Pericia en esa habilidad.",
            },
        ],
    },
    {
        "id": "escurridizo",
        "name_es": "Escurridizo",
        "name_en": "Skulker",
        "category": "General",
        "prerequisite": "Nivel 4+, Destreza 13+",
        "repeatable": False,
        "summary": "+1 DES, Visión Ciega de 10 pies, Ventaja en Sigilo en combate y fallar ataques no delata tu posición.",
        "page": 207,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Visión Ciega",
                "text": "Tienes Visión Ciega con un alcance de 10 pies.",
            },
            {
                "title": "Niebla de Guerra",
                "text": "Tienes Ventaja en cualquier prueba de Destreza (Sigilo) que hagas como parte de la acción de Esconderse durante el combate.",
            },
            {
                "title": "Francotirador",
                "text": "Si haces una tirada de ataque mientras estás escondido y fallas, la tirada de ataque no revela tu ubicación.",
            },
        ],
    },
    {
        "id": "cortador",
        "name_es": "Cortador",
        "name_en": "Slasher",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": False,
        "summary": "+1 FUE o DES, reduce velocidad enemiga en 10 pies con daño cortante y Desventaja tras crítico.",
        "page": 207,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza o Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Desgarro",
                "text": "Una vez por turno, cuando golpeas a una criatura con un ataque que inflige daño cortante, puedes reducir su Velocidad en 10 pies hasta el inicio de tu siguiente turno.",
            },
            {
                "title": "Crítico Mejorado",
                "text": "Cuando logras un Golpe Crítico que inflige daño cortante a una criatura, esta tiene Desventaja en sus tiradas de ataque hasta el inicio de tu siguiente turno.",
            },
        ],
    },
    {
        "id": "veloz",
        "name_es": "Veloz",
        "name_en": "Speedy",
        "category": "General",
        "prerequisite": "Nivel 4+, Destreza o Constitución 13+",
        "repeatable": False,
        "summary": "+1 DES o CON, +10 pies de velocidad, ignora terreno difícil al Correr y Desventaja en ataques de oportunidad.",
        "page": 207,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Destreza o Constitución en 1, hasta un máximo de 20.",
            },
            {
                "title": "Incremento de Velocidad",
                "text": "Tu Velocidad aumenta en 10 pies.",
            },
            {
                "title": "Carrera por Terreno Difícil",
                "text": "Cuando tomas la acción de Correr en tu turno, el Terreno Difícil no te cuesta movimiento adicional durante el resto del turno.",
            },
            {
                "title": "Movimiento Ágil",
                "text": "Los Ataques de Oportunidad tienen Desventaja contra ti.",
            },
        ],
    },
    {
        "id": "tirador-de-conjuros",
        "name_es": "Tirador de Conjuros",
        "name_en": "Spell Sniper",
        "category": "General",
        "prerequisite": "Nivel 4+, Lanzamiento de Conjuros o Magia de Pacto",
        "repeatable": False,
        "summary": "+1 INT/SAB/CAR, ataques de conjuro ignoran cobertura, sin desventaja a 5 pies y +60 pies de alcance.",
        "page": 207,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Inteligencia, Sabiduría o Carisma en 1, hasta un máximo de 20.",
            },
            {
                "title": "Ignorar Cobertura",
                "text": "Tus tiradas de ataque para conjuros ignoran Cobertura Media y Cobertura Tres Cuartos.",
            },
            {
                "title": "Lanzamiento en Combate Cercano",
                "text": "Estar a 5 pies de un enemigo no impone Desventaja en tus tiradas de ataque con conjuros.",
            },
            {
                "title": "Aumento del Alcance",
                "text": "Cuando lanzas un conjuro con alcance de al menos 10 pies que requiere una tirada de ataque, puedes aumentar su alcance en 60 pies.",
            },
        ],
    },
    {
        "id": "telequinetico",
        "name_es": "Telequinético",
        "name_en": "Telekinetic",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": False,
        "summary": "+1 INT/SAB/CAR, Mano de Mago invisible mejorada y empuje telequinético de 5 pies como Acción Adicional.",
        "page": 207,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Inteligencia, Sabiduría o Carisma en 1, hasta un máximo de 20.",
            },
            {
                "title": "Telequinesis Menor",
                "text": "Aprendes el truco Mano de Mago (Mage Hand). Puedes lanzarlo sin componentes Verbales ni Somáticos, hacer la mano Invisible y aumentar su alcance en 30 pies.",
            },
            {
                "title": "Empuje Telequinético",
                "text": "Como Acción Adicional, intentas empujar o acercar 5 pies a una criatura visible a 30 pies; el objetivo debe superar una tirada de salvación de Fuerza (CD 8 + mod. característica aumentada + competencia) salvo que decida fallarla.",
            },
        ],
    },
    {
        "id": "telepatico",
        "name_es": "Telepático",
        "name_en": "Telepathic",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": False,
        "summary": "+1 INT/SAB/CAR, telepatía a 60 pies y Detectar Pensamientos sin espacio una vez al día.",
        "page": 207,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Inteligencia, Sabiduría o Carisma en 1, hasta un máximo de 20.",
            },
            {
                "title": "Expresión Telepática",
                "text": "Puedes hablar telepáticamente con cualquier criatura que puedas ver dentro de 60 pies en un idioma que conozcas.",
            },
            {
                "title": "Detectar Pensamientos",
                "text": "Siempre tienes preparado Detectar Pensamientos y puedes lanzarlo sin espacio ni componentes una vez por Descanso Largo (o usando tus espacios de conjuro).",
            },
        ],
    },
    {
        "id": "conjurador-de-guerra",
        "name_es": "Conjurador de Guerra",
        "name_en": "War Caster",
        "category": "General",
        "prerequisite": "Nivel 4+, Lanzamiento de Conjuros o Magia de Pacto",
        "repeatable": False,
        "summary": "+1 INT/SAB/CAR, Ventaja en Concentración, lanza conjuro como Reacción y somáticos con armas/escudo.",
        "page": 208,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Inteligencia, Sabiduría o Carisma en 1, hasta un máximo de 20.",
            },
            {
                "title": "Concentración",
                "text": "Tienes Ventaja en las tiradas de salvación de Constitución que hagas para mantener la Concentración.",
            },
            {
                "title": "Conjuro Reactivo",
                "text": "Cuando una criatura provoca un Ataque de Oportunidad al salir de tu alcance, puedes usar tu Reacción para lanzarle un conjuro con tiempo de lanzamiento de 1 acción que solo la tenga a ella como objetivo.",
            },
            {
                "title": "Componentes Somáticos",
                "text": "Puedes realizar componentes Somáticos de conjuros incluso sosteniendo armas o un Escudo en una o ambas manos.",
            },
        ],
    },
    {
        "id": "maestro-de-armas",
        "name_es": "Maestro de Armas",
        "name_en": "Weapon Master",
        "category": "General",
        "prerequisite": "Nivel 4+",
        "repeatable": False,
        "summary": "+1 FUE o DES y desbloquea la propiedad de Maestría de un arma Simple o Marcial.",
        "page": 208,
        "benefits": [
            {
                "title": "Aumento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza o Destreza en 1, hasta un máximo de 20.",
            },
            {
                "title": "Propiedad de Maestría",
                "text": "Tu entrenamiento te permite usar la propiedad de Maestría de un tipo de arma Simple o Marcial con la que tengas competencia. Al terminar un Descanso Largo, puedes cambiar el tipo de arma por otro elegible.",
            },
        ],
    },
    # =========================================================================
    # DOTES DE ESTILO DE COMBATE (10)
    # =========================================================================
    {
        "id": "arqueria",
        "name_es": "Arquería",
        "name_en": "Archery",
        "category": "Estilo de Combate",
        "prerequisite": "Rasgo Estilo de Combate",
        "repeatable": False,
        "summary": "Bono de +2 a las tiradas de ataque con armas a distancia.",
        "page": 208,
        "benefits": [
            {
                "title": "Precisión a Distancia",
                "text": "Obtienes un bono de +2 a las tiradas de ataque que realices con armas a distancia.",
            },
        ],
    },
    {
        "id": "combate-a-ciegas",
        "name_es": "Combate a Ciegas",
        "name_en": "Blind Fighting",
        "category": "Estilo de Combate",
        "prerequisite": "Rasgo Estilo de Combate",
        "repeatable": False,
        "summary": "Tienes Visión Ciega con un alcance de 10 pies.",
        "page": 208,
        "benefits": [
            {
                "title": "Visión Ciega",
                "text": "Tienes Visión Ciega con un alcance de 10 pies.",
            },
        ],
    },
    {
        "id": "defensa",
        "name_es": "Defensa",
        "name_en": "Defense",
        "category": "Estilo de Combate",
        "prerequisite": "Rasgo Estilo de Combate",
        "repeatable": False,
        "summary": "+1 a la Clase de Armadura mientras llevas armadura Ligera, Media o Pesada.",
        "page": 208,
        "benefits": [
            {
                "title": "Guardia Blindada",
                "text": "Mientras llevas armadura Ligera, Media o Pesada, obtienes un bono de +1 a la Clase de Armadura.",
            },
        ],
    },
    {
        "id": "duelo",
        "name_es": "Duelo",
        "name_en": "Dueling",
        "category": "Estilo de Combate",
        "prerequisite": "Rasgo Estilo de Combate",
        "repeatable": False,
        "summary": "+2 al daño con un arma cuerpo a cuerpo empuñada en una sola mano sin otras armas.",
        "page": 208,
        "benefits": [
            {
                "title": "Estocada Precisa",
                "text": "Cuando sostienes un arma cuerpo a cuerpo en una mano y no empuñas otras armas, obtienes un bono de +2 a las tiradas de daño con esa arma.",
            },
        ],
    },
    {
        "id": "combate-con-armas-grandes",
        "name_es": "Combate con Armas Grandes",
        "name_en": "Great Weapon Fighting",
        "category": "Estilo de Combate",
        "prerequisite": "Rasgo Estilo de Combate",
        "repeatable": False,
        "summary": "Trata cualquier 1 o 2 en los dados de daño como un 3 con armas a dos manos o versátiles.",
        "page": 208,
        "benefits": [
            {
                "title": "Golpe Firme",
                "text": "Cuando lanzas el daño de un ataque con un arma cuerpo a cuerpo sostenida con dos manos (con propiedad Dos Manos o Versátil), puedes tratar cualquier 1 o 2 en un dado de daño como un 3.",
            },
        ],
    },
    {
        "id": "intercepcion",
        "name_es": "Intercepción",
        "name_en": "Interception",
        "category": "Estilo de Combate",
        "prerequisite": "Rasgo Estilo de Combate",
        "repeatable": False,
        "summary": "Reacción para reducir en 1d10 + competencia el daño recibido por un aliado a 5 pies.",
        "page": 208,
        "benefits": [
            {
                "title": "Desviar Golpe",
                "text": "Cuando una criatura que puedes ver golpea a otra criatura dentro de 5 pies de ti con una tirada de ataque, puedes usar tu Reacción para reducir el daño infligido en 1d10 más tu Bonificador de Competencia (requiere Escudo o arma Simple/Marcial).",
            },
        ],
    },
    {
        "id": "proteccion",
        "name_es": "Protección",
        "name_en": "Protection",
        "category": "Estilo de Combate",
        "prerequisite": "Rasgo Estilo de Combate",
        "repeatable": False,
        "summary": "Reacción con Escudo para imponer Desventaja a los ataques contra un aliado a 5 pies.",
        "page": 208,
        "benefits": [
            {
                "title": "Muro de Escudo",
                "text": "Cuando una criatura que puedes ver ataca a un objetivo distinto a ti a 5 pies, puedes usar tu Reacción para interponer tu Escudo e imponer Desventaja en esa tirada de ataque y en todas las demás contra ese objetivo hasta el inicio de tu siguiente turno mientras permanezcas a 5 pies.",
            },
        ],
    },
    {
        "id": "combate-con-armas-arrojadizas",
        "name_es": "Combate con Armas Arrojadizas",
        "name_en": "Thrown Weapon Fighting",
        "category": "Estilo de Combate",
        "prerequisite": "Rasgo Estilo de Combate",
        "repeatable": False,
        "summary": "+2 a las tiradas de daño al acertar ataques a distancia con armas Arrojadizas.",
        "page": 209,
        "benefits": [
            {
                "title": "Lanzamiento Letal",
                "text": "Cuando aciertas con una tirada de ataque a distancia usando un arma con la propiedad Arrojadiza, obtienes un bono de +2 a la tirada de daño.",
            },
        ],
    },
    {
        "id": "combate-con-dos-armas",
        "name_es": "Combate con Dos Armas",
        "name_en": "Two-Weapon Fighting",
        "category": "Estilo de Combate",
        "prerequisite": "Rasgo Estilo de Combate",
        "repeatable": False,
        "summary": "Añade tu modificador de característica al daño del ataque adicional de la propiedad Ligera.",
        "page": 209,
        "benefits": [
            {
                "title": "Ofensiva Coordinada",
                "text": "Cuando realizas un ataque adicional como resultado de usar un arma con la propiedad Ligera, puedes agregar tu modificador de característica al daño de ese ataque si aún no lo agregas.",
            },
        ],
    },
    {
        "id": "combate-desarmado",
        "name_es": "Combate Desarmado",
        "name_en": "Unarmed Fighting",
        "category": "Estilo de Combate",
        "prerequisite": "Rasgo Estilo de Combate",
        "repeatable": False,
        "summary": "Golpe desarmado de 1d6 (o 1d8 con ambas manos libres) y 1d4 automático a enemigos agarrados.",
        "page": 209,
        "benefits": [
            {
                "title": "Puños Letales",
                "text": "Cuando aciertas con tu Golpe Desarmado, puedes causar daño contundente igual a 1d6 más tu modificador de Fuerza (o 1d8 si no sostienes armas ni Escudo). Además, al inicio de cada uno de tus turnos, puedes infligir 1d4 de daño contundente a una criatura que tengas Agarrada.",
            },
        ],
    },
    # =========================================================================
    # DOTES DE HAZAÑA ÉPICA (12)
    # =========================================================================
    {
        "id": "don-de-destreza-en-combate",
        "name_es": "Don de Maestría en Combate",
        "name_en": "Boon of Combat Prowess",
        "category": "Hazaña Épica",
        "prerequisite": "Nivel 19+",
        "repeatable": False,
        "summary": "+1 a una característica (máx. 30) y convierte un ataque fallido en acierto una vez por turno.",
        "page": 209,
        "benefits": [
            {
                "title": "Incremento de Puntuación de Característica",
                "text": "Aumenta una puntuación de característica de tu elección en 1, hasta un máximo de 30.",
            },
            {
                "title": "Precisión Sin Igual",
                "text": "Cuando fallas una tirada de ataque, puedes acertar en su lugar. Una vez usado este beneficio, no podrás usarlo nuevamente hasta el comienzo de tu siguiente turno.",
            },
        ],
    },
    {
        "id": "don-del-viaje-dimensional",
        "name_es": "Don del Viaje Dimensional",
        "name_en": "Boon of Dimensional Travel",
        "category": "Hazaña Épica",
        "prerequisite": "Nivel 19+",
        "repeatable": False,
        "summary": "+1 a una característica (máx. 30) y teletransporte de 30 pies tras atacar o usar Magia.",
        "page": 209,
        "benefits": [
            {
                "title": "Incremento de Puntuación de Característica",
                "text": "Aumenta una puntuación de característica de tu elección en 1, hasta un máximo de 30.",
            },
            {
                "title": "Pasos de Parpadeo",
                "text": "Inmediatamente después de tomar la acción de Ataque o la acción de Magia, puedes teletransportarte hasta 30 pies a un espacio desocupado que puedas ver.",
            },
        ],
    },
    {
        "id": "don-de-resistencia-energetica",
        "name_es": "Don de Resistencia a la Energía",
        "name_en": "Boon of Energy Resistance",
        "category": "Hazaña Épica",
        "prerequisite": "Nivel 19+",
        "repeatable": False,
        "summary": "+1 a una característica (máx. 30), Resistencia a dos energías y redirige 2d12 + CON como Reacción.",
        "page": 209,
        "benefits": [
            {
                "title": "Incremento de Puntuación de Característica",
                "text": "Aumenta una puntuación de característica de tu elección en 1, hasta un máximo de 30.",
            },
            {
                "title": "Resistencias a la Energía",
                "text": "Obtienes Resistencia a dos tipos de daño a elegir entre Ácido, Frío, Fuego, Relámpago, Necrótico, Veneno, Psíquico, Radiante o Trueno (puedes cambiarlos tras un Descanso Largo).",
            },
            {
                "title": "Redirección de Energía",
                "text": "Cuando recibas daño de uno de esos tipos, puedes usar tu Reacción para redirigirlo a una criatura visible a 60 pies (salvación de Destreza CD 8 + mod. Constitución + competencia o 2d12 + mod. Constitución de daño).",
            },
        ],
    },
    {
        "id": "don-del-destino",
        "name_es": "Don del Destino",
        "name_en": "Boon of Fate",
        "category": "Hazaña Épica",
        "prerequisite": "Nivel 19+",
        "repeatable": False,
        "summary": "+1 a una característica (máx. 30) y añade o resta 2d4 a una Prueba de D20 a 60 pies.",
        "page": 209,
        "benefits": [
            {
                "title": "Incremento de Puntuación de Característica",
                "text": "Aumenta una puntuación de característica de tu elección en 1, hasta un máximo de 30.",
            },
            {
                "title": "Mejorar el Destino",
                "text": "Cuando tú u otra criatura a 60 pies tenga éxito o falle en una Prueba de D20, puedes lanzar 2d4 y aplicar el total como bono o penalización. Se recupera al tirar Iniciativa o tras un Descanso Corto o Largo.",
            },
        ],
    },
    {
        "id": "don-de-la-fortaleza",
        "name_es": "Don de la Fortaleza",
        "name_en": "Boon of Fortitude",
        "category": "Hazaña Épica",
        "prerequisite": "Nivel 19+",
        "repeatable": False,
        "summary": "+1 a una característica (máx. 30), +40 PG máximos y +mod. Constitución extra al curarte.",
        "page": 209,
        "benefits": [
            {
                "title": "Incremento de Puntuación de Característica",
                "text": "Aumenta una puntuación de característica de tu elección en 1, hasta un máximo de 30.",
            },
            {
                "title": "Salud Fortificada",
                "text": "Tu máximo de Puntos de Golpe aumenta en 40. Además, una vez por turno cuando recuperas Puntos de Golpe, recuperas puntos adicionales iguales a tu modificador de Constitución.",
            },
        ],
    },
    {
        "id": "don-de-ofensa-irresistible",
        "name_es": "Don de Ofensa Irresistible",
        "name_en": "Boon of Irresistible Offense",
        "category": "Hazaña Épica",
        "prerequisite": "Nivel 19+",
        "repeatable": False,
        "summary": "+1 FUE o DES (máx. 30), tu daño físico ignora Resistencia y el 20 natural añade daño igual a tu puntuación.",
        "page": 210,
        "benefits": [
            {
                "title": "Incremento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Fuerza o Destreza en 1, hasta un máximo de 30.",
            },
            {
                "title": "Superar Defensas",
                "text": "El daño contundente, perforante y cortante que causas siempre ignora la Resistencia.",
            },
            {
                "title": "Golpe Abrumador",
                "text": "Cuando sacas un 20 en el d20 en una tirada de ataque, puedes infligir daño adicional igual a la puntuación de característica aumentada por esta dote.",
            },
        ],
    },
    {
        "id": "don-de-la-recuperacion",
        "name_es": "Don de la Recuperación",
        "name_en": "Boon of Recovery",
        "category": "Hazaña Épica",
        "prerequisite": "Nivel 19+",
        "repeatable": False,
        "summary": "+1 a una característica (máx. 30), evita caer a 0 PG recuperando mitad de vida y reserva de 10d10 de curación.",
        "page": 210,
        "benefits": [
            {
                "title": "Incremento de Puntuación de Característica",
                "text": "Aumenta una puntuación de característica de tu elección en 1, hasta un máximo de 30.",
            },
            {
                "title": "Último Respiro",
                "text": "Una vez por Descanso Largo, si vas a caer a 0 Puntos de Golpe, puedes quedar en 1 PG y recuperar Puntos de Golpe iguales a la mitad de tu máximo.",
            },
            {
                "title": "Recuperar Vitalidad",
                "text": "Tienes una reserva de 10d10. Como Acción Adicional puedes gastar dados de la reserva, tirarlos y recuperar esa cantidad de Puntos de Golpe (se recarga con un Descanso Largo).",
            },
        ],
    },
    {
        "id": "don-de-la-habilidad",
        "name_es": "Don de la Habilidad",
        "name_en": "Boon of Skill",
        "category": "Hazaña Épica",
        "prerequisite": "Nivel 19+",
        "repeatable": False,
        "summary": "+1 a una característica (máx. 30), competencia en todas las habilidades y Pericia en una.",
        "page": 210,
        "benefits": [
            {
                "title": "Incremento de Puntuación de Característica",
                "text": "Aumenta una puntuación de característica de tu elección en 1, hasta un máximo de 30.",
            },
            {
                "title": "Competencia General",
                "text": "Obtienes competencia en todas las habilidades.",
            },
            {
                "title": "Pericia",
                "text": "Elige una habilidad en la que no tengas Pericia; obtienes Pericia en ella.",
            },
        ],
    },
    {
        "id": "don-de-la-velocidad",
        "name_es": "Don de la Velocidad",
        "name_en": "Boon of Speed",
        "category": "Hazaña Épica",
        "prerequisite": "Nivel 19+",
        "repeatable": False,
        "summary": "+1 a una característica (máx. 30), +30 pies de velocidad y Desenganchar/escapar de agarre como Acción Adicional.",
        "page": 210,
        "benefits": [
            {
                "title": "Incremento de Puntuación de Característica",
                "text": "Aumenta una puntuación de característica de tu elección en 1, hasta un máximo de 30.",
            },
            {
                "title": "Artista del Escape",
                "text": "Como Acción Adicional, puedes tomar la acción de Desenganchar, lo que además termina la condición de Agarrado sobre ti.",
            },
            {
                "title": "Velocidad",
                "text": "Tu Velocidad aumenta en 30 pies.",
            },
        ],
    },
    {
        "id": "don-del-recuerdo-de-conjuros",
        "name_es": "Don del Recuerdo de Conjuros",
        "name_en": "Boon of Spell Recall",
        "category": "Hazaña Épica",
        "prerequisite": "Nivel 19+, Lanzamiento de Conjuros",
        "repeatable": False,
        "summary": "+1 INT/SAB/CAR (máx. 30) y probabilidad con 1d4 de no gastar espacios de nivel 1 a 4.",
        "page": 210,
        "benefits": [
            {
                "title": "Incremento de Puntuación de Característica",
                "text": "Aumenta tu puntuación de Inteligencia, Sabiduría o Carisma en 1, hasta un máximo de 30.",
            },
            {
                "title": "Lanzamiento Gratuito",
                "text": "Siempre que lances un conjuro usando un espacio de nivel 1 a 4, lanza 1d4. Si el número coincide con el nivel del espacio, el espacio no se gasta.",
            },
        ],
    },
    {
        "id": "don-del-espiritu-nocturno",
        "name_es": "Don del Espíritu Nocturno",
        "name_en": "Boon of the Night Spirit",
        "category": "Hazaña Épica",
        "prerequisite": "Nivel 19+",
        "repeatable": False,
        "summary": "+1 a una característica (máx. 30), Invisibilidad en penumbra/oscuridad y Resistencia a casi todo daño.",
        "page": 210,
        "benefits": [
            {
                "title": "Incremento de Puntuación de Característica",
                "text": "Aumenta una puntuación de característica de tu elección en 1, hasta un máximo de 30.",
            },
            {
                "title": "Fusión con las Sombras",
                "text": "Mientras estás en Luz Tenue u Oscuridad, puedes volverte Invisible como Acción Adicional hasta que tomes una acción, Acción Adicional o Reacción.",
            },
            {
                "title": "Forma Sombría",
                "text": "Mientras estás en Luz Tenue u Oscuridad, tienes Resistencia a todo daño excepto Psíquico y Radiante.",
            },
        ],
    },
    {
        "id": "don-de-la-vision-verdadera",
        "name_es": "Don de la Visión Verdadera",
        "name_en": "Boon of Truesight",
        "category": "Hazaña Épica",
        "prerequisite": "Nivel 19+",
        "repeatable": False,
        "summary": "+1 a una característica (máx. 30) y Visión Verdadera con alcance de 60 pies.",
        "page": 210,
        "benefits": [
            {
                "title": "Incremento de Puntuación de Característica",
                "text": "Aumenta una puntuación de característica de tu elección en 1, hasta un máximo de 30.",
            },
            {
                "title": "Visión Verdadera",
                "text": "Tienes Visión Verdadera con un alcance de 60 pies.",
            },
        ],
    },
]
