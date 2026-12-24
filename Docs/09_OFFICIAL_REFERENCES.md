# 09 — Referencias oficiales

Consultadas el 2026-12-11. Wiki = documenta la **última** versión (5.6.289); el proyecto está en 5.6.288. Si una función es muy reciente, comprobar notas de versión.

| Tema | Enlace | Para qué / decisión que respalda |
|---|---|---|
| Índice del wiki | https://wiki.gdevelop.io/gdevelop5/ | Punto de partida |
| Eventos externos | https://wiki.gdevelop.io/gdevelop5/interface/events-editor/external-events/ | D-001; escena asociada al crear |
| Link | https://wiki.gdevelop.io/gdevelop5/events/link/ | D-002: los eventos se ejecutan en la posición del Link |
| Variables (ámbitos, tipos, sintaxis, prioridad objeto→escena→global) | https://wiki.gdevelop.io/gdevelop5/all-features/variables/ | `03_GDEVELOP_RULES.md §Variables` |
| Variables de escena (reinicio al iniciar escena) | https://wiki.gdevelop.io/gdevelop5/all-features/variables/scene-variables/ | D-005 |
| Variables locales | https://wiki.gdevelop.io/gdevelop5/all-features/variables/local-variables/ | Recomendación para temporales de bucle |
| Estructuras y arrays | https://wiki.gdevelop.io/gdevelop5/all-features/variables/structures-and-arrays/ | Acceso con corchetes (no leída en detalle) [?] |
| For Each Child Variable | https://wiki.gdevelop.io/gdevelop5/events/foreach-child-variable/ | Recorrido de catálogos; orden no documentado |
| For Each Object | https://wiki.gdevelop.io/gdevelop5/events/foreach/ | Bucles por instancia |
| Grupos de objetos | https://wiki.gdevelop.io/gdevelop5/objects/object-groups/ | Variables comunes; regla de alta de enemigos |
| Referencia de objetos base (`Create`, `CreateByName`, `PickAllInstances`, conteo) | https://wiki.gdevelop.io/gdevelop5/all-features/object/reference/ | D-014; tipos internos del JSON |
| Funciones de eventos | https://wiki.gdevelop.io/gdevelop5/events/functions/ | Cuándo extraer funciones; Links no funcionan dentro |
| Comportamientos personalizados | https://wiki.gdevelop.io/gdevelop5/behaviors/events-based-behaviors/ | Posible futuro para lógica por objeto |
| Comportamientos (índice) | https://wiki.gdevelop.io/gdevelop5/behaviors/ | — |
| Extensiones: crear / buenas prácticas / instalar | https://wiki.gdevelop.io/gdevelop5/extensions/create/ · https://wiki.gdevelop.io/gdevelop5/extensions/best-practices/ · https://wiki.gdevelop.io/gdevelop5/extensions/search/ | No instalar sin aprobación |
| JavaScript | https://wiki.gdevelop.io/gdevelop5/events/js-code/ | D-011; `runtimeScene`, `objects` |
| Storage | https://wiki.gdevelop.io/gdevelop5/all-features/storage/ · https://wiki.gdevelop.io/gdevelop5/all-features/storage/reference/ | D-012; ubicación de datos por plataforma |
| Rendimiento | https://wiki.gdevelop.io/gdevelop5/tutorials/how-to-debug-poor-performance/ | `03 §Rendimiento` |
| Profiler | https://wiki.gdevelop.io/gdevelop5/interface/debugger/profile-your-game/ | Medir antes de optimizar |
| Depurador | https://wiki.gdevelop.io/gdevelop5/interface/debugger/ | Inspeccionar `Temporal.Spawn`, `Encuentros` en vivo |
| Capas y cámaras | https://wiki.gdevelop.io/gdevelop5/interface/scene-editor/layers-and-cameras/ | HUD en capa `UI` (no leída en detalle) |
| Diseños externos | https://wiki.gdevelop.io/gdevelop5/interface/scene-editor/external-layouts/ | `Sistema_UI` (no leída en detalle) |
| Trigger once | https://wiki.gdevelop.io/gdevelop5/all-features/advanced-conditions/trigger-once/ | (no leída en detalle) |
| Código fuente del motor | https://github.com/4ian/GDevelop | APIs `gdjs` para JS |
| Notas de versión | https://github.com/4ian/GDevelop/releases | Confirmar disponibilidad por versión (5.6.288 vs .289: https://newreleases.io/project/github/4ian/GDevelop/release/v.5.6.289) |

Complemento: la skill `gdevelop-expert` trae referencias propias con etiquetas [V]/[C]/[?]; tratar [C] y [?] como hipótesis.

## Pendiente de investigar
- Orden de iteración de estructuras en For Each Child Variable.
- Selección de la instancia recién creada en acciones posteriores del mismo evento (página *object picking*).
- Alternativa nativa a la lectura multitouch del JS de `Controles_Tactiles`.
