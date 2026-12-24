# 06 — Roadmap (fases y dependencias)

**Histórico.** Propuesta de plan que lo sustituye (2026-12-24, pendiente de aprobación): `13_AUDITORIA_Y_PLAN.md` §8-9. Plan anterior: `10_PLAN_SISTEMAS_BASE.md`.

Sin fechas ni prioridades definitivas: el orden dentro de cada fase lo decide el usuario. `→` = depende de.

## Fase 0 — Fundación documental ✅ (2026-12-11)
CLAUDE.md, Docs/, AI_Workflow/. Sin cambios en el juego.

## Fase 1 — Saneamiento mínimo (antes de crecer)
Pequeñas tareas independientes, cada una con su prueba manual:
1. Prueba manual completa del estado actual (`07_TESTING_PROTOCOL.md §Humo`) y registro de fallos reales. **Primero.**
2. Decidir el destino de `Grp_Unidades` vs `Grp_Enemigos` (completar migración o documentar que ambos se mantienen) → 1.
3. Eliminar datos de jefe redundantes (`Fase1`, `Fase2`, `UmbralFase2`, `Boss_Canon*.Fase2`) tras confirmar que nada los lee.
4. Corregir comentarios obsoletos (Combate_Jefe, Core_Spawn) para que la documentación interna no mienta.
5. Estrategia para `Temporal` duplicado en escenas (procedimiento de copia o verificación automática).

## Fase 2 — Sistemas fundamentales para la alfa
- Objetivos de misión data-driven (eliminar, sobrevivir X s, destruir objetivo) → 1.1. Sustituye la condición única de victoria.
- Menú de contratos 100 % por datos (quitar eventos `Contrato_CT_xx` manuales).
- Resultado de misión (pantalla de recompensas) → objetivos.
- Revisión de energía/consumo de piezas (qué pasa con `Stats.Consumo`).
- Validar móvil: `Controles_Tactiles` en dispositivo real + profiler.

## Fase 3 — Contenido de la alfa
→ Fase 2. Misiones reales (sustituir `CT_04`/`CT_05` de prueba por contenido), 2-3 mapas, más piezas con compromisos, armas con patrones nuevos, 1 jefe adicional, familias Apoyo/Élite (previstas).

## Fase 4 — Pulido
Arte pixel art y animaciones reales (`ConfigGame.Animacion` ya preparado), audio/música, feedback de impacto, legibilidad de telegrafías, balance, HUD final, accesibilidad básica.

## Fase 5 — Expansiones posteriores
Investigación y fabricación (Aleaciones/Datos), desbloqueos, más tipos de misión (escolta, defensa, infiltración…), dificultad, adaptación completa a Android/exportación.

## Dependencias clave
- Cualquier contenido nuevo de enemigos → regla de grupos (Fase 1.2).
- Nuevos tipos de misión → objetivos (Fase 2).
- Economía avanzada → formato de `Perfil` (subir `VersionActual` + migración).
