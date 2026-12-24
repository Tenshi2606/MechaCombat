"""Validador estático de MechaCombat (nivel 2 de Docs/07). Solo lee; no sustituye probar en GDevelop.

  python Herramientas/validar.py              valida MechaCombat.json (salida 1 si hay errores)
  python Herramientas/validar.py --autotest   además rompe copias en memoria y comprueba que se detectan
"""
import copy, json, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROYECTO = os.path.join(RAIZ, "MechaCombat.json")

# Contrato de orden: Docs/02_ARCHITECTURE.md §3. Cambiarlo exige una decisión en Docs/08.
MAPA = """Sistema_UI Sistema_Base Mecha_Estadisticas Escenario_Base
Controles_Tactiles Sistema_Estados Combate_Jugador Combate_Armas Sistema_Navegacion Core_Enemigos Core_Disparo
Sistema_Alturas Core_Proyectiles Core_Dano Combate_Jefe Sistema_Efectos Sistema_Camara Sistema_Luz Core_Animacion Combate_LockOn UI_HUD MotorMenus Sistema_Transiciones Sistema_Guardado Combate_Misiones Sistema_Encuentros
Core_Spawn Sistema_Sonido""".split()
MENU = """Sistema_UI Sistema_Base Mecha_Estadisticas
Sistema_Estados MotorMenus Sistema_Transiciones Sistema_Guardado Sistema_Sonido""".split()


def valor(v):
    if v["type"] == "structure":
        return {c["name"]: valor(c) for c in v.get("children", [])}
    if v["type"] == "array":
        return [valor(c) for c in v.get("children", [])]
    return v.get("value")


def eventos(lista):
    for e in lista:
        if not e.get("disabled"):
            yield e
            yield from eventos(e.get("events", []))


def enlaces(lista):
    return [e["target"] for e in eventos(lista) if e["type"].endswith("::Link")]


def acciones(p):
    for x in p["externalEvents"] + p["layouts"]:
        for e in eventos(x["events"]):
            for a in e.get("actions", []):
                yield x["name"], a["type"]["value"], a["parameters"]


