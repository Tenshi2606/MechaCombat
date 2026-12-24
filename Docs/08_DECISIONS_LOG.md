# 08 — Registro de decisiones

Formato: ID · Fecha · Decisión · Motivo · Alternativas descartadas · Sistemas · Estado (vigente / reemplazada / pendiente).
Las decisiones D-001…D-012 son **anteriores a la Fase 0**: se reconstruyen a partir del proyecto y de sus comentarios internos; su fecha exacta se desconoce.

| ID | Fecha | Decisión | Motivo | Alternativas descartadas | Sistemas | Estado |
|---|---|---|---|---|---|---|
| D-001 | ≤2026-12-09 | Toda la lógica en eventos externos; escenas solo enlazan | Reutilizar entre mapas; nuevo mapa = duplicar escena | Lógica en cada escena | Todos | vigente |
| D-002 | ≤2026-12-09 | Orden de Links fijo; `Sistema_UI` primero, `Core_Spawn` último | Los buses se consumen en el mismo fotograma | Unir externos (cambiaría el orden de evaluación) | Todos | vigente |
| D-003 | ≤2026-12-09 | Comunicación por colas/buses de variables | Bajo acoplamiento con eventos nativos | Lógica cruzada directa | Core_*, Sistema_* | vigente |
| D-004 | ≤2026-12-09 | Separación `Datos`/`Perfil`/`Temporal`/`ConfigGame` | Separar definiciones, progreso, sesión y parámetros | Variables mezcladas | Todos | vigente |
| D-005 | ≤2026-12-09 | `Temporal` es variable de escena, no global | Se reinicia sola en cada escena | Global con reseteo manual | Todos | vigente (riesgo: duplicación por escena) |
| D-006 | ≤2026-12-09 | Objetos todos globales | Duplicar escena no copia objetos | Objetos por escena | Escenas | vigente |
| D-007 | ≤2026-12-09 | `Core_Dano` único que resta integridad | Invulnerabilidad, multiplicadores y muerte en un solo lugar | Cada atacante resta vida | Core_Dano + atacantes | vigente |
| D-008 | ≤2026-12-09 | `Core_Spawn` único creador de enemigos, con una rama `Create` por tipo | Límites y registro de origen centralizados | Crear en cada sistema | Core_Spawn, Misiones, Encuentros | vigente (ver D-014) |
| D-009 | ≤2026-12-09 | `Mecha_Estadisticas` único cálculo de stats; fórmula aditiva con límites y penalización por peso | Evitar stats divergentes | Cálculo por sistema | Mecha_Estadisticas | vigente |
| D-010 | ≤2026-12-09 | Entrada unificada PC+táctil en `Combate_Jugador` G1 | Ningún sistema lee teclado/táctil directamente | Lectura dispersa | Combate_*, Controles_Tactiles | vigente |
| D-011 | ≤2026-12-09 | JS solo para multitouch | Lectura multitouch no cubierta de forma práctica por eventos | Eventos táctiles nativos | Controles_Tactiles | vigente; [?] revisar si hay alternativa nativa suficiente |
| D-012 | ≤2026-12-09 | Guardado solo del `Perfil`, formato versionado v1 con validación al cargar | Compatibilidad y robustez | Guardar estado completo | Sistema_Guardado | vigente |
| D-013 | 2026-12-11 | Documentación de trabajo en `CLAUDE.md`, `Docs/`, `AI_Workflow/`; `Documentacion/Claude.MD.txt` se conserva como histórico | Pedido de la Fase 0; no sobrescribir el brief | Reescribir `Documentacion/` | Docs | vigente |
| D-014 | 2026-12-11 | `CreateByName` existe en GDevelop; **no** se migra Core_Spawn por ahora | La rama por tipo funciona; migrar solo si añadir tipos se vuelve costoso | Migrar ya | Core_Spawn | pendiente |
| D-016 | 2026-12-11 | 3 ranuras (`Guardado.Ranura`, 0 = ninguna), claves Storage `Ranura_N`; carga al elegir ranura, no al arrancar; Perfil restaurado desde `Guardado.PerfilInicial` (JSON de `ToJSON(Perfil)` tomado una vez) antes de aplicar la ranura. Audio y opciones táctiles van DENTRO de cada ranura | Mínimo cambio sobre el formato v1 sin bump de versión; `JSONToVariableStructure` reconstruye la variable (verificado en GDJS `variable.ts`) | Clave `Opciones` global separada (más eventos de guardado); OPCIONES en el título | Sistema_Guardado, Menu_Titulo, Menu | vigente |
| D-015 | 2026-12-11 | Grupos `Grp_Enemigos` / `Grp_Unidades` duplicados | Migración a medias detectada | — | Grupos | pendiente (Fase 1.2) |

