# CLAUDE.md — Mecha Combat (GDevelop)

Documento de entrada para cualquier sesión. Léelo entero (es corto) y después abre **solo** el documento que la tarea necesite.

## 1. Proyecto
- Juego 2D top-down de combate de mechas, por misiones, con ensamblaje de piezas. Referencia: Armored Core VI (filosofía, no copia).
- Motor: **GDevelop 5.6, build 288** (`MechaCombat.json` → `gdVersion`). PC primero, móvil (Android) después.
- Estado: alfa jugable de principio a fin (9 contratos), arte provisional. Menú: `Titulo` → `Ranuras` (3) → `Principal` → Contratos / Taller / Base / Opciones. Detalle → `Docs/00_PROJECT_OVERVIEW.md`.

## 2. Archivos
| Ruta | Qué es | ¿Tocar? |
|---|---|---|
| `MechaCombat.json` | Proyecto real (fuente de verdad) | Solo en tareas de implementación aprobadas |
| `MechaCombat.json.autosave` | Autoguardado del editor (más antiguo) | **Nunca** editar ni usar como fuente |
| `assets/` | Sprites y sonidos placeholder | No reorganizar |
| `Documentacion/Claude.MD.txt` | Brief de diseño original del usuario (visión, reglas) | Solo lectura; histórico |
| `Herramientas/validar.py` | Validador estático (solo lee) | Ampliar al añadir reglas o datos nuevos |
| `Docs/`, `AI_Workflow/`, `CLAUDE.md` | Documentación de trabajo | Sí, mantener al día |

## 3. Arquitectura en 6 líneas
- 2 escenas: `Menu` (inicial) y `Combate`. Toda la lógica vive en **29 eventos externos** enlazados por *Link*. Los mapas son **diseños externos** `Mapa_xx` elegidos por `Datos.Escenarios` (no se crean escenas).
- **El orden de los Link es un contrato** (ver `Docs/02_ARCHITECTURE.md §3`). `Sistema_UI` y `Sistema_Base` primero, `Core_Spawn` y `Sistema_Sonido` al final.
- Comunicación entre sistemas por **colas/buses de variables** (`Temporal.Partida.Flujo.Solicitud`, `Temporal.Combate.Dano.Cola`, `Temporal.Disparo.Cola`, `Temporal.Spawn.Pendientes`…), no por llamadas directas.
- Datos: `Datos` (catálogos, global), `Perfil` (persistente), `Temporal` (variable de **escena**, se reinicia al cambiar de escena), `ConfigGame` (parámetros), más `Escenario`, `Guardado`, `Textos`, `MenuData`, `Opciones` (del jugador, aparte de la partida) e `Idiomas`.
- Objetos todos **globales**. Grupos: `Grp_Enemigos` (`Enemigo`, `Boss_Pieza`), `Grp_Combatientes`, `Grp_Proyectiles`, `Grp_Terreno`.
- Hoja `00_LEEME_Arquitectura` (no enlazada) = documentación interna del propio JSON.

## 4. Reglas no negociables
1. Cambios pequeños, verificables, reversibles. Nada de refactors masivos sin justificación y aprobación.
2. No duplicar sistemas: buscar primero en `Docs/04_SYSTEMS_CATALOG.md`.
3. Respetar contratos (`Docs/05_DATA_DICTIONARY.md §Contratos`). Nadie resta integridad fuera de `Core_Dano`, nadie crea enemigos fuera de `Core_Spawn`, nadie calcula stats fuera de `Mecha_Estadisticas`, nadie lee teclado/táctil fuera de `Combate_Jugador` (G1), nadie reproduce audio fuera de `Sistema_Sonido`, nadie mueve la cámara fuera de `Sistema_Camara`, nadie decide la victoria fuera de `Combate_Misiones` (G4), nadie cambia `Altura.*` fuera de `Sistema_Alturas`.
4. Valores de contenido en `Datos`, parámetros globales en `ConfigGame`. Nunca números mágicos importantes en eventos.
5. Eventos nativos primero; JavaScript solo con razón técnica y dentro de una librería (`Docs/14_LIBRERIAS.md`). Todo texto visible pasa por `Textos.Activo` y su traducción en `Idiomas`.
6. No inventar acciones/condiciones/expresiones de GDevelop. Verificar en `Docs/09_OFFICIAL_REFERENCES.md` o en el wiki; si no se puede, decirlo.
7. JSON válido ≠ juego funcional. Nunca afirmar que se ejecutó el juego si no se hizo.

## 5. Reglas para modificar `MechaCombat.json`
- Git es la copia de seguridad: antes de editar, `git status` limpio o el usuario avisado de sus cambios pendientes. Cerrar GDevelop o avisar al usuario (el editor puede sobrescribir el archivo).
- Editar con script (Python/`jq`) que cargue y vuelva a escribir el JSON; nunca a mano en bloque. Conservar `indent` y codificación UTF-8.
- No renombrar objetos, variables, externos ni grupos (las rutas se referencian por texto).
- Insertar eventos en el externo responsable, respetando su numeración de grupos y su cabecera `# EXTERNO …`. Si cambia la responsabilidad o los datos usados, actualizar la cabecera.
- Variables nuevas: declararlas; `Temporal` está en `Combate` y, reducida, en `Menu`.
- Tras editar: `python Herramientas/validar.py` sin errores + lista de pruebas manuales.

