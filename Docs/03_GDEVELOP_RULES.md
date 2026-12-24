# 03 — Reglas técnicas de GDevelop para este proyecto

Etiquetas: **[V]** verificado en documentación oficial (enlace en `09_OFFICIAL_REFERENCES.md`) · **[P]** observado en este proyecto · **[?]** pendiente de verificar. Versión del proyecto: 5.6.288.

## Eventos externos y Link
- [V] Un evento externo se incluye con un evento *Link*; sus eventos se ejecutan **en la posición del Link**. Por eso el orden de Links es un contrato (ver `02_ARCHITECTURE.md §3`).
- [V] Al crear un externo se elige una escena asociada (contexto de objetos en el editor). [P] Aquí casi todos están asociados a `Esc_01` o `Menu`, pero los objetos son globales, así que funcionan en cualquier escena que los enlace.
- [V] Los Links no funcionan dentro de funciones de extensión.
- Regla: no unir, dividir ni reordenar externos sin registrar la decisión. Mantener la cabecera `# EXTERNO … RESPONSABILIDAD / ENLAZADO DESDE / DATOS QUE USA`.

## Variables
- [V] Ámbitos: global, escena, objeto/instancia y local (a un evento y sus subeventos). Tipos: número, texto, booleano, estructura, array.
- [V] Las variables de escena toman su valor por defecto **cada vez que la escena empieza** y se pierden al cambiar de escena. [P] `Temporal` depende de ello para reiniciar el combate.
- [V] Sintaxis simplificada: `MiVar.hijo` en expresiones; objeto: `Objeto.MiVar`. Prioridad de resolución de nombres: objeto → escena → global. No crear objetos con nombres de variables raíz.
- [V] Variables locales: existen solo durante el evento; útiles en bucles. [P] El proyecto aún no las usa (usa `*.Iter` en `Temporal`). Preferirlas para temporales nuevos de bucle, sin migrar lo existente.
- [P] Acceso dinámico con corchetes `Datos.Enemigos[Tipo]` y comprobación con `VariableChildExists2` antes de leer IDs externos.
- Regla: toda variable nueva se declara en el editor (no confiar en la creación implícita) con su valor por defecto; si va en `Temporal`, en las dos escenas de mapa.

## Bucles
- [V] *For Each Child Variable* recorre hijos de estructura/array, con variables de clave y valor. [?] El orden de iteración de estructuras no está documentado: no depender de él (por eso los jefes usan `Orden{1,2,3}`).
- [V] *For Each object* repite subeventos por instancia elegida. Usarlo solo cuando cada instancia necesita cálculos propios.

## Grupos de objetos
- [V] Un grupo solo expone variables y comportamientos comunes a todos sus miembros; al añadir un objeto recibe las variables comunes del grupo.
- [P] Todos los enemigos/piezas comparten el mismo esquema de variables (`Identidad, Estado, Stats, Comportamiento, Ataque, Combate, Configuracion, Temporal, Jefe, Anim`). Un objeto nuevo debe copiarse de `Enemigo_Base` y añadirse a **`Grp_Enemigos`, `Grp_Unidades` y `Grp_Combatientes`** mientras coexistan.

## Objetos y creación
- [V] *Create an object* (`Create`) y *Create an object from its name* (`CreateByName`, necesita un grupo de objetos candidatos).
- [P] `Core_Spawn` y `Combate_Jefe` usan una rama `Create` por tipo. Tras `Create`, las acciones siguientes del mismo evento afectan a la nueva instancia (patrón usado en el proyecto). [?] Confirmar en el wiki de *object picking* antes de basar lógica nueva en ello.
- [P] Sin comportamientos de motor: movimiento, colisión y vida están hechos con eventos. No añadir behaviors oficiales que dupliquen esa lógica.

## Funciones, comportamientos y extensiones
- [V] Funciones de eventos viven en extensiones; reciben parámetros (número, texto, objeto) y pueden devolver valores; solo usan objetos pasados como parámetro.
- [V] Comportamientos personalizados: lógica por objeto con propiedades y `onCreated` / `doStepPreEvents` / `doStepPostEvents`.
- [P] El proyecto no usa ninguno. Introducirlos solo si un bloque se repite en varios externos y la función reduce duplicación real; nunca para envolver un único uso. Instalar extensiones requiere aprobación del usuario.

## JavaScript
- [V] El evento JavaScript se ejecuta cuando el flujo llega a él; dispone de `runtimeScene` (y `objects` si se elige objeto). El wiki recomienda extensiones para lógica reutilizable.
- [P] Único uso: multitouch en `Controles_Tactiles` (usa `getInputManager`, variables de escena/globales). Mantenerlo aislado; no añadir JS si existe acción/condición nativa.

## Guardado
- [V] Storage guarda números y textos en almacenamiento interno (LocalStorage en web, carpeta del usuario en escritorio). Estructuras → serializar a JSON texto.
- [P] `Sistema_Guardado` usa Storage `MechaCombat`, grupo `Ranura_<Guardado.Ranura>` (antes `Progreso`), con `ReadStringFromStorage` / `EcrireFichierTxt` / `DeleteGroupFichier` (tipos internos verificados en la referencia oficial de Storage).
- [V] `JSONToVariableStructure` reconstruye la variable destino (GDJS `Variable.fromJSObject`: `clearChildren()` + hijos nuevos), por eso sirve para restaurar el `Perfil`. Cambiar el formato exige subir `Guardado.Config.VersionActual` y añadir migración.

## Rendimiento
- [V] Reducir instancias, excluir objetos que no necesitan proceso con condiciones previas, usar *Trigger once* para acciones de flanco, destruir proyectiles fuera de pantalla, perfilar con el profiler y probar en móvil.
- [P] Límites de spawn ya centralizados (`ConfigGame.Spawn`). Proyectiles destruidos por alcance/límites de arena. Pendiente: medir con el profiler; pooling solo si se mide un problema.
- Regla: evitar *For Each* sobre grupos grandes cada fotograma si una condición previa puede filtrar; no actualizar textos del HUD si el valor no cambió (cuando se toque el HUD).

## Limitaciones verificadas / a investigar
- [V] No hay creación por nombre sin grupo: `CreateByName` requiere un grupo que contenga el objeto.
- [?] Orden de iteración de estructuras en *For Each Child Variable*.
- [?] Coste real de los 24 externos con muchas condiciones repetidas (`MenuEstado = "Jugando"`) — medir con profiler.
