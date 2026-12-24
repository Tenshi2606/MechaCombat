# 00 — Visión general del proyecto

_Última verificación contra `MechaCombat.json`: 2026-12-11 (archivo del 2026-12-09 16:59, ~1,99 MB)._

## Identidad
- **Título:** Mecha Combat (`properties.name`), versión de proyecto `0.0.1`.
- **Género:** Action RPG / shooter de mechas por misiones, top-down 2D.
- **Referencia:** Armored Core VI — se toma la profundidad de ensamblaje, la gestión de energía/estabilidad y la estructura por contratos, no su contenido.
- **Motor:** GDevelop 5.6 build 288 (la última publicada al 2026-12 es 5.6.289).
- **Plataformas:** PC (inicial). Android (futuro; ya existen controles táctiles twin-stick y modo `Auto` que los muestra solo en móvil).
- **Resolución:** 1280×720, horizontal, escalado `nearest`, redondeo de píxeles, `adaptGameResolutionAtRuntime`.
- **Estilo previsto:** pixel art sci-fi industrial. **Hoy:** placeholders (sprites de 1-5 KB, figuras dibujadas con `PrimitiveDrawing`).

## Pilares de diseño
1. Personalización profunda (8 slots, peso/energía con consecuencias).
2. Combate táctico: movimiento y apuntado independientes, dos armas, lock-on, boost, estabilidad.
3. Progresión por contratos, créditos/materiales y desbloqueos.
4. Enemigos con funciones distintas y jefes con fases y piezas destructibles.
5. Arquitectura data-driven y modular que permita añadir contenido sin tocar motores.

## Alcance de la alfa (propuesta, no confirmada)
Bucle completo **Menú → Contrato → Combate → Recompensa → Hangar/Tienda → siguiente contrato**, con varias misiones, todas las familias de enemigos, 1-2 jefes, guardado estable y HUD legible. Ver `06_ROADMAP.md`.

## Estado actual verificado (inspección estática)
| Área | Estado |
|---|---|
| Menú principal, contratos, hangar (8 slots), tienda, opciones (sonido, táctil) | Implementado |
| Guardado/carga del `Perfil` en Storage con validación y versión de formato | Implementado |
| Jugador: movimiento con inercia, apuntado ratón/stick, boost, energía, estabilidad/tambaleo | Implementado |
| 2 armas (izq/der) con cadencia, munición, recarga, energía; lock-on | Implementado |
| 6 familias de enemigos data-driven, 4 modos de movimiento, 4 tipos de ataque | Implementado |
| Jefe de prueba con núcleo + 2 cañones, fases, ventanas de vulnerabilidad | Implementado (1 jefe) |
| Daño centralizado, spawn centralizado, encuentros por activación | Implementado |
| Misiones (5 contratos, 3 son de prueba técnica), recompensas | Parcial |
| Arte, animaciones reales, música | Pendiente (placeholders; `ConfigGame.Animacion.Estados.*.Anim` vacío) |
| Investigación, fabricación, materiales con uso | Pendiente |

**No se ejecutó el juego** en la Fase 0: el estado anterior proviene de leer eventos y datos. Ver riesgos en `02_ARCHITECTURE.md §7`.

## Controles (leídos de los eventos)
WASD mover · ratón apuntar · clic izq./der. arma izquierda/derecha · Espacio boost · Q lock-on · Esc/P pausa · táctil: stick izq. mover, stick der. apuntar, botones IZQ/DER/BOOST/LOCK/II.

## Documentación previa
- `Documentacion/Claude.MD.txt`: brief original del usuario (visión, reglas, arquitectura objetivo). Se conserva como histórico; sus ideas se recogen en `01_GAME_DESIGN.md` como diseño previsto.
- Hoja de eventos `00_LEEME_Arquitectura` dentro del JSON: documentación interna actualizada por sesiones anteriores. Coincide en lo esencial con el proyecto (discrepancias menores en `02_ARCHITECTURE.md §7`).
