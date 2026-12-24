# 04 — Catálogo de sistemas

Estados: **Implementado** · **Parcial** · **Pendiente** · **Experimental** · **Requiere auditoría**.
"Implementado" = lógica completa. El 2026-12-24 todo el conjunto se ejecutó en el motor real 5.6.288 con entradas simuladas (ver `07`); falta la prueba del usuario.
Tamaño = caracteres de la representación compacta de eventos (orientativo para decidir cuánto leer).
Todos los externos viven en `MechaCombat.json` → `externalEvents[name]`.

| Sistema (externo) | Estado | Responsabilidad | Lee | Escribe / produce | Enlazado en | Tam. |
|---|---|---|---|---|---|---|
| `Sistema_UI` | Implementado | Crea layouts externos por escena (`ConfigGame.UI.Layouts`, respaldo `Combate`) | ConfigGame.UI | instancias HUD/menú | Menu, Combate G1 (primero) | 1,4k |
| `Sistema_Base` | Implementado | Librerías comunes: `mcBase`, `mcIdioma`, `mcOpciones`, `mcUI`, `mcAlturas`, `mcRelieve` | Textos, Idiomas, Opciones, ConfigGame | Opciones (Storage), textos del idioma | todas G1 | JS |
| `Mecha_Estadisticas` | Implementado | **Único** cálculo de stats: piezas + base + penalización por peso; resistencias; dibujo por piezas (`mcMecha`) | Perfil.Mecha/Base/Inventario, Datos.Componentes/Armas/Instalaciones | `Temporal.Mecha.Stats` | todas G1 | JS |
| `Sistema_Alturas` | Implementado | **Único** dueño de `Altura.*`: salto, vuelo, terreno por niveles, paredes, puentes, altura de balas, sombras | ConfigGame.Alturas, Datos.Terreno, Datos.Enemigos[].Altura | Altura.*, posición al chocar | Combate G4 | JS |
| `MotorMenus` | Implementado | Motor de menús (`mcMenu`) y presentador de la interfaz | MenuData, Textos | MenuEstado, Flujo.Solicitud | todas G4 | JS |
| `Menu_Paneles` | Implementado | Título, partidas, opciones, hangar, contratos, taller, base y resultados | Perfil, Datos, Opciones | Perfil, Guardado.Ranura | dentro de MotorMenus | JS |
| `UI_HUD` | Implementado | HUD de combate (`mcHud`), solo lee | Temporal.* | — | Combate G4 (antes de MotorMenus) | JS |
| `Escenario_Base` | Implementado | Inicio común de mapa: contexto, dimensiones, init jugador, carga del mapa y solicitud Reintentar | Escenario, Datos.Escenarios | Temporal.Partida, Temporal.Escenario | Combate G2 | 7,7k |
| `Controles_Tactiles` | Requiere auditoría | Twin-stick y botones táctiles (único bloque JS) | ConfigGame.Tactil, Opciones.Tactil | Temporal.Tactil, solicitud Pausa | Combate G4 | 4,9k |
| `Sistema_Estados` | Implementado | Máquina de estados de partida (bus `Flujo.Solicitud`), pausa, escala de tiempo, reloj | Flujo.Solicitud, ConfigGame.Tiempo | MenuEstado, `Temporal.Partida.Tiempo.*` | Menu G4, Combate G4 | 5,8k |
| `Combate_Jugador` | Implementado | Entrada unificada, estados del jugador, boost/energía, movimiento, apuntado con anticipo, orientación, kits de reparación | Temporal.Entrada/Tactil, Temporal.Mecha.Stats | Jugador_Mecha.*, Temporal.Entrada | Combate G4 | 17k |
| `Combate_Armas` | Implementado | Controlador único de las 2 armas; pide disparos; VFX manuales | Temporal.Mecha.Stats.Armas, Entrada | Temporal.Disparo.Cola, Temporal.Combate.Armas | Combate G4 | 5k |
| `Core_Enemigos` | Implementado | Init por datos, estabilidad/sobrecarga, estados, movimiento por modo, límites, ataques (Contacto/Disparo/Area/Rafaga), telegrafía | Datos.Enemigos, Grp_Enemigos | vars de objeto, Disparo.Cola, Dano.Cola | Combate G4 | 32k |
| `Sistema_Navegacion` | Implementado | Visión, alerta y rutas de enemigos (`mcNav`) | `mcAlturas`, jugador | `Percepcion.*` del objeto | Combate G4 | JS |
| `Core_Disparo` | Implementado | **Único** creador de proyectiles (ambos bandos): abanico, explosión y guiado por datos | Temporal.Disparo.Cola, Datos.Proyectiles | Proyectil/ProyectilEnemigo | Combate G4 | 4k |
| `Core_Proyectiles` | Implementado | Movimiento, alcance, límites, obstáculos, impactos por bando | Grp_Proyectiles | Dano.Cola, Impacto | Combate G4 | 4,3k |
| `Core_Dano` | Implementado | **Único** que resta integridad; muerte, efectos, estadísticas | Temporal.Combate.Dano.Cola, ConfigGame.Dano | Integridad, Estado, EnemigosEliminados, Derrota | Combate G4 | 8,8k |
| `Combate_Jefe` | Implementado (1 jefe) | Aparición por datos de piezas, patrulla, ventanas de vulnerabilidad, fases, cañones, muerte | Datos.Jefes, Escenario.Encuentro | Boss_*, Temporal.Jefe | Combate G4 | 25k |
| `Sistema_Efectos` | Implementado | Partículas, estelas, barras de vida, flechas (`mcFx`); solo observa | Datos.Efectos | FxPintor, Camara.Sacudida | Combate G4 | JS |
| `Sistema_Camara` | Implementado | **Único** que mueve la cámara (`mcCamara`): seguimiento, encuadre del objetivo, zoom por altura y velocidad, golpes, sacudida, límites | ConfigGame.Camara, Opciones.{Zoom, Dinamica, Sacudida} | cámara | Combate G4 | JS |
| `Sistema_Luz` | Implementado | Iluminación por altura (`mcLuz`): ambiente del bioma, faro, halos; solo observa | Datos.Biomas, ConfigGame.Luz, objetos `Luz`, Opciones.Iluminacion | capa `Luz` | Combate G4 | JS |
| `Core_Animacion` | Parcial | Animación por estado (datos) + placeholders de daño/muerte; animaciones reales vacías | Estado.Actual, ConfigGame.Animacion | Anim.*, opacidad | Combate G4 | 6,8k |
| `Combate_LockOn` | Implementado | Toggle Q, validación, objetivo más cercano, retícula | Entrada.Lock, Grp_Enemigos | Temporal.ObjetivoActual | Combate G4 | 3,4k |
| `Sistema_Transiciones` | Implementado | Fundido y cambio de escena; antibloqueo | Escenario.Transiciones.Solicitud | cambio de escena | Menu G4, Combate G4 | 6,2k |
| `Sistema_Guardado` | Implementado | Carga validada por ranura (al elegirla) y guardado por solicitud del `Perfil`; migra guardado antiguo a Ranura_1 | Guardado, Storage | Perfil, Storage | Menu G4, Combate G4 | 6,7k |
| `Sistema_Sonido` | Implementado | **Único** que reproduce audio (`mcSonido`) | Temporal.Sonido, Datos.Sonidos/Musica, Opciones | audio | las 2 escenas (último) | JS |
| `Combate_Misiones` | Implementado | Init de contrato, refuerzos → Core_Spawn, objetivo y victoria, rango y pago | Datos.Misiones, Escenario.Contrato | Spawn.Pendientes, Perfil.Progreso | Combate G4 | 4,6k |
| `Sistema_Encuentros` | Implementado | Activación de encuentros (Inicio/Tiempo/Dependencia/Evento), reintentos, bloqueo de victoria | Datos.Encuentros, Spawn.Resultados | Spawn.Pendientes, Temporal.Encuentros | Combate G4 | 26k |
| `Core_Spawn` | Implementado | **Único** creador de enemigos; límites; resultado por solicitud | Temporal.Spawn.Pendientes, Datos.Enemigos, PuntoSpawn | instancias, Spawn.Resultados | Combate G4 (último) | 15k |
| `00_LEEME_Arquitectura` | — | Hoja de documentación interna, no enlazada | — | — | — | 2,3k |
| Escena `Menu` (G2-G3) | Parcial | Init del menú, lanzar contratos (`Contrato_<ID>`), salir | Datos.Misiones, Perfil | Escenario.*, Transiciones | — | 7k |

## Sistemas pendientes (no existen)
Arte/animaciones definitivas · Mando · Pooling (no justificado aún) · Más jefes · Selección de dificultad.

## Notas por estado
- `Sistema_Encuentros` mueve las oleadas de `CT_04`.
- **Requiere auditoría:** `Controles_Tactiles` — JS y comportamiento en móvil real sin verificar.
- **Parcial:** `Core_Animacion` sin animaciones reales.
