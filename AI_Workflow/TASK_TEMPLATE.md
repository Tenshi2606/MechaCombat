# Plantilla de tarea

Copiar, rellenar lo que se sepa y borrar lo que no aplique.

```
TAREA: <una frase con el resultado esperado>
TIPO: auditoría | diseño | implementación | corrección | documentación
SISTEMAS: <externos/datos implicados, si se conocen; ver Docs/04>
CONTEXTO: <qué pasa ahora / pasos para reproducir el bug>
ALCANCE:
  - Incluye: ...
  - No incluye: ...
RESTRICCIONES: <no tocar X, mantener compatibilidad de guardado, solo datos…>
CRITERIO DE ACEPTACIÓN: <qué debe verse en GDevelop para darlo por bueno>
PLAN PREVIO: sí (esperar aprobación) | no (hacer directamente si es pequeño)
SKILLS: gdevelop-expert + ponytail (por defecto) | caveman (solo respuestas)
```

Ejemplo:
```
TAREA: Añadir la familia de enemigos "Apoyo" que cura a aliados cercanos.
TIPO: implementación
SISTEMAS: Core_Enemigos, Core_Spawn, Datos.Enemigos, grupos de unidades
ALCANCE: incluye 1 tipo nuevo y su uso en un refuerzo de CT_02; no incluye arte.
RESTRICCIONES: la curación no resta/suma integridad fuera de Core_Dano (proponer contrato).
CRITERIO: en CT_02 el Apoyo aparece, cura a un Tanque herido y muere normalmente.
PLAN PREVIO: sí
```
