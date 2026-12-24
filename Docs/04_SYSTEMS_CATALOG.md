# 04 — Catálogo de sistemas

Estados: **Implementado** · **Parcial** · **Pendiente** · **Experimental** · **Requiere auditoría**.
"Implementado" = lógica completa. El 2026-12-24 todo el conjunto se ejecutó en el motor real 5.6.288 con entradas simuladas (ver `07`); falta la prueba del usuario.
Tamaño = caracteres de la representación compacta de eventos (orientativo para decidir cuánto leer).
Todos los externos viven en `MechaCombat.json` → `externalEvents[name]`.

| Sistema (externo) | Estado | Responsabilidad | Lee | Escribe / produce | Enlazado en | Tam. |
|---|---|---|---|---|---|---|
| `Sistema_UI` | Implementado | Crea layouts externos por escena (`ConfigGame.UI.Layouts`, respaldo `Combate`) | ConfigGame.UI | instancias HUD/menú | Menu, mapas G1 (primero) | 1,4k |
| `Mecha_Estadisticas` | Implementado | **Único** cálculo de stats del mecha (al iniciar o con `Temporal.Mecha.Recalcular=1`) | Perfil.Mecha/Inventario, Datos.Componentes/Armas, ConfigGame | `Temporal.Mecha.Stats` | mapas G1 | 10k |
| `Escenario_Base` | Implementado | Inicio común de mapa: contexto, dimensiones, init jugador, solicitud Reintentar y suelo (dibujado una vez) | Escenario, Datos.Escenarios | Temporal.Partida, Temporal.Escenario | mapas G2 | 7,7k |
| `Opciones_Tactil` | Implementado | Botón AUTO/ACTIVADOS/OCULTOS | Flujo.Solicitud | Perfil.Opciones.Tactil, guardado | Menu G3, mapas G3 | 1,4k |
| `Menu_HangarTienda` | Implementado | Hangar (ciclar pieza por slot) y Tienda (categorías, compra) | Datos.Componentes, ConfigGame.Mecha/Tienda, Perfil | Perfil.Mecha/Inventario/Progreso, Textos | Menu G3 | 13k |
| `Controles_Tactiles` | Requiere auditoría | Twin-stick y botones táctiles (único bloque JS) | ConfigGame.Tactil, Perfil.Opciones | Temporal.Tactil, solicitud Pausa | mapas G4 | 4,9k |
| `Sistema_Estados` | Implementado | Máquina de estados de partida (bus `Flujo.Solicitud`), pausa, escala de tiempo, reloj | Flujo.Solicitud, ConfigGame.Tiempo | MenuEstado, `Temporal.Partida.Tiempo.*` | Menu G4, mapas G4 | 5,8k |
| `Combate_Jugador` | Implementado | Entrada unificada, estados del jugador, boost/energía, movimiento, apuntado con anticipo, orientación, kits de reparación | Temporal.Entrada/Tactil, Temporal.Mecha.Stats | Jugador_Mecha.*, Temporal.Entrada | mapas G4 | 17k |
| `Combate_Armas` | Implementado | Controlador único de las 2 armas; pide disparos; VFX manuales | Temporal.Mecha.Stats.Armas, Entrada | Temporal.Disparo.Cola, Temporal.Combate.Armas | mapas G4 | 5k |
| `Core_Enemigos` | Implementado | Init por datos, estabilidad/sobrecarga, estados, movimiento por modo, límites, ataques (Contacto/Disparo/Area/Rafaga), telegrafía | Datos.Enemigos, Grp_Enemigos | vars de objeto, Disparo.Cola, Dano.Cola | mapas G4 | 32k |
| `Sistema_Navegacion` | Implementado | Visión, alerta y rutas de enemigos (`mcNav`) | Obstaculo, jugador | `Percepcion.*` del objeto | mapas G4 | JS |
| `Core_Disparo` | Implementado | **Único** creador de proyectiles (ambos bandos): abanico, explosión y guiado por datos | Temporal.Disparo.Cola, Datos.Proyectiles | Proyectil/ProyectilEnemigo | mapas G4 | 4k |
| `Core_Proyectiles` | Implementado | Movimiento, alcance, límites, obstáculos, impactos por bando | Grp_Proyectiles | Dano.Cola, Impacto | mapas G4 | 4,3k |
| `Core_Dano` | Implementado | **Único** que resta integridad; muerte, efectos, estadísticas | Temporal.Combate.Dano.Cola, ConfigGame.Dano | Integridad, Estado, EnemigosEliminados, Derrota | mapas G4 | 8,8k |
| `Combate_Jefe` | Implementado (1 jefe) | Aparición por datos de piezas, patrulla, ventanas de vulnerabilidad, fases, cañones, muerte | Datos.Jefes, Escenario.Encuentro | Boss_*, Temporal.Jefe | mapas G4 | 25k |
| `Sistema_Efectos` | Implementado | Partículas, estelas, barras de vida, flechas (`mcFx`); solo observa | Datos.Efectos | FxPintor, Camara.Sacudida | mapas G4 | JS |
| `Sistema_Camara` | Implementado | Seguimiento, adelanto, zoom, sacudida, límites | ConfigGame.Camara | cámara | mapas G4 | 2k |
| `Core_Animacion` | Parcial | Animación por estado (datos) + placeholders de daño/muerte; animaciones reales vacías | Estado.Actual, ConfigGame.Animacion | Anim.*, opacidad | mapas G4 | 6,8k |
| `Combate_LockOn` | Implementado | Toggle Q, validación, objetivo más cercano, retícula | Entrada.Lock, Grp_Enemigos | Temporal.ObjetivoActual | mapas G4 | 3,4k |
| `MotorMenus` | Implementado | Menús data-driven (`MenuData[estado].Botones`), hover/click, audio UI | MenuData, Textos | Flujo.Solicitud | Menu G4, mapas G4 | 6,2k |
| `UI_HUD` | Implementado | Barras, textos, título de estado, panel de jefe | Temporal.*, Jugador_Mecha | HUD_* | mapas G4 | 23k |
| `Sistema_Transiciones` | Implementado | Fundido y cambio de escena; antibloqueo | Escenario.Transiciones.Solicitud | cambio de escena | Menu G4, mapas G4 | 6,2k |
| `Menu_Titulo` | Implementado (sin probar en GDevelop) | Título y selección/borrado de 3 ranuras; fija `Guardado.Ranura` | `Guardado`, `Ranuras` (var de escena Menu), `MenuData.Titulo/Ranuras` | Flujo.Solicitud, `MenuEstado`, `Guardado.Ranura/CargaHecha` | Menu G3 (tras Opciones_Tactil) | 5k |
| `Sistema_Guardado` | Implementado | Carga validada por ranura (al elegirla) y guardado por solicitud del `Perfil`; migra guardado antiguo a Ranura_1 | Guardado, Storage | Perfil, Storage | Menu G4, mapas G4 | 6,7k |
| `Sistema_Sonido` | Implementado | **Único** que reproduce audio (`mcSonido`) | Temporal.Sonido, Datos.Sonidos/Musica, Perfil.Audio | audio | las 3 escenas (último) | JS |
| `Opciones_Audio` | Implementado | Silencio, volumen de música y efectos, y sus textos | Flujo.Solicitud | Perfil.Audio, Textos | las 3 escenas G3 | 1,5k |
| `Combate_Misiones` | Implementado | Init de contrato, refuerzos → Core_Spawn, objetivo y victoria, rango y pago | Datos.Misiones, Escenario.Contrato | Spawn.Pendientes, Perfil.Progreso | mapas G4 | 4,6k |
| `Sistema_Encuentros` | Implementado | Activación de encuentros (Inicio/Tiempo/Dependencia/Evento), reintentos, bloqueo de victoria | Datos.Encuentros, Spawn.Resultados | Spawn.Pendientes, Temporal.Encuentros | mapas G4 | 26k |
| `Core_Spawn` | Implementado | **Único** creador de enemigos; límites; resultado por solicitud | Temporal.Spawn.Pendientes, Datos.Enemigos, PuntoSpawn | instancias, Spawn.Resultados | mapas G4 (último) | 15k |
| `00_LEEME_Arquitectura` | — | Hoja de documentación interna, no enlazada | — | — | — | 2,3k |
| Escena `Menu` (G2-G3) | Parcial | Init menú, contratos (eventos manuales por contrato), silencio, salir | Datos.Misiones, Perfil | Escenario.*, Transiciones | — | 7k |

## Sistemas pendientes (no existen)
Investigación/fabricación · Uso de Aleaciones/Datos · Arte/animaciones reales · Pooling (no justificado aún) · Más jefes · Selección de dificultad.

## Notas por estado
- `Sistema_Encuentros` mueve las oleadas de `CT_04`. Las misiones de prueba son `PRUEBA_SPAWN` y `PRUEBA_ENCUENTROS`, sin botón.
- **Requiere auditoría:** `Controles_Tactiles` — JS y comportamiento en móvil real sin verificar.
- **Parcial:** `Core_Animacion` sin animaciones reales.