## D-017 a D-024 (vigentes, aprobadas por el usuario el 2026-12-24)
Decisión y motivo de cada una en `13_AUDITORIA_Y_PLAN.md` §7. D-020 reemplaza a D-014. D-022: el usuario creó el repositorio y su remoto en GitHub.

## D-025 a D-030 (2026-12-24, vigentes; tomadas con libertad dada por el usuario)
| ID | Decisión | Motivo |
|---|---|---|
| D-025 | `Combate_Misiones` G4 es el único que decide la victoria, según `Objetivo.Tipo` | Antes estaba en `Combate_Jugador` y solo servía para "mata a todos" |
| D-026 | `Core_Spawn` deja de ser el último enlace: `Sistema_Sonido` va detrás | Recoge los sonidos pedidos en el mismo fotograma; no cambia el juego |
| D-027 | Los efectos observan el estado; nadie se los pide | Un arma o enemigo nuevo tiene efectos sin tocar eventos |
| D-028 | Resistencias como delta en `ModDano` (0 = normal) | Una entrada que falta vale 0, así que solo se escribe lo distinto |
| D-029 | La alerta de un enemigo es permanente | Más simple y legible que olvidar al jugador; el alcance de detección baja para compensar |
| D-030 | 3 kits de reparación por misión (`E`) | El daño recibido no tenía respuesta; es el recurso de Armored Core 6 |

D-015 (grupos duplicados) queda resuelta: solo existe `Grp_Enemigos`.

## D-031 a D-038 (2026-12-24, segunda mejora; misma libertad)
| ID | Decisión | Motivo |
|---|---|---|
| D-031 | La interfaz se dibuja con una librería inmediata (`mcUI`) en vez de objetos por pantalla. Sustituye a D-011 (JS solo para multitáctil) | 10 pantallas con listas, comparaciones y ventanas; con objetos eran cientos de instancias y eventos |
| D-032 | Opciones fuera de la partida (Storage propio). Reemplaza esa parte de D-016 | Idioma, volumen y teclas son del jugador; así se ven en el título. Las partidas antiguas pasan su volumen la primera vez |
| D-033 | La traducción repite la ruta del dato y se aplica encima | Añadir un idioma es añadir una rama; nada más cambia |
| D-034 | Stats en una función de `mcMecha` que usan combate y taller | La comparación del taller no puede mentir; un `Mod_*` nuevo se toca en un sitio |
| D-035 | Resistencia por puntos: daño × 100 / (100 + puntos) | Nunca llega a inmunidad y suma bien entre piezas |
| D-036 | Altura como número por unidad y relieve por rectángulos (`Colina`, `Rampa`) | Se coloca y estira en el editor; no exige motor 3D ni otro mapa de colisiones |
| D-037 | Perfil sigue en versión 1: lo nuevo se añade y falta = valor inicial | Las partidas anteriores cargan sin migración |
| D-038 | Hangar y Tienda se unen en el Taller; se puede vender al 50 % | Comprar y montar eran dos viajes para una sola decisión |

## D-039 a D-046 (2026-12-24, tercera mejora; misma libertad)
| ID | Decisión | Motivo |
|---|---|---|
| D-039 | Una sola escena `Combate`; cada mapa es un diseño externo | `Temporal` y los Links estaban repetidos en cada escena; un mapa nuevo ya no toca eventos |
| D-040 | `Mod_*` pasa a `Mod{}` y `Res{}`, y `Datos.Enemigos` se agrupa en ramas iguales a las del objeto | El inicio del enemigo copia ramas enteras: un campo nuevo no exige eventos |
| D-041 | `Perfil.Progreso` no se divide | Rompería las partidas guardadas a cambio de orden interno |
| D-042 | El vuelo sustituye al planeo: pulsar en el aire vuela, soltar mantiene la altura, toque corto cae | Un solo botón, sirve en móvil |
| D-043 | Todo el terreno es una lista de zonas con `Nivel`; se retiran las colisiones de `Obstaculo` por eventos | Una única regla para andar, volar, balas y rutas; una caja baja se puede saltar |
| D-044 | La agilidad sale de la capacidad de carga que sobra | Montar ligero ya cuesta blindaje y daño; no hace falta otra estadística que equilibrar |
| D-045 | Las luces no proyectan sombra; un tejado tapa la luz de lo que está más abajo | Las sombras por luz cuestan mucho en móvil y con vista cenital apenas se notan |
| D-046 | El movimiento de cámara tiene su propia opción, de 0 a 100 | El zoom y los golpes marean a parte de los jugadores |
