# 10 — Plan de implementación: sistemas base para la alfa

_2026-12-11. Basado en la auditoría estática de la Fase 0. Cada paso es pequeño, se prueba en GDevelop y se registra en `AI_Workflow/CHANGELOG.md` antes de pasar al siguiente._

## 1. Qué sirve hoy y si escala

| Sistema | ¿Sirve? | ¿Escala? | Qué lo frena |
|---|---|---|---|
| **Enemigos** (`Core_Enemigos`, `Core_Spawn`, `Datos.Enemigos`) | Sí | **Sí** | Un tipo nuevo = datos + objeto copiado + una rama `Create` en `Core_Spawn`. La rama sobra si se usa `CreateByName`. |
| **Daño / proyectiles / disparo** | Sí | **Sí** | Nada relevante. No tocar. |
| **Piezas del mecha** (`Mecha_Estadisticas`, hangar, tienda) | Sí | **Sí** | Una pieza nueva = una entrada en `Datos.Componentes`. Faltan multiplicadores y penalización por consumo, pero no son necesarios para la alfa. |
| **Jefes por piezas** (`Combate_Jefe`) | Sí, para 1 jefe | **A medias** | Hay 1 objeto de GDevelop por pieza (`Boss_Nucleo`, `Boss_CanonIzq`, `Boss_CanonDer`), con su rama `Create`. La caché (G2) y el HUD usan rutas fijas a esas 3 piezas. Las reglas solo conocen dos roles: `Nucleo` y `Canon`. El núcleo solo se abre por **tiempo** (un ciclo), nunca por romper piezas. **Hoy no se puede hacer un jefe puzzle sin escribir eventos nuevos.** |
| **Misiones** | Sí | A medias | La única condición de victoria es eliminar todo. No hay objetivos. Cada contrato necesita un evento manual en `Menu`. |
| **Menú y guardado** | Sí | **No para lo que pides** | Hay una sola partida, que se carga sola al arrancar, y se entra directo al menú de juego. No hay pantalla de título ni ranuras. |

Conclusión: la base de combate es sólida y no hay que rehacerla. Lo que hay que construir es **(A) el título con ranuras de guardado** y **(B) los jefes por piezas genéricos con reglas de puzzle**. Lo demás son ajustes pequeños.

## 2. Fases

### Fase 1 — Prueba de humo y saneamiento mínimo
1. **Usuario:** hacer la prueba de humo de `07_TESTING_PROTOCOL.md` y reportar fallos.
2. Unificar los grupos: añadir a `Grp_Unidades` lo que falte y pasar los usos de `Grp_Enemigos` a `Grp_Unidades`, o documentar los dos grupos como equivalentes. Se decide con el resultado del punto 1.
3. Quitar los datos de jefe que nada lee (`Fase1`, `Fase2`, `UmbralFase2`, `Boss_Canon*.Fase2`) y corregir los comentarios obsoletos.
**Prueba:** humo completo y `CT_03` (jefe).

### Fase 2 — Pantalla de título y ranuras de guardado  ✅ implementada 2026-12-11 (pendiente prueba en GDevelop)
_Cambio respecto al plan: audio y controles táctiles se guardan **dentro de cada ranura** (no en clave global) y el título no tiene OPCIONES; se accede a ellas desde el menú principal._
Decisiones por defecto (se pueden cambiar): **3 ranuras**, autoguardado en los mismos momentos que hoy (compra, equipo, opciones, victoria) y sin guardado manual a mitad de una misión.
1. El estado inicial de `Menu` pasa a `Titulo`, con los botones CONTINUAR, NUEVA PARTIDA, CARGAR, OPCIONES y SALIR. Solo es una entrada nueva en `MenuData` y en `Textos`, porque `MotorMenus` ya renderiza a partir de datos.
2. Estado `Ranuras`: muestra 3 botones con un resumen de cada partida (créditos y contratos completados) más BORRAR y VOLVER.
3. `Sistema_Guardado`:
   - La clave de Storage pasa de `"Progreso"` a `"Ranura_" + Guardado.Ranura`.
   - La carga deja de hacerse al arrancar y se hace al elegir una ranura (se pone `CargaHecha = 0`).
   - Los ajustes globales (audio, táctil) se separan en su propia clave `"Opciones"`.
