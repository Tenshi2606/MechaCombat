"""Validador estático de MechaCombat (nivel 2 de Docs/07). Solo lee; no sustituye probar en GDevelop.

  python Herramientas/validar.py              valida MechaCombat.json (salida 1 si hay errores)
  python Herramientas/validar.py --autotest   además rompe copias en memoria y comprueba que se detectan
"""
import copy, json, os, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROYECTO = os.path.join(RAIZ, "MechaCombat.json")

# Contrato de orden: Docs/02_ARCHITECTURE.md §3. Cambiarlo exige una decisión en Docs/08.
MAPA = """Sistema_UI Mecha_Estadisticas Escenario_Base Opciones_Tactil Opciones_Audio
Controles_Tactiles Sistema_Estados Combate_Jugador Combate_Armas Sistema_Navegacion Core_Enemigos Core_Disparo
Core_Proyectiles Core_Dano Combate_Jefe Sistema_Efectos Sistema_Camara Core_Animacion Combate_LockOn MotorMenus UI_HUD Sistema_Transiciones Sistema_Guardado Combate_Misiones Sistema_Encuentros
Core_Spawn Sistema_Sonido""".split()
MENU = """Sistema_UI Mecha_Estadisticas Menu_HangarTienda Opciones_Tactil Opciones_Audio Menu_Titulo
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
    mapas = [d["Escena"] for d in datos["Escenarios"].values()]
    for i, d in datos["Escenarios"].items():
        exige(d["Escena"] in escenas, f"Datos.Escenarios.{i}: la escena '{d['Escena']}' no existe")
    mapas = [m for m in mapas if m in escenas]
    for nombre, orden in [("Menu", MENU)] + [(m, MAPA) for m in mapas]:
        exige(enlaces(escenas[nombre]["events"]) == orden, f"{nombre}: el orden de Links no es el del contrato (Docs/02 §3)")

    # Temporal idéntica en todos los mapas
    temporal = {m: next((valor(v) for v in escenas[m]["variables"] if v["name"] == "Temporal"), None) for m in mapas}
    for m in mapas:
        exige(temporal[m] is not None and temporal[m] == temporal[mapas[0]], f"{m}: 'Temporal' no coincide con la de {mapas[0]}")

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

    for i, a in datos["Armas"].items():
        ref(f"Armas.{i}.Proyectil", a["Proyectil"], "Proyectiles", vacio=a.get("Clase") == "Melee")
    for i, b in datos["Proyectiles"].items():
        exige(b["Animacion"] in animaciones.get(b["Objeto"], ()), f"Proyectiles.{i}: '{b['Objeto']}' no existe o no tiene la animación '{b['Animacion']}'")
        exige(b["Sonido"] in datos["Sonidos"], f"Proyectiles.{i}: '{b['Sonido']}' no existe en Datos.Sonidos")
        exige(b["TipoDano"] in g["ConfigGame"]["Dano"]["Tipos"], f"Proyectiles.{i}: tipo de daño '{b['TipoDano']}' desconocido")
    for i, e in datos["Enemigos"].items():
        ref(f"Enemigos.{i}.Proyectil", e["Proyectil"], "Proyectiles", vacio=e["AtaqueTipo"] not in ("Disparo", "Rafaga"))
        exige(e["Animacion"] in animaciones["Enemigo"] | animaciones["Boss_Pieza"], f"Enemigos.{i}: no existe la animación '{e['Animacion']}'")
    ranuras = g["ConfigGame"]["Mecha"]["Slots"]
    for i, c in datos["Componentes"].items():
        exige(c["Tipo"] in ranuras.values(), f"Componentes.{i}: el tipo '{c['Tipo']}' no encaja en ninguna ranura")
        exige(i in perfil["Inventario"]["Componentes"], f"Componentes.{i}: falta en Perfil.Inventario")
        if c["Tipo"] == "Brazo":
            ref(f"Componentes.{i}.Arma", c.get("Arma", ""), "Armas")
    for ranura, tipo in ranuras.items():
        i = perfil["Mecha"]["Equipo"].get(ranura)
        exige(datos["Componentes"].get(i, {}).get("Tipo") == tipo, f"Equipo inicial {ranura}: '{i}' no es un componente de tipo {tipo}")
    for i, m in datos["Misiones"].items():
        ref(f"Misiones.{i}.Escenario", m["Escenario"], "Escenarios")
        ref(f"Misiones.{i}.Requiere", m["Requiere"], "Misiones", vacio=True)
        ref(f"Misiones.{i}.Jefe", m["Jefe"], "Jefes", vacio=True)
        exige(m.get("Objetivo", {}).get("Tipo", "Eliminar") in ("Eliminar", "Sobrevivir", "Destruir"), f"Misiones.{i}: tipo de objetivo desconocido")
        for e in m.get("Encuentros", {}):
            ref(f"Misiones.{i}.Encuentros", e, "Encuentros")
        for k, r in m["Refuerzos"].items():
            enemigo(f"Misiones.{i}.Refuerzos.{k}", r["Tipo"])
    for i, e in datos["Encuentros"].items():
        if i.startswith("Prueba_Fallo"):  # rotos a propósito: prueban que el juego los rechaza
            continue
        if e["Activacion"] == "Dependencia":
            ref(f"Encuentros.{i}.Requiere", e["Requiere"], "Encuentros")
        for k, n in e["Enemigos"].items():
            enemigo(f"Encuentros.{i}.{k}", n["Tipo"])
    for i, j in datos["Jefes"].items():
        for k, x in j["Partes"].items():
            ref(f"Jefes.{i}.Partes.{k}", x["Tipo"], "Enemigos")
        exige(sorted(j["Orden"].values()) == sorted(j["Partes"]), f"Jefes.{i}: 'Orden' y 'Partes' no tienen las mismas piezas")
        exige([x["Rol"] for x in j["Partes"].values()].count("Nucleo") == 1, f"Jefes.{i}: debe tener exactamente un Nucleo")

    # Menús: texto de cada botón y misión de cada contrato
    for menu, d in g["MenuData"].items():
        for b in d.get("Botones", []) if isinstance(d, dict) else []:
            exige(b["Clave"] in g["Textos"]["Activo"], f"MenuData.{menu}: falta el texto '{b['Clave']}'")
            if b["Accion"].startswith("Contrato_"):
                ref(f"MenuData.{menu}", b["Accion"][len("Contrato_"):], "Misiones")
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
        return [e for e in eventos(escena(q, "Esc_01")["events"]) if e["type"].endswith("::Link")]

    def intercambia(q):
        a, b = links(q)[-2:]
        a["target"], b["target"] = b["target"], a["target"]

    def temporal(q):
        next(v for v in escena(q, "Esc_02")["variables"] if v["name"] == "Temporal")["children"].pop()

    casos = [
        ("Link roto", lambda q: links(q)[-1].update(target="Core_Spwn"), "que no existe"),
        ("orden de Links", intercambia, "orden de Links"),
        ("Temporal distinta", temporal, "'Temporal' no coincide"),
        ("recurso sin archivo", lambda q: q["resources"]["resources"][0].update(file="assets/no_existe.png"), "falta el archivo"),
        ("arma inexistente", lambda q: var(q, "Datos", "Componentes", "ARM_RIFLE_01", "Arma").update(value="RIFLE_99"), "'RIFLE_99' no existe"),
        ("jefe inexistente", lambda q: var(q, "Datos", "Misiones", "CT_06", "Jefe").update(value="Jefe_X"), "'Jefe_X' no existe"),
        ("sonido inexistente", lambda q: var(q, "Datos", "Proyectiles", "MISIL", "Sonido").update(value="pium"), "'pium' no existe"),
        ("objetivo desconocido", lambda q: var(q, "Datos", "Misiones", "CT_04", "Objetivo", "Tipo").update(value="Bailar"), "objetivo desconocido"),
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
