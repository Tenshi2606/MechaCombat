# 16 · Combate aéreo, mapas con niveles, cámara y luz (2026-12-24)

Tercer plan, sobre `15`. Objetivo: pelear a varias alturas, que el montaje decida lo rápido que se juega y que añadir mapas sea cuestión de datos.

## Aplicado
| Bloque | Qué hay ahora | Dónde se amplía |
|---|---|---|
| Limpieza | Fuera misiones y encuentros de prueba, campos sin uso, 2 recursos y colisiones duplicadas; 4 escenas pasan a 2 | `08` D-039 a D-043 |
| Vuelo | Un botón: salta, vuela, mantiene altura y cae. Techo, subida y consumo dependen de las piezas | `ConfigGame.Alturas.Vuelo`, `Mod.Techo`, `Mod.ConsumoVuelo` |
| Enemigos aéreos | Dron, Duelista y Rival suben a buscarte; el resto apunta en altura | `Datos.Enemigos[].Altura.VueloMax` |
| Agilidad | La capacidad de carga libre da velocidad y esquivas más seguidas | `ConfigGame.Movimiento.Agil` |
| Mapas | Muros, colinas, edificios, puentes y rampas con nivel; 4 biomas; mapa de ciudad `Esc_04` y contrato `CT_09` | `11`, «Añadir un mapa» |
| Cámara | Encuadra al objetivo fijado, se aleja al subir y al correr, golpe breve al esquivar o caer | `ConfigGame.Camara`, opción Movimiento de cámara |
| Luz | Ambiente por bioma, faro, luces de propulsor, balas, explosiones y mapa, todas con altura | `Datos.Biomas[].Luz`, objeto `Luz` |

## Siguiente (por orden)
1. **Prueba del usuario** (ruta corta de `07`): sensación del vuelo, energía y dificultad de `CT_09`.
2. Jefe aéreo o de varios pisos: `Boss_Pieza` ya tiene `Altura`.
3. Rutas de enemigos por puentes (`12`, punto 17).
4. Terreno con efecto: vacío, agua, zonas de recarga (`12`, punto 18).
5. Lo que queda de `15`: cuerpo a cuerpo de rivales, arte definitivo, mando.
