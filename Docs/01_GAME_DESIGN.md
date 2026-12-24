# 01 — Diseño del juego

Leyenda: **[C]** confirmado (existe en el proyecto) · **[P]** previsto/pendiente (idea del brief `Documentacion/Claude.MD.txt`, sin implementar) · **[?]** sin decidir.

## Movimiento y combate
- [C] Movimiento en 8 direcciones normalizado, con aceleración/desaceleración (`ConfigGame.Movimiento`, modificado por piezas).
- [C] Apuntado independiente; el mecha gira hacia el punto de mira con suavizado (`RotacionSuavizado`, stat `Giro`).
- [C] Lock-on (Q): objetivo vivo más cercano dentro de `Stats.LockOn` (base `ConfigGame.LockOn.DistanciaMax` = 380); con lock el apuntado sigue al objetivo.
- [C] Dos armas con el mismo controlador; munición 0 = infinita.
- [P] Resistencias por tipo de daño (hoy `ConfigGame.Dano.Tipos.*.Mult` = 1 para todos).

## Energía
- [C] Barra `EnergiaMax` (base 100). Regenera `Regeneracion`/s tras `Recuperacion` s sin gasto. Boost cuesta `CosteBoost`; algunas armas consumen `CostoEnergia`.
- [C] El generador y otras piezas modifican máximo y regeneración. `Consumo` de piezas existe en datos.
- [?] Qué pasa si el consumo supera la producción (hoy solo se acumula `Stats.Consumo`; no se verificó penalización).

## Estabilidad (equivalente a ACS/stagger)
- [C] Jugador: los impactos llenan `Recursos.Estabilidad`; al llegar a `EstabilidadMax` → **tambaleo** (sin armas ni boost, velocidad ×0,25, invulnerabilidad breve). Regenera tras `RetrasoRegen`.
- [C] Enemigos: al llenarse → **sobrecarga** (`DuracionSobrecarga`): no se mueven ni atacan y reciben `MultDanoSobrecarga`× daño. Es la ventana de castigo principal.

## Vuelo táctico / Boost
- [C] Boost: velocidad `VelocidadBoost` durante `DuracionBoost`, cooldown, invulnerabilidad corta (`InvulnerabilidadBoost`), estela visual.
- [P] Vuelo/salto, boost sostenido, esquiva rápida (quick boost) diferenciada. No hay altura en el juego actual.

## Armamento
- [C] 3 armas en `Datos.Armas`: `AMETRALLADORA_01`, `RIFLE_01`, `CANON_PESADO_01`, con daño, impacto (estabilidad), cadencia, alcance, velocidad, dispersión, nº disparos, munición, recarga, energía, `Patron` (`Simple`).
- [C] Las armas se equipan como piezas de brazo (`ARM_*` → campo `Arma`).
- [P] Hombros, armas cuerpo a cuerpo, misiles con lock, patrones distintos de `Simple`, efectos especiales.

## Ensamblaje
- [C] 8 slots (`ConfigGame.Mecha.Slots`): Cabeza, Núcleo, BrazoIzquierdo, BrazoDerecho, Piernas, Generador, Propulsores, SistemaOperativo.
- [C] Fórmula: `StatFinal = Base(ConfigGame) + Σ Mod_*` con límites; el exceso de peso sobre la capacidad reduce velocidad y encarece el boost (`PenalizacionExceso`, `FactorPesoMin`). Solo cuentan piezas existentes, del tipo del slot y poseídas.
- [P] Multiplicadores (el brief propone `(Base+Σmod)×mult`; hoy no hay multiplicadores de pieza). Requisitos/compatibilidades especiales, referencias visuales por pieza.

## Piezas del mecha
- [C] 16 componentes: base de cada slot + variantes (`CAB_SENSOR_01`, `NUC_BLINDADO_01`, `PIE_LIGERAS_01`, `PIE_PESADAS_01`, `GEN_ALTA_CAPACIDAD_01`, `PRO_ALTO_IMPULSO_01`, `SO_REFLEJOS_01`, 3 brazos-arma). Cada una con `Peso`, `Precio`, `Consumo` y 13 `Mod_*`.
- [P] Más piezas con compromisos claros (regla de diseño: nada estrictamente mejor que otra).

## Enemigos
- [C] 6 familias (`Datos.Enemigos`): Explorador, Asalto, Artilleria, Tanque, Perseguidor, Estatico.
- [C] Modos de movimiento: `Estatico`, `Perseguir`, `Orbitar`, `MantenerDistancia`. Ataques: `Contacto`, `Disparo`, `Area` (telegrafiada), `Rafaga` (telegrafiada, abanico).
- [C] Máquina de estados común: Reposo → Activo → Atacando → Sobrecargado → Muriendo.
- [P] Familias de Apoyo y Élite; coordinación entre unidades.

## Jefes
- [C] `Jefe_Prueba` "CENTINELA BASTION": núcleo + cañón izq. (ráfaga) + cañón der. (área). Patrulla horizontal, ciclo Protegido→Aviso→Vulnerable del núcleo, cañones con vida propia (destruirlos acorta la protección), fase 2 al 50 % del núcleo, transición sin ataques.
- [P] Más jefes, ataques configurables por fase más ricos, piezas que cambian comportamiento al destruirse.

## Misiones
- [C] Contratos `CT_01`–`CT_05` con requisito previo, escenario, recompensas, refuerzos o encuentros, jefe opcional. Tipo usado: `Eliminacion`/`Jefe`.
- [C] Victoria: no quedan unidades vivas, ≥1 eliminada y 0 encuentros pendientes. Derrota: integridad del jugador a 0.
- [C] `CT_04` y `CT_05` son **misiones de prueba técnica** (puntos inexistentes, encuentros de prueba).
- [P] Tipos: defensa, recuperación, infiltración, escolta, supervivencia, cacería, asalto; objetivos secundarios.

## Progresión y economía
- [C] Recursos: Créditos, Aleaciones, Datos (`Perfil.Progreso`). Pago al ganar; repetir un contrato paga 50 %.
- [C] Tienda: compra con créditos de piezas con `Precio > 0`, una unidad por pieza.
- [P] Uso de Aleaciones y Datos (fabricación, investigación), desbloqueos por progreso, venta de piezas.