## 6. Convenciones de nombres (observadas en el proyecto)
- Externos: `Core_*` (motores compartidos), `Combate_*` (gameplay), `Sistema_*` (flujo/infra), `UI_*`, `Menu_*`, `Escenario_Base`.
- Objetos: `Jugador_Mecha`, `Enemigo` y `Boss_Pieza` (únicos; el tipo es un dato), `PintorUI`/`TextoUI`/`TituloUI` (toda la interfaz), `Tactil*`, `Grp_*` para grupos.
- IDs de datos: `CT_xx` misiones, `Esc_xx` escenarios, `ARM_/HOM_/CAB_/NUC_/PIE_/GEN_/PRO_/SO_` componentes, `MAYUS_01` armas/proyectiles, `Jefe_*`.
- Colas: clave `"<letra><N>"` (`H1`, `D1`, `S1`), contador `.Siguiente`/`.N`, bandera `.Hay`.
- Textos de UI en `Textos.Activo.Btn_*` / `UI_*`. Sin tildes ni ñ en identificadores (`Dano`, `Canon`).

## 7. Documentos
| Necesito… | Abrir |
|---|---|
| Visión y estado | `Docs/00_PROJECT_OVERVIEW.md` |
| Diseño de juego (confirmado vs. idea) | `Docs/01_GAME_DESIGN.md` |
| Orden de ejecución, flujos, contratos | `Docs/02_ARCHITECTURE.md` |
| Reglas del motor | `Docs/03_GDEVELOP_RULES.md` |
| Qué sistema hace qué y su estado | `Docs/04_SYSTEMS_CATALOG.md` |
| Variables y estructuras | `Docs/05_DATA_DICTIONARY.md` |
| **Plan vigente y siguiente paso** | `Docs/16_PLAN_COMBATE_AEREO.md` |
| Plan anterior (menús, taller, base) | `Docs/15_PLAN_MEJORA.md` |
| Auditoría y backlog anterior | `Docs/13_AUDITORIA_Y_PLAN.md` |
| Fases y dependencias (histórico) | `Docs/06_ROADMAP.md` |
| Plan detallado de sistemas base (alfa) | `Docs/10_PLAN_SISTEMAS_BASE.md` |
| Cómo añadir mapas, luces, jefes, piezas y contratos (solo datos) | `Docs/11_GUIA_CONTENIDO.md` |
| Lo que aún no es escalable (deuda) | `Docs/12_DEUDA_ESCALABILIDAD.md` |
| Librerías JavaScript | `Docs/14_LIBRERIAS.md` |
| Cómo probar | `Docs/07_TESTING_PROTOCOL.md` |
| Decisiones tomadas | `Docs/08_DECISIONS_LOG.md` |
| Enlaces oficiales | `Docs/09_OFFICIAL_REFERENCES.md` |
| Cómo trabajar / ahorrar tokens / pedir tareas | `AI_Workflow/*.md` |

## 8. Skills
- **gdevelop-expert**: úsala en toda tarea técnica de GDevelop (sintaxis, picking, JSON). Abre solo la referencia que toque.
- **ponytail** (nivel `full`): en implementación/corrección. Cambio mínimo completo; cerrar con qué no se comprobó.
- **caveman**: solo si el usuario la pide. Afecta al estilo de respuesta, no a la lectura de archivos. Nunca en documentación ni en informes de entrega.
Detalle y conflictos → `AI_Workflow/TOKEN_EFFICIENCY.md §Skills`.

## 9. Protocolos (resumen; detalle en `AI_Workflow/WORK_PROTOCOL.md`)
- **Flujo:** leer CLAUDE.md → acotar tarea → abrir solo docs pertinentes → inspeccionar solo los externos implicados → comprobar contratos/orden → plan breve si el cambio es importante → cambio mínimo → validar → actualizar docs → `AI_Workflow/CHANGELOG.md` → informe corto.
- **Tokens:** no leer el JSON entero (≈2,5 MB); extraer por externo/objeto/variable con script. No pegar JSON en respuestas. Confiar en los docs vigentes; reauditar solo lo que la tarea toca.
- **Validación:** distinguir siempre (1) inspección estática, (2) validación estructural (JSON parsea, referencias existen), (3) prueba real en GDevelop (solo el usuario o una sesión con el editor).
- **Continuidad:** al terminar, actualizar el estado en `04_SYSTEMS_CATALOG.md`, decisiones en `08_DECISIONS_LOG.md` y una línea en `CHANGELOG.md`. Si el JSON cambió desde la última auditoría (fecha/tamaño), revisar solo los externos afectados.
- **Idioma:** español, técnico y conciso.
