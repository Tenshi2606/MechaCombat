# 15 · Plan de mejora: juego completo (2026-12-24)

**Aplicado. El plan vigente es `16_PLAN_COMBATE_AEREO.md`.**

Segundo plan, sobre `13`. Objetivo: que se vea y se juegue como un juego terminado, con Lost Signal como referencia de estructura (menú, opciones, base) sin copiar su código ni su identidad.

"Sistema para base" se interpretó de las dos formas: una **base de operaciones** que se mejora entre misiones y una **librería común** (`mcBase`) sobre la que se apoyan las demás.

## Aplicado
| Bloque | Qué hay ahora | Dónde se amplía |
|---|---|---|
| Menús | Motor propio con ratón, táctil y teclado; ventanas de confirmación; título, partidas, hangar, contratos, taller, base, opciones, pausa y resultados | `MenuData`, `Menu_Paneles` |
| Partidas | 3 ranuras con créditos, contratos, tiempo y fecha; CONTINUAR abre la última | `Sistema_Guardado` |
| Opciones | General, Vídeo, Sonido y Controles (teclas reasignables); son del juego, no de la partida | `ConfigGame.Opciones` |
| Idiomas | Español e inglés completos; cambia al momento | `Idiomas` |
| Mecha | 10 anclajes (2 de hombro opcionales), 42 piezas con dibujo propio, comparación antes de comprar, venta, pintura | `Datos.Componentes`, `ConfigGame.Mecha` |
| Resistencias | Cinética, explosiva, energía y cuerpo a cuerpo, en piezas y enemigos | `Res`, `ConfigGame.Dano` |
| Alturas | Salto, planeo, colinas, rampas, pisos, enemigos que saltan y drones que vuelan; las balas chocan con el terreno | objetos `Colina` y `Rampa`, `ConfigGame.Alturas` |
| Base | 6 instalaciones que se pagan con Aleaciones y Datos | `Datos.Instalaciones` |
| Contenido | `CT_07` y `CT_08`, mapa `Esc_03`, enemigos `Dron` y `Rival` | `Datos` |

## Siguiente (por orden)
1. **Prueba del usuario** (ruta corta de `07`): dificultad, sensación del salto y móvil real. Decide el resto.
2. Jefe que use alturas (plataformas o ataque de suelo que obligue a saltar).
3. Cuerpo a cuerpo de los rivales con `Datos.Armas` (hoy disparan y chocan).
4. Animación de piernas y arte definitivo: basta sustituir los PNG `mec_*` (128×128, mirando a la derecha, mismo centro).
5. Mando (gamepad): añadir su lectura en `Combate_Jugador` G1 y en `mcMenu.teclado`.
6. Expansiones de núcleo (escudo de emergencia, onda) y más jefes.
