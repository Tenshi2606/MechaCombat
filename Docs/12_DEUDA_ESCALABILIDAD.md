# 12 · Lo que todavía NO es escalable (para pulir)

Ordenado por impacto. Cada punto dice dónde está y qué cuesta hoy añadir algo.

1. ~~**Estadísticas del mecha con lista fija**~~ Resuelto 2026-12-24 (`mcMecha`). Antes (`Mecha_Estadisticas`): Cada `Mod_*` nuevo exige tocar 3 sitios (reset, suma, fórmula final) y cada campo de arma se copia uno a uno a `Temporal.Mecha.Stats.Armas`. Arreglo: recorrer los `Mod_*` del componente con ForEachChildVariable y leer el arma por `Stats.Armas.<Lado>.Id` (ya existe) en vez de copiar campos.
2. ~~**Teclas fijas**~~ Resuelto 2026-12-24 (Opciones > Controles). Antes: (`Combate_Jugador` G1: W/A/S/D, Space, Q, ratón). No se pueden reasignar. Arreglo: `ConfigGame.Controles` con la tecla de cada acción.
3. ~~**`Temporal` duplicado a mano** en cada mapa~~ Resuelto 2026-12-24 (una sola escena `Combate`; los mapas son diseños externos).
4. ~~**HUD con coordenadas fijas y un evento por estado**~~ Resuelto 2026-12-24 (`mcHud`). Antes: (`UI_HUD` G1-G2): barras en píxeles fijos y textos repetidos por condición. Arreglo: tabla de estados → texto/color en datos.
5. ~~**Textos de interfaz en los eventos**~~ Resuelto 2026-12-24 (`Textos` + `Idiomas`). Antes: (HUD y avisos del jefe), no en `Textos`. Impide traducir.
6. ~~**Sonidos con ruta fija** en eventos (`assets/boost.wav`…). Arreglo: `ConfigGame.Sonidos.<Evento>`.~~ Resuelto 2026-12-24.
7. ~~**Armas de fuego del jugador ignoran `NumDisparos`, `Dispersion` y `Patron`** (solo los enemigos los usan). Escopetas o ráfagas del jugador requieren tocar `Combate_Armas`/`Core_Disparo`.~~ Resuelto 2026-12-24.
8. ~~**Botones de contrato a mano**~~ Resuelto 2026-12-24 (`MenuData.Contratos.Lista`). Antes: en `MenuData.Contratos.Botones`; podrían generarse desde `Datos.Misiones`.
9. **Las piezas de jefe no se tambalean** (`Combate_Jefe` G2 pone su estabilidad a 0 cada fotograma). El tambaleo de jefes de AC6 necesitaría una regla por datos.
10. ~~**Un solo sprite para todas las piezas de jefe** y **VFX del tajo** hecho con 7 `Impacto`: falta arte y un campo de animación por pieza/arma.~~ Resuelto 2026-12-24.
11. **Cuerpo a cuerpo solo para el jugador.** Los enemigos usan `Ataque.Tipo = Contacto`, no `Datos.Armas`.
12. **Colores de estado fijos** (tinte de sobrecarga enemiga `255;140;60`, colores del HUD).
13. **Los enemigos calculan la ruta como si todos midieran unos 26 px** (`mcNav`): uno grande puede rozar esquinas estrechas. Cambiar si un mapa futuro tiene pasillos de menos de 64 px.
14. **La base enseña 6 instalaciones** en una rejilla fija (`PAN.base`). Con más hace falta desplazamiento, como en las listas del taller.
15. **El relieve son rectángulos.** La consulta ya va por rejilla y no crece con el mapa. No hay formas inclinadas ni redondas.
17. **Los enemigos de suelo no planean rutas por puentes ni plataformas**: van por debajo o por rampas. Importa si un mapa obliga a perseguir de azotea en azotea.
18. **No hay vacíos ni caídas mortales.** Haría falta un tipo de terreno con efecto propio en `mcAlturas`.
16. **El mecha por piezas no tiene fotogramas**: las piernas giran con el movimiento, no caminan.