4. Partida nueva = restaurar `Perfil` a sus valores iniciales. Para eso se guarda una copia, `Datos.PerfilInicial`, y se copia con `ToJSON` → `JSONToVariableStructure2`.
5. **Migración:** si existe la clave antigua `"Progreso"`, se copia a `Ranura_1` una sola vez. Las partidas actuales no se pierden.
**Prueba:** crear 2 partidas distintas, cerrar y reabrir, comprobar que no se mezclan, borrar una, y comprobar que la partida antigua aparece en la ranura 1.

### Fase 3 — Jefes por piezas genéricos (base de los jefes puzzle)
> **Estado 2026-12-11: aplicada (N1+N2, falta N3).** Implementación real y diferencias con este plan en `Docs/11_GUIA_CONTENIDO.md`: el núcleo usa siempre el ciclo y además es inmune mientras viva una pieza con `Escudo = 1` (no hay campo `Nucleo.Proteccion`); efectos implementados: `AbrirNucleo`, `ReducirProteccion`, `Ralentizar`, más `Mensaje`. `CambiarFase`, `ActivarPieza` y `DesactivarAtaque` no se hicieron (al destruirse la pieza ya deja de atacar). La pieza usa el sprite de `Boss_Nucleo` (renombrado); el aspecto sale de `Escala` y `Tinte` del Tipo, sin campo `Animacion`.
**3a. Pieza genérica, sin cambiar el comportamiento**
- Un solo objeto `Boss_Pieza`, copia de `Enemigo_Base`, con una animación por aspecto. `Datos.Jefes[ID].Partes[Slot]` indica `Tipo` (datos de combate) y `Animacion` (aspecto).
- La creación pasa a ser una sola rama. La caché G2 y el panel del HUD recorren `Temporal.Jefe.Partes` en bucle, sin rutas fijas.
- `Jefe_Prueba` se migra a este formato.
- **Prueba:** `CT_03` debe comportarse igual que antes.

**3b. Reglas de pieza por datos (el puzzle)**
- `Datos.Jefes[ID].Nucleo.Proteccion` admite dos valores:
  - `"Ciclo"`: el comportamiento actual.
  - `"Piezas"`: el núcleo es invulnerable mientras quede viva alguna pieza con `Escudo = 1`.
- `Partes[Slot].AlDestruir`: lista de efectos de un catálogo pequeño y cerrado: `AbrirNucleo`, `ReducirProteccion`, `CambiarFase`, `ActivarPieza`, `RalentizarJefe`, `DesactivarAtaque`.
- Sigue siendo `Core_Dano` quien aplica el daño. Las reglas solo cambian `MultDanoRecibido` y el estado de las piezas.
- **Prueba:** con un jefe de datos nuevo, "Mecha Fortaleza" (piernas + 2 brazos-arma + generador-escudo + núcleo), comprobar que:
  - Romper las piernas lo ralentiza.
  - Romper un brazo apaga su arma.
  - Romper el generador abre el núcleo.

**3c. Mecha enemigo como jefe**
- Es el caso de 3b con piezas que imitan las del jugador. No hace falta un sistema aparte: solo datos y sprites.

### Fase 4 — Misiones con objetivos
- `Datos.Misiones[ID].Objetivo`: `EliminarTodo` (comportamiento actual), `DestruirJefe` o `Sobrevivir` (segundos).
- La condición de victoria de `Combate_Jugador` G9 pasa a leer el objetivo.
- El menú de contratos se genera desde los datos y desaparecen los eventos `Contrato_CT_xx` manuales.

### Fase 5 — Contenido de la alfa (solo datos, si las fases 2-4 funcionan)
- `CreateByName` en `Core_Spawn` para que un enemigo nuevo sea solo datos y un objeto.
- 2-3 jefes nuevos, más piezas con compromisos claros y contratos reales en lugar de `CT_04`/`CT_05`.

## 3. Lo que queda fuera a propósito
Investigación y fabricación, multiplicadores de piezas, pooling, behaviors o extensiones nuevas, guardado a mitad de misión, más de 3 ranuras. Se añaden cuando haya una razón concreta.

## 4. Riesgos
- Fase 2 cambia dónde se guarda la partida. Sin la migración del paso 5, el usuario perdería su progreso actual.
- Fase 3a toca creación, caché y HUD del jefe a la vez. Se hace en un solo paso y se compara con `CT_03` antes y después.
- Ninguna fase se da por terminada sin la prueba en GDevelop del usuario.
