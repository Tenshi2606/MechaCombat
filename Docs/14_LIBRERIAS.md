# 14 · Librerías JavaScript

Viven en eventos JavaScript de su externo y se registran en `runtimeScene.getGame()` con `version`. Se crean una vez; no guardan progreso. El estado del juego sigue en variables.

**Dependencias (solo hacia arriba, sin ciclos):** `mcBase` ← `mcIdioma`, `mcOpciones`, `mcUI`, `mcMecha`, `mcAlturas` ← `mcMenu`, `mcHud`, `mcNav`, `mcRelieve`, `mcCamara`, `mcLuz`. `mcFx` y `mcSonido` no dependen de nadie.

| Librería | Externo | Responsabilidad | Escribe |
|---|---|---|---|
| `mcBase` | `Sistema_Base` | Leer variables (`v`, `t`, `num`, `txt`), datos en caché (`leer`), textos (`T("Clave", ...)`), `suena` | nada |
| `mcIdioma` | `Sistema_Base` | Cambiar de idioma: aplica `Idiomas.Traducciones[cod]` sobre `Textos`, `Datos` y `ConfigGame` | textos visibles |
| `mcOpciones` | `Sistema_Base` | Cargar, cambiar, aplicar y guardar `Opciones` (Storage `MechaCombat/Opciones`) | `Opciones` |
| `mcUI` | `Sistema_Base` | Dibujo inmediato: `caja`, `rect`, `barra`, `texto`… sobre `PintorUI`, `TextoUI`, `TituloUI` | nada |
| `mcAlturas` | `Sistema_Base` (paso en `Sistema_Alturas`) | Terreno por niveles en rejilla, paredes, puentes, salto, vuelo, gravedad, altura de balas | `Altura.*`, posición al chocar |
| `mcRelieve` | `Sistema_Base` | Dibuja suelo, terreno y sombras del sol con los colores del bioma, una vez por mapa | nada |
| `mcCamara` | `Sistema_Camara` | Seguimiento, encuadre, zoom y golpes con vuelta suave | cámara |
| `mcLuz` | `Sistema_Luz` | Ambiente, faro y halos con altura; máximo 44 a la vez | capa `Luz` |
| `mcMecha` | `Mecha_Estadisticas` | Estadísticas (combate y comparador usan la misma función) y dibujo por piezas | `Temporal.Mecha.Stats` |
| `mcMenu` | `MotorMenus` | Navegación, foco, ventanas, confirmaciones | `Flujo.MenuEstado`, `Flujo.Solicitud` |
| paneles | `Menu_Paneles` | Pantallas con contenido propio | `Perfil` (compra, montaje, base) |
| `mcHud` | `UI_HUD` | HUD de combate; solo lee | nada |
| `mcNav` | `Sistema_Navegacion` | Visión, alerta y rutas, también en altura | `Percepcion.*` |
| `mcFx` | `Sistema_Efectos` | Partículas, estelas, polvo; máximo 350 | `Temporal.Camara.Sacudida` |
| `mcSonido` | `Sistema_Sonido` | Único que reproduce audio | pone a 0 lo pedido |

## Reglas
- Un evento JS nuevo empieza por `const game = runtimeScene.getGame();`.
- `mcBase.leer(ruta)` es una copia en caché: solo para datos que no cambian en partida (`Datos`, `ConfigGame`, `MenuData`, `Textos`). Para `Perfil` y `Temporal`, `v()` y `t()`.
- Al cambiar la forma de una librería, sube su `version`.
- El bloque de `Controles_Tactiles` no es una librería: solo publica `Temporal.Tactil`.