def validar(p, raiz=RAIZ):
    errores = []

    def exige(ok, texto):
        if not ok:
            errores.append(texto)

    g = {v["name"]: valor(v) for v in p["variables"]}
    datos, perfil = g["Datos"], g["Perfil"]
    escenas = {l["name"]: l for l in p["layouts"]}
    externos = {x["name"] for x in p["externalEvents"]}

    # Links: existen y conservan el orden
    for nombre, x in [(x["name"], x) for x in p["externalEvents"]] + list(escenas.items()):
        for t in enlaces(x["events"]):
            exige(t in externos, f"{nombre}: el Link apunta a '{t}', que no existe")
    for nombre, orden in (("Menu", MENU), ("Combate", MAPA)):
        exige(enlaces(escenas[nombre]["events"]) == orden, f"{nombre}: el orden de Links no es el del contrato (Docs/02 §3)")

    # Recursos: archivos en disco, imágenes y sonidos usados
    recursos = {r["name"]: r["file"] for r in p["resources"]["resources"]}
    for n, f in recursos.items():
        exige(os.path.isfile(os.path.join(raiz, f)), f"Recurso '{n}': falta el archivo {f}")
    objetos = {o["name"]: o for o in p["objects"]}
    for l in [None] + p["layouts"]:
        for o in l["objects"] if l else p["objects"]:
            for a in o.get("animations", []):
                for d in a["directions"]:
                    for s in d["sprites"]:
                        exige(s["image"] in recursos, f"{o['name']}: la imagen '{s['image']}' no es un recurso")

    # Objetos: grupos, instancias, creación y sonidos
    grupos = {x["name"]: {o["name"] for o in x["objects"]} for x in p["objectsGroups"]}
    for n, m in grupos.items():
        for o in m - set(objetos):
            exige(False, f"Grupo {n}: el objeto '{o}' no existe")
    animaciones = {n: {a["name"] for a in o.get("animations", [])} for n, o in objetos.items()}
    precarga = set()
    todos = set(objetos) | {o["name"] for l in p["layouts"] for o in l["objects"]}
    for l in p["layouts"] + p["externalLayouts"]:
        for o in {i["name"] for i in l["instances"]} - todos:
            exige(False, f"{l['name']}: hay instancias de '{o}', que no existe")
    for donde, tipo, par in acciones(p):
        if tipo == "Create":
            exige(par[1] in todos | set(grupos), f"{donde}: crea '{par[1]}', que no existe")
        if tipo == "PlaySound":
            exige(donde == "Sistema_Sonido", f"{donde}: usa PlaySound; pide el sonido con Temporal.Sonido.Pide.<Nombre>")
            precarga.add(par[1])
        if par and par[0].startswith("Temporal.Sonido.Pide."):
            exige(par[0].rsplit(".", 1)[1] in datos["Sonidos"], f"{donde}: pide '{par[0]}', que no existe en Datos.Sonidos")
    archivos = {f"Sonidos.{i}": s["Archivo"] for i, s in datos["Sonidos"].items()} | {f"Musica.{i}": f for i, f in datos["Musica"].items()}
    for i, f in archivos.items():
        exige(f in recursos, f"{i}: '{f}' no es un recurso")
        exige(f in precarga, f"{i}: falta la línea de precarga de '{f}' en Sistema_Sonido")

    # Identificadores entre datos
    def ref(donde, ident, tabla, vacio=False):
        exige(ident in datos[tabla] or (vacio and not ident), f"{donde}: '{ident}' no existe en Datos.{tabla}")

    def enemigo(donde, tipo):
        ref(donde, tipo, "Enemigos")
        exige(tipo in animaciones["Enemigo"], f"{donde}: el objeto Enemigo no tiene la animación '{tipo}'")

    # Mapas: diseño externo, bioma y terreno
    externos_mapa, terreno, cuerpo = {l["name"]: l for l in p["externalLayouts"]}, datos["Terreno"], g["ConfigGame"]["Alturas"]["Cuerpo"]
    for n in terreno:
        exige(n in objetos, f"Datos.Terreno.{n}: el objeto no existe")
    for i, d in datos["Escenarios"].items():
        ref(f"Escenarios.{i}.Bioma", d["Bioma"], "Biomas")
        mapa = externos_mapa.get(d["Mapa"])
        exige(mapa, f"Escenarios.{i}: el diseño externo '{d['Mapa']}' no existe")
        for x in mapa["instances"] if mapa else []:
            donde = f"{d['Mapa']}: {x['name']} en {x['x']:.0f},{x['y']:.0f}"
            exige(0 <= x["x"] <= d["Ancho"] and 0 <= x["y"] <= d["Alto"], f"{donde}: fuera del mapa")
            if x["name"] not in terreno:
                continue
            v = {k["name"]: valor(k) for k in next(o for o in p["objects"] if o["name"] == x["name"])["variables"] + x["initialVariables"]}
            exige(v.get("Nivel", 0) > v.get("Desde", 0), f"{donde}: Nivel debe ser mayor que 0 y que Desde")
            exige("Hacia" not in v or v["Hacia"] in ("N", "S", "E", "O"), f"{donde}: Hacia debe ser N, S, E u O")
            grosor = terreno[x["name"]].get("Grosor", 0)
            exige(not grosor or v["Nivel"] - grosor >= cuerpo, f"{donde}: un mecha no cabe por debajo (Nivel mínimo {cuerpo + grosor})")

    ranuras = g["ConfigGame"]["Mecha"]["Slots"]
    for i, a in datos["Armas"].items():
        ref(f"Armas.{i}.Proyectil", a["Proyectil"], "Proyectiles", vacio=a.get("Clase") == "Melee")
    for i, b in datos["Proyectiles"].items():
        exige(b["Animacion"] in animaciones.get(b["Objeto"], ()), f"Proyectiles.{i}: '{b['Objeto']}' no existe o no tiene la animación '{b['Animacion']}'")
        exige(b["Sonido"] in datos["Sonidos"], f"Proyectiles.{i}: '{b['Sonido']}' no existe en Datos.Sonidos")
        exige(b["TipoDano"] in g["ConfigGame"]["Dano"]["Tipos"], f"Proyectiles.{i}: tipo de daño '{b['TipoDano']}' desconocido")
    for i, e in datos["Enemigos"].items():
        ref(f"Enemigos.{i}.Proyectil", e["Ataque"]["Proyectil"], "Proyectiles", vacio=e["Ataque"]["Tipo"] not in ("Disparo", "Rafaga"))
        for ranura, c in e.get("Equipo", {}).items():
            exige(datos["Componentes"].get(c, {}).get("Tipo") == ranuras.get(ranura, "?"), f"Enemigos.{i}.Equipo.{ranura}: '{c}' no encaja")
        dibujo = e["Configuracion"]["Animacion"]
        exige(dibujo in animaciones["Enemigo"] | animaciones["Boss_Pieza"], f"Enemigos.{i}: no existe la animación '{dibujo}'")
    for i, c in datos["Componentes"].items():
        exige(c["Tipo"] in ranuras.values(), f"Componentes.{i}: el tipo '{c['Tipo']}' no encaja en ninguna ranura")
        exige(i in perfil["Inventario"]["Componentes"], f"Componentes.{i}: falta en Perfil.Inventario")
        exige(i in animaciones["MechaPieza"], f"Componentes.{i}: el objeto MechaPieza no tiene la animación '{i}'")
        ref(f"Componentes.{i}.Arma", c.get("Arma", ""), "Armas", vacio=c["Tipo"] != "Brazo")
    for ranura, tipo in ranuras.items():
        i = perfil["Mecha"]["Equipo"].get(ranura)
        if not i and ranura in g["ConfigGame"]["Mecha"]["Opcionales"]:
            continue
        exige(datos["Componentes"].get(i, {}).get("Tipo") == tipo, f"Equipo inicial {ranura}: '{i}' no es un componente de tipo {tipo}")
    for i, m in datos["Misiones"].items():
        ref(f"Misiones.{i}.Escenario", m["Escenario"], "Escenarios")
        ref(f"Misiones.{i}.Requiere", m["Requiere"], "Misiones", vacio=True)
        ref(f"Misiones.{i}.Jefe", m["Jefe"], "Jefes", vacio=True)
        exige(m.get("Objetivo", {}).get("Tipo", "Eliminar") in ("Eliminar", "Sobrevivir", "Destruir"), f"Misiones.{i}: tipo de objetivo desconocido")
        for e in m.get("Encuentros", {}):
            ref(f"Misiones.{i}.Encuentros", e, "Encuentros")
        exige(len(m["Refuerzos"]) <= g["ConfigGame"]["Spawn"]["MaxPorFuente"], f"Misiones.{i}: demasiados Refuerzos, los que sobran no aparecen (usa Encuentros)")
        exige(i in g["MenuData"]["Contratos"]["Lista"], f"Misiones.{i}: no está en MenuData.Contratos.Lista")
        for k, r in m["Refuerzos"].items():
            enemigo(f"Misiones.{i}.Refuerzos.{k}", r["Tipo"])
            zona = datos["Escenarios"].get(m["Escenario"], {"Ancho": 1e9, "Alto": 1e9})
            exige(0 <= r["X"] <= zona["Ancho"] and 0 <= r["Y"] <= zona["Alto"], f"Misiones.{i}.Refuerzos.{k}: fuera del mapa")
    for i, e in datos["Encuentros"].items():
        if e["Activacion"] == "Dependencia":
            ref(f"Encuentros.{i}.Requiere", e["Requiere"], "Encuentros")
        for k, n in e["Enemigos"].items():
            enemigo(f"Encuentros.{i}.{k}", n["Tipo"])
    for i, j in datos["Jefes"].items():
        for k, x in j["Partes"].items():
            ref(f"Jefes.{i}.Partes.{k}", x["Tipo"], "Enemigos")
        exige(sorted(j["Orden"].values()) == sorted(j["Partes"]), f"Jefes.{i}: 'Orden' y 'Partes' no tienen las mismas piezas")
        exige([x["Rol"] for x in j["Partes"].values()].count("Nucleo") == 1, f"Jefes.{i}: debe tener exactamente un Nucleo")

    # Menús: textos, destinos y contratos
    textos, menus = g["Textos"]["Activo"], g["MenuData"]
    codigo = "\n".join(l for x in p["externalEvents"] + p["layouts"] for e in eventos(x["events"]) for l in ([e["inlineCode"]] if isinstance(e.get("inlineCode"), str) else e.get("inlineCode", [])))
    for menu, d in menus.items():
        exige(not d["Titulo"] or d["Titulo"] in textos, f"MenuData.{menu}: falta el texto '{d['Titulo']}'")
        exige(d.get("Atras", "") in ("", "@") or d["Atras"] in menus, f"MenuData.{menu}.Atras: el menú '{d.get('Atras')}' no existe")
        exige(not d["Panel"] or f"PAN.{d['Panel']} =" in codigo, f"MenuData.{menu}: el panel '{d['Panel']}' no está en Menu_Paneles")
        for b in d.get("Botones", []):
            exige(b["Clave"] in textos, f"MenuData.{menu}: falta el texto '{b['Clave']}'")
            exige(not b["Menu"] or b["Menu"] in menus, f"MenuData.{menu}: el botón '{b['Clave']}' abre '{b['Menu']}', que no existe")
    for i in menus["Contratos"]["Lista"]:
        ref("MenuData.Contratos.Lista", i, "Misiones")
    for clave in set(re.findall(r'\bT\("([A-Za-z0-9_]+)"', codigo)) - {c for c in re.findall(r'\bT\("([A-Za-z0-9_]+)" \+', codigo)}:
        exige(clave in textos, f"Librerías: falta Textos.Activo.{clave}")

    # Opciones e idiomas
    opciones = g["ConfigGame"]["Opciones"]
    for i, o in opciones["Lista"].items():
        v = g["Opciones"]
        for k in o["Var"].split("."):
            v = v.get(k) if isinstance(v, dict) else None
        exige(v is not None, f"Opciones.{i}: la variable Opciones.{o['Var']} no existe")
        exige(o["Cat"] in opciones["Categorias"], f"Opciones.{i}: categoría '{o['Cat']}' desconocida")
        exige(f"Op_{i}" in textos, f"Opciones.{i}: falta el texto Op_{i}")

    def compara(donde, base, trad):  # la traducción solo puede tener claves que existan, y con los mismos huecos {0}
        for k, t in trad.items():
            b = base.get(k) if isinstance(base, dict) else None
            if b is None:
                exige(False, f"{donde}.{k}: no existe en el idioma base")
            elif isinstance(t, dict):
                compara(f"{donde}.{k}", b, t)
            else:
                exige(set(re.findall(r"\{\d\}", t)) == set(re.findall(r"\{\d\}", b)), f"{donde}.{k}: los huecos {{n}} no coinciden")

    idiomas = g["Idiomas"]
    for cod in idiomas["Orden"]:
        exige(cod in idiomas["Lista"], f"Idiomas.Lista: falta '{cod}'")
        if cod != idiomas["Base"]:
            trad = idiomas["Traducciones"].get(cod, {})
            compara(f"Idiomas.{cod}", g, trad)
            for k in set(textos) - set(trad.get("Textos", {}).get("Activo", {})):
                exige(False, f"Idiomas.{cod}: falta traducir Textos.Activo.{k}")
    return errores


