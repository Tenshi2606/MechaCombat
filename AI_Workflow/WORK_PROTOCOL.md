# Protocolo de trabajo (obligatorio)

## Flujo por tarea
1. Leer `CLAUDE.md`.
2. Identificar tarea y alcance (si falta algo indispensable, preguntar; si no, elegir la lectura más probable y decirlo).
3. Abrir solo los docs pertinentes (tabla de `CLAUDE.md §7`).
4. Inspeccionar solo los externos/objetos/variables implicados (`TOKEN_EFFICIENCY.md §Comandos`).
5. Comprobar dependencias: quién produce y quién consume cada variable tocada (`05_DATA_DICTIONARY.md §Contratos`) y posición en el orden de Links.
6. Cambio importante (≥2 sistemas, datos persistentes, orden de Links, formato de guardado) → **plan breve y esperar aprobación**. Cambio pequeño y reversible → hacerlo y explicarlo.
7. `git status` limpio (Git es la copia de seguridad) → modificar solo lo necesario.
8. Validar: `python Herramientas/validar.py` (nivel 2 de `07_TESTING_PROTOCOL.md`) + lista de pruebas de nivel 3.
9. Actualizar docs afectados (catálogo, diccionario, decisiones, cabecera del externo).
10. Línea en `CHANGELOG.md`.
11. Informe conciso (formato abajo).

Tareas grandes: dividir en fases pequeñas con entrega verificable cada una. No adelantar fases no pedidas.

## Tipos de tarea
| Tipo | Escribe en el juego | Salida |
|---|---|---|
| Auditoría | No | Hallazgos con evidencia (externo, grupo, evento) |
| Diseño/plan | No | Plan + decisión en `08_DECISIONS_LOG.md` (pendiente) |
| Implementación | Sí, solo lo acordado | JSON modificado + validación + pruebas |
| Corrección de bug | Sí, mínimo | Causa raíz + cambio + regresión |
| Documentación | No | Docs actualizados |

## Reglas de edición del JSON
- Cerrar GDevelop antes (o avisar): el editor abierto puede sobrescribir los cambios.
- Un commit por tarea. No hacen falta copias `backup-*` nuevas; las antiguas no se borran sin permiso.
- Editar con script que cargue/escriba JSON (`ensure_ascii=False`, mismo indentado que el original). Nunca reescribir el archivo completo a mano.
- Usar los tipos internos de instrucción ya presentes en el proyecto o verificados en la referencia oficial (cada acción del wiki indica su "internal type").
- Mantener `Temporal` igual en `Esc_01` y `Esc_02`.
- Un nuevo objeto de unidad: copiar `Enemigo_Base`, añadir a los 3 grupos de unidades, entrada en `Datos.Enemigos`, rama `Create` en `Core_Spawn` si se crea dinámicamente.

## Validación: vocabulario obligatorio en informes
- "Inspeccionado" (leído), "Validado estructuralmente" (script nivel 2 OK), "Probado en GDevelop" (solo si el usuario lo confirmó). Nunca afirmar ejecución no realizada.

## Continuidad entre sesiones
- Al empezar: comparar fecha/tamaño de `MechaCombat.json` con la cabecera de `00_PROJECT_OVERVIEW.md`. Si cambió, revisar `CHANGELOG.md` y reinspeccionar solo los externos de la tarea.
- Al terminar: actualizar estado en `04_SYSTEMS_CATALOG.md`, decisiones, changelog y la fecha de verificación si se reauditó algo.
- Lo que el usuario decide y no está en el proyecto (preferencias, prioridades) va a `08_DECISIONS_LOG.md`.

## Formato del informe final
1. Resultado (1-2 líneas). 2. Cambios (externo/grupo/datos). 3. Validación hecha (nivel 1/2). 4. Pruebas manuales a realizar. 5. Riesgos / no comprobado. Sin pegar JSON.