def autotest(p):
    """Cada rotura debe producir su error; si no, el validador no sirve."""
    def var(q, *ruta):
        v = next(x for x in q["variables"] if x["name"] == ruta[0])
        for n in ruta[1:]:
            v = next(c for c in v["children"] if c["name"] == n)
        return v

    def escena(q, n):
        return next(l for l in q["layouts"] if l["name"] == n)

    def links(q):
        return [e for e in eventos(escena(q, "Combate")["events"]) if e["type"].endswith("::Link")]

    def intercambia(q):
        a, b = links(q)[-2:]
        a["target"], b["target"] = b["target"], a["target"]

    def puente(q):
        x = next(i for l in q["externalLayouts"] for i in l["instances"] if i["name"] == "Plataforma")
        x["initialVariables"] = [{"name": "Nivel", "type": "number", "value": 20}]

    casos = [
        ("Link roto", lambda q: links(q)[-1].update(target="Core_Spwn"), "que no existe"),
        ("orden de Links", intercambia, "orden de Links"),
        ("mapa inexistente", lambda q: var(q, "Datos", "Escenarios", "Esc_04", "Mapa").update(value="Mapa_99"), "'Mapa_99' no existe"),
        ("bioma inexistente", lambda q: var(q, "Datos", "Escenarios", "Esc_03", "Bioma").update(value="Lunar"), "'Lunar' no existe"),
        ("puente demasiado bajo", puente, "no cabe por debajo"),
        ("refuerzo fuera del mapa", lambda q: var(q, "Datos", "Misiones", "CT_02", "Refuerzos", "R1", "X").update(value=9999), "fuera del mapa"),
        ("recurso sin archivo", lambda q: q["resources"]["resources"][0].update(file="assets/no_existe.png"), "falta el archivo"),
        ("arma inexistente", lambda q: var(q, "Datos", "Componentes", "ARM_RIFLE_01", "Arma").update(value="RIFLE_99"), "'RIFLE_99' no existe"),
        ("jefe inexistente", lambda q: var(q, "Datos", "Misiones", "CT_06", "Jefe").update(value="Jefe_X"), "'Jefe_X' no existe"),
        ("sonido inexistente", lambda q: var(q, "Datos", "Proyectiles", "MISIL", "Sonido").update(value="pium"), "'pium' no existe"),
        ("objetivo desconocido", lambda q: var(q, "Datos", "Misiones", "CT_04", "Objetivo", "Tipo").update(value="Bailar"), "objetivo desconocido"),
        ("pieza sin dibujo", lambda q: next(o for o in q["objects"] if o["name"] == "MechaPieza")["animations"].pop(), "MechaPieza no tiene"),
        ("menú inexistente", lambda q: var(q, "MenuData", "Taller", "Atras").update(value="Tallr"), "no existe"),
        ("texto sin traducir", lambda q: var(q, "Idiomas", "Traducciones", "en", "Textos", "Activo")["children"].pop(), "falta traducir"),
        ("opción sin variable", lambda q: var(q, "Opciones")["children"].pop(0), "no existe"),
        ("enemigo inexistente", lambda q: var(q, "Datos", "Misiones", "CT_02", "Refuerzos", "R1", "Tipo").update(value="Tanke"), "'Tanke' no existe"),
    ]
    fallos = 0
    for nombre, rompe, esperado in casos:
        q = copy.deepcopy(p)
        rompe(q)
        ok = any(esperado in e for e in validar(q))
        fallos += not ok
        print(("  detectado   " if ok else "  NO DETECTADO ") + nombre)
    return fallos


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    with open(PROYECTO, encoding="utf-8") as f:
        proyecto = json.load(f)
    errores = validar(proyecto)
    for e in errores:
        print("ERROR", e)
    print(f"{len(errores)} errores" if errores else "SIN ERRORES")
    fallos = autotest(proyecto) if "--autotest" in sys.argv else 0
    sys.exit(1 if errores or fallos else 0)
