# 13 · Auditoría comparativa y plan de evolución (Fase 0)

> El plan vigente es `15_PLAN_MEJORA.md`. Este documento queda como auditoría y motivo de las decisiones D-017 a D-024.

Fecha: 2026-12-24. Estado: **aprobado por el usuario el 2026-12-24**. Las secciones 1 a 5 describen el proyecto en esa fecha.

**Alcance de la evidencia.** Todo sale de leer el JSON (GDevelop 5.6 build 288) y los documentos, más scripts de solo lectura. Nada se ha ejecutado en GDevelop. Cada problema indica su nivel: **[L]** leído en los eventos, **[H]** hipótesis que hay que reproducir en el motor.

## 0. Resumen

1. MechaCombat tiene una base mejor que la de un prototipo normal: sistemas con un único dueño, comunicación por colas y contenido en datos. **Se evoluciona, no se reescribe.**
2. Lo que impide que sea un juego completo no es la arquitectura. Faltan objetivos de misión, IA que vea y navegue, armas con variedad real, resultados y progresión, y audio.
3. Lost Signal aporta tres cosas: patrones (datos, un dueño por sistema, presentación separada), herramientas (validadores y generadores) y método (ADR y guía de contenido). También sirve de advertencia: tiene muchísimo sistema simulado y sin probar en el motor.
4. Riesgo principal hoy: **no hay Git** y las fases 3 y 4 siguen sin prueba real. Por eso la primera tarea es la red de seguridad.

## 1. Auditoría de MechaCombat

### 1.1 Estructura
| Elemento | Medida |
|---|---|
| Escenas | `Menu`, `Esc_01` (1600x1200), `Esc_02` (1280x1000) |
| Eventos externos | 25 (24 de lógica y una hoja LEEME). Los mayores: `Core_Enemigos`, `Combate_Jefe`, `Combate_Jugador`, `Sistema_Encuentros`, `UI_HUD` |
| Eventos | 479 estándar, 79 bucles y **1 bloque JavaScript** (multitoque) |
| Objetos | 36 globales, 4 grupos, 0 comportamientos, 0 extensiones |
| Variables globales | `ConfigGame`, `Datos`, `Perfil`, `Guardado`, `Escenario`, `MenuData`, `Textos`; `Temporal` es de escena |
| Recursos | 24: sprites provisionales de 24-32 px y pocos sonidos; sin música |
| Contenido | 4 armas, 17 componentes en 8 huecos, 6 enemigos, 2 jefes, 4 misiones accesibles (`CT_01`, `02`, `03`, `06`) |

### 1.2 Lo que está bien y se conserva
- Dueños únicos: daño (`Core_Dano`), creación de enemigos (`Core_Spawn`), disparo (`Core_Disparo`), estadísticas (`Mecha_Estadisticas`), flujo (`Sistema_Estados`) y guardado (`Sistema_Guardado`).
- Colas en `Temporal` y orden de Links como contrato escrito.
- Guardado versionado, con validación, copia si está dañado y migración.
- Jefes por piezas y contratos definidos solo con datos. Menús por datos.

### 1.3 Estado por bloque
✅ sólido · ◐ parcial · ☐ no existe

| Bloque | Existe | Falta o hay que corregir |
|---|---|---|
| **A Núcleo** ◐ | Flujo, transiciones, configuración, guardado con 3 ranuras | `Temporal` duplicado en 2 escenas, sin validador, sin Git |
| **B Combate** ◐ | Daño en cola, cadencia, munición, recarga automática, energía, tambaleo, cuerpo a cuerpo, boost | Resistencias, explosiones de área, patrones de disparo del jugador, habilidades, recarga manual |
| **C Mechas** ◐ | 8 huecos, peso, estadísticas, tienda | Listas fijas en `Mecha_Estadisticas`, desbloqueos, builds guardadas, más piezas con compromisos |
| **D IA** ◐ | Estados básicos, ataques telegrafiados, jefes con fases | Línea de visión, navegación, separación, alerta al ser herido, perfiles por datos |
| **E Misiones** ◐ | Contratos por datos; motor de oleadas (`Sistema_Encuentros`) **sin usar en ninguna misión accesible** | Objetivos, refuerzos en misión, resultados |
| **F Interfaz** ◐ | Título, ranuras, contratos, hangar/tienda, HUD, pausa, victoria y derrota | Hangar cómodo, pantalla de resultados, continuar a la siguiente misión, HUD por datos |
| **G Presentación** ◐ | Impacto, explosión, estela, sonidos | Efectos y sonido por nombre con límites, cámara (seguimiento suave, vibración), música |
| **H Generales** ◐ | Créditos y recompensas, silencio, opciones táctiles | Controles reasignables, volúmenes, opciones gráficas, tutorial, panel de depuración |

## 2. Auditoría técnica de Lost Signal
Referencia: carpeta hermana, commit `b6f5956`, GDevelop 5.7 build 290, árbol limpio.

| Aspecto | Qué hace | Juicio |
|---|---|---|
| Capas de estado | Definiciones, Perfil, Expedición y Presentación separados (ADR-002) | Muy bueno. MechaCombat ya tiene el equivalente |
| Librerías | 48 `ls*` en JavaScript, cada una con creador, versión y contrato | Buenas responsabilidades. La cantidad responde a su género, no a una norma |
| Peso del código | Unos 830 KB de JavaScript en 97 bloques; el mayor, 52 KB | Potente, pero difícil de seguir en el editor |
| Datos | `DatosGame`, leído una vez por `lsDatos` | Muy bueno para JavaScript; innecesario con eventos nativos |
| Combate | Entrada única de daño; balas comprobadas por tramo (ADR-042) | Concepto útil cuando haya proyectiles rápidos |
| IA | `lsIA` (percepción, estados y perfiles) y `lsNav` (único que ordena moverse) | El mejor modelo para la IA de MechaCombat |
| Jefes | Patrones con aviso, acción y descanso (ADR-101) | Encaja con mechas. Es sobre todo un criterio de diseño |
| Efectos, sonido, cámara | Una entrada para cada uno, por nombre, con topes y prioridad | Reutilizable casi tal cual como idea |
| Herramientas | 4 validadores, `sim.js`, generadores de contenido | Lo más valioso. Ejecuté los 4 validadores y la simulación: sin errores |
| Documentación | ADR, contratos, guía "quiero añadir X", lista única de tareas | Método excelente; volumen excesivo (`CLAUDE.md` de 32 KB) |

**Lo que no hay que imitar.** Casi todo desde su fase 97 está simulado y sin probar en el motor; su propia documentación lo llama el riesgo mayor. Tampoco interesan sus sistemas de género: inventario en rejilla, botín, extracción, mapas infinitos, visión y niebla, red, fabricación o supervivencia.

## 3. Comparación

| Tema | MechaCombat | Lost Signal | Decisión para MechaCombat |
|---|---|---|---|
| Lógica | Eventos nativos | Mayoría JavaScript | Eventos; JavaScript solo donde hay geometría o algoritmo |
| Comunicación | Colas de variables | Llamadas a librerías | Mantener colas |
| Orden | Links como contrato | Igual, comprobado por script | Mantener y comprobarlo con script |
| Contenido | Datos; enemigos y HUD a medias | Datos y generadores | Terminar de pasar a datos lo que se repite |
| Añadir enemigo | Objeto, grupos y rama en `Core_Spawn` | Objeto, datos y script | Un objeto genérico más datos, como `Boss_Pieza` |
| Pruebas | Manuales | Validadores, simulación y manuales | Validador estático y ruta corta de prueba en el motor |
| Historial | 3 copias JSON | Git y PR | Git |

La simulación de Lost Signal (`sim.js`) funciona porque su lógica está en JavaScript. **No es trasladable** mientras la de MechaCombat esté en eventos, y no merece la pena reescribir los eventos para conseguirla.

## 4. Qué reutilizar conceptualmente

| Idea | Cuándo | Cómo |
|---|---|---|
| Validadores que rechazan referencias rotas | Ya, Fase 1 | `Herramientas/validar.py`, un solo archivo |
| Git, ADR, lista única de tareas, guía de contenido | Ya, Fase 1 | Se mantienen los Docs actuales |
| Sonido por nombre (`lsSonido`, 80 líneas, sin dependencias) | Fase 2 | Cola `Temporal.Sonido` y tabla en `ConfigGame` |
| Efectos por datos con tope (`lsFx`) | Fase 2 | Cola `Temporal.VFX`, un solo creador |
| Un dueño de cámara (`lsCamara`, 63 líneas, sin dependencias) | Fase 2 | Evento externo pequeño |
| Percepción y un solo dueño del movimiento (`lsIA`, `lsNav`) | Fase 3 | Rediseñado para mechas; `lsNav` depende del Pathfinding y aquí no hay comportamientos |
| Aviso, acción y descanso en los ataques | Fase 3 | Ampliar los ataques de jefe actuales |
| Misiones que escuchan hechos ("eliminado", "destruido", "tiempo") | Fase 3 | Tipos de objetivo en `Datos.Misiones` |
| Opciones por datos (`lsOpciones`) y una pantalla de resultados | Fase 4 | Sobre `MotorMenus` |
| Generadores de contenido | Cuando añadir algo a mano duela | No antes |
| Bala por tramo | Al superar unos 650 px/s | Hoy no hace falta: ver 5.3 |

## 5. Problemas y riesgos

> **Estado 2026-12-24:** P1 a P7 corregidos y comprobados en el motor con entradas simuladas. Además se encontraron y corrigieron: P8, el mecha se quedaba pegado al girar junto a un muro; P9, `ToString` sobre variables de texto devolvía "0" (tintes, animaciones y nombres por datos no funcionaban); P10, los botones nunca se resaltaban al pasar el ratón.
>
> **Backlog:** hechas E1-03 a E1-07, E2-01, E2-03, E2-04, E2-05 y E3-01 a E3-06. De la Fase 4, hechas E4-01 y E4-05. **Pendientes:** prueba del usuario (ruta corta de `07`), E2-02, E3-07 (más patrones de jefe) y el resto de las fases 4 y 5.

### 5.1 Errores encontrados
| # | Problema | Efecto | Nivel |
|---|---|---|---|
| P1 | `Core_Proyectiles`: una bala daña a **todas** las unidades que toca en ese fotograma | Daño múltiple con enemigos juntos o piezas de jefe contiguas | [L] |
| P2 | El botón SILENCIO solo actualiza su texto al pulsarlo | Tras cargar una partida silenciada muestra lo contrario | [L] |
| P3 | Boost táctil usa la dirección sin normalizar | Con el joystick a medias, el impulso es más débil | [L] |
| P4 | `Derrota` se pide una sola vez en un canal compartido con Pausa | Pausa en el mismo instante puede dejar al jugador muerto sin pantalla de derrota | [H] |
| P5 | Tras borrar una bala, los subeventos hermanos siguen evaluándola | Posible impacto doble en muro y enemigo | [H] |
| P6 | Los enemigos detectan, apuntan y disparan sin comprobar muros; el fijado del jugador tampoco | Combate poco táctico y enemigos atascados en obstáculos | [L] |
| P7 | `CT_01` y `CT_02` cuentan blancos estáticos como enemigos | Hay que destruir decorado inofensivo para ganar | [L] |

### 5.2 Limitaciones de crecimiento
- Victoria fija: no quedan unidades y se eliminó al menos una. No hay objetivos.
- Seis ramas de creación en `Core_Spawn`, una por enemigo, aunque todos comparten sprite.
- Las armas del jugador ignoran `NumDisparos`, `Dispersion` y `Patron`: hoy no es posible una escopeta solo con datos.
- Tipos de daño sin efecto: todos los multiplicadores valen 1 y ninguna unidad tiene resistencias.
- 32 sonidos con ruta escrita, textos y posiciones del HUD fijos, teclas fijas.
- `Temporal` copiado a mano en cada mapa. El suelo se dibuja siempre para 1600x1200.
- `Grp_Enemigos` y `Grp_Unidades` tienen los mismos miembros.
- Economía corta: la tienda cuesta 5200 CR y completar todo una vez da 5050 CR. `Aleaciones` y `Datos` no tienen uso.
- El resto de la deuda ya está en `12_DEUDA_ESCALABILIDAD.md`.

### 5.3 Rendimiento
El arma más rápida va a 540 px/s y el juego baja como mínimo a 20 FPS: 27 px por fotograma, frente a unos 34 px entre enemigo (24) y bala (10). Hoy no deberían atravesar enemigos en impactos centrados. Una bala bastante más rápida sí lo haría. Falta medir en un móvil real.

### 5.4 Riesgos de proyecto
| Riesgo | Respuesta |
|---|---|
| Sin Git: un guardado malo del editor se pierde o se pisa | Primera tarea |
| Fases 3 y 4 sin prueba en el motor | Ruta de prueba antes de añadir nada |
| Dentro de `MechaCombat/` hay una **copia completa y antigua de Lost Signal** (150 MB, con su propio `.git`) | Excluirla de Git. Moverla o borrarla lo decide el usuario |
| GDevelop abierto mientras se edita el JSON | Cerrar el editor; comprobar fecha antes de escribir |
| OneDrive sincronizando `.git` | Repositorio remoto privado como copia fiable |
| Crecer en sistemas sin validarlos (lo que pasó en Lost Signal) | Como máximo **una fase** pendiente de prueba real |

## 6. Arquitectura objetivo

```
Presentación   UI_*, MotorMenus, Sistema_Efectos*, Sistema_Sonido*, Sistema_Camara*   (solo lee estado y peticiones)
Juego          Combate_*, Core_Enemigos, Combate_Jefe, Misiones/Encuentros (deciden y publican peticiones)
Núcleo         Core_Dano, Core_Disparo, Core_Proyectiles, Core_Spawn, Mecha_Estadisticas (únicos que aplican)
Infraestructura Sistema_Estados, Guardado, Transiciones, UI
Datos          Datos / ConfigGame / Textos / MenuData (diseño) · Perfil (se guarda) · Temporal (la partida)
```
`*` = externo nuevo. Son tres en todo el plan, y cada uno sustituye lógica hoy repetida.

**Reglas**
1. Las dependencias van hacia abajo y por colas. La presentación nunca decide el juego.
2. Un solo dueño por efecto: daño, creación, disparo, estadísticas, y desde Fase 2 también sonido, efectos y cámara.
3. **Eventos** para decisiones de juego, flujo y menús. **JavaScript** solo para geometría o bucles que en eventos sean lentos o ilegibles: multitoque (ya existe), línea de visión y navegación.
4. Una librería JavaScript se registra en `getGame().mc<Dominio>`, tiene un solo creador, `version`, cabecera con contrato y ninguna dependencia circular.
5. Un dato vive en un único sitio. Un sistema se divide cuando mezcla responsabilidades, no por tamaño.
6. Un sistema se generaliza al llegar el segundo caso real, no antes.

**Contenido: situación final buscada**
| Añadir | Hoy | Objetivo |
|---|---|---|
| Arma | Datos, con patrones ignorados | Datos y sprite |
| Enemigo | Objeto, grupos, evento y datos | Entrada en `Datos.Enemigos` con perfil de IA |
| Jefe | Datos (ya cumple) | Igual, con más patrones |
| Misión | Datos y botón | Datos con objetivos y oleadas |
| Efecto o sonido | Editar eventos | Una entrada y pedirlo por nombre |
| Mapa | Copiar escena y `Temporal` | Copiar plantilla; el validador comprueba que coincide |

## 7. Decisiones técnicas recomendadas

| ID | Decisión | Por qué |
|---|---|---|
| D-017 | Evolucionar la base; no reescribirla ni migrarla a JavaScript | Los contratos actuales funcionan. Reescribir borra trabajo ya probado y no añade juego |
| D-018 | Eventos primero; JavaScript para visión y navegación | Es donde los eventos rinden mal; el resto se mantiene editable en GDevelop |
| D-019 | Lost Signal aporta patrones, no archivos copiados | Sus librerías dependen de su modelo de datos y del motor 5.7 |
| D-020 | Un objeto genérico de enemigo con datos y animación por tipo | Mismo camino que `Boss_Pieza`, ya hecho aquí. Reemplaza D-014 |
| D-021 | Objetivos de misión antes que más contenido | Sin ellos, todas las misiones son "mata a todos" |
| D-022 | Git local ahora y remoto privado después | Red de seguridad mínima; el remoto cubre el riesgo de OneDrive |
| D-023 | Seguir en 5.6.288 hasta cerrar la Fase 1 | Cambiar de motor a la vez que se corrige impide saber qué rompió qué |
| D-024 | Cambios de guardado aditivos sin subir versión; los incompatibles, con migración | Protege las partidas actuales |

Pendiente de diseño, no técnico: el jugador es invulnerable 0,6 s tras cualquier impacto, así que una bala débil protege de un misil. Propongo decidirlo al probar la Fase 3.

## 8. Roadmap

Cambios respecto a tu orden, por dependencias: Git y validador van **antes** de corregir errores; la Fase 2 se reduce a lo que las siguientes usan; y los **objetivos de misión pasan de la Fase 4 a la 3**, porque sin ellos no se puede probar ni equilibrar el combate.

| Fase | Resultado | Se cierra cuando |
|---|---|---|
| **1 Estabilización** | Proyecto protegido, comprobable y sin errores conocidos | Validador sin errores y ruta de prueba superada en GDevelop |
| **2 Base común** | Enemigo genérico, estadísticas sin listas, sonido, efectos y cámara con un dueño | Se añade un enemigo y un sonido solo con datos |
| **3 Combate y misiones** | Objetivos, armas variadas, resistencias, IA que ve y navega, jefes con patrones | 4 misiones distintas se ganan y se pierden bien. **Esta es la alfa** |
| **4 Experiencia** | Hangar, resultados, progresión, HUD, audio, opciones, tutorial | Una partida nueva se completa sin explicaciones externas |
| **5 Producción** | Rendimiento en móvil, equilibrio, arte final, regresiones, guías | Prueba integral en PC y en un Android real |

Queda fuera hasta después de la alfa: habilidades especiales, investigación con `Aleaciones`/`Datos`, traducción y tipos de misión de escolta o infiltración.

## 9. Backlog priorizado

Tamaño: S (un cambio localizado), M (un sistema), L (varias entregas). Niveles de prueba N1, N2 y N3 según `07_TESTING_PROTOCOL.md`; **N3 es en GDevelop y nada se da por terminado sin ella**.

### Fase 1
| ID | Tarea y alcance | Aceptación | Prueba | Tam. |
|---|---|---|---|---|
| **E1-01** (hecha; ver CHANGELOG) | Git local, `.gitignore` y `Herramientas/validar.py`. No toca el juego | Ver §10 | Validador sobre el JSON real y sobre una copia rota | S |
| E1-02 | Prueba N3 de fases 3 y 4, con ruta corta escrita | Cada paso marcado bien o mal | Usuario en GDevelop | S |
| E1-03 | P1 y P5 en `Core_Proyectiles` | Una bala, un impacto | Dos enemigos solapados; enemigo pegado a muro | S |
| E1-04 | P4 en `Core_Dano`/`Sistema_Estados` | Morir siempre lleva a Derrota | Morir pulsando Pausa, teclado y táctil | S |
| E1-05 | P2 (silencio) | El texto coincide al cargar y al cambiar de ranura | Dos ranuras con ajuste distinto | S |
| E1-06 | P3 (boost táctil) | Misma distancia con joystick a medias y a fondo | Táctil y teclado | S |
| E1-07 | Quitar el grupo duplicado y poner al día `02`, `04`, `05` | Un solo grupo; documentos iguales al JSON | Validador y ruta corta | S |

### Fase 2
| ID | Tarea | Aceptación | Prueba | Tam. |
|---|---|---|---|---|
| E2-01 | Enemigo genérico por datos | Enemigo nuevo sin tocar eventos; los 6 actuales se comportan igual | `CT_01`-`03` y encuentros de prueba | M |
| E2-02 | `Mecha_Estadisticas` por bucles | Mismos valores antes y después en todas las builds probadas | Tabla comparativa | M |
| E2-03 | Sonido por nombre, con tope | Ningún `PlaySound` fuera de su dueño | Validador y escucha | M |
| E2-04 | Efectos por nombre, con tope y vida | Un efecto se pide igual desde arma, enemigo y jefe | Combate con muchas unidades | M |
| E2-05 | Dueño de cámara: seguimiento y vibración con opción de apagarla | No sale del mapa | Ambos mapas, PC y táctil | S |

### Fase 3
| ID | Tarea | Aceptación | Prueba | Tam. |
|---|---|---|---|---|
| E3-01 | Objetivos: eliminar, destruir objetivo, sobrevivir, jefe | `CT_01`-`06` declaran su objetivo; se corrige P7 | Ganar y perder cada tipo | M |
| E3-02 | Conectar `Sistema_Encuentros` a misiones (oleadas y refuerzos) | Una misión con 3 oleadas solo con datos | N3 | M |
| E3-03 | Línea de visión para IA y fijado; alerta al ser herido | Un muro corta detección y disparo | Mapa con obstáculos | M |
| E3-04 | Navegación y separación | Rodean obstáculos y no se apilan | Mapa con pasillos, medir FPS | L |
| E3-05 | Patrones, dispersión y explosiones en armas del jugador | Escopeta y lanzamisiles solo con datos | N3 y daño esperado | M |
| E3-06 | Resistencias por tipo de daño | El tipo de arma importa y el HUD lo comunica | Dos enemigos opuestos | S |
| E3-07 | Perfiles de IA y patrones de jefe por datos | Todo ataque avisa y deja respuesta | Los 2 jefes | L |

### Fases 4 y 5 (se detallan al llegar)
E4-01 resultados y siguiente misión · E4-02 hangar con comparación · E4-03 economía y desbloqueos · E4-04 HUD y textos por datos · E4-05 volúmenes, música y ambiente · E4-06 controles reasignables y opciones gráficas · E4-07 tutorial. E5-01 medición en Android · E5-02 equilibrio · E5-03 arte · E5-04 regresión integral · E5-05 guías finales.

## 10. Primera tarea recomendada: E1-01

**Hecha el 2026-12-24.** Dos diferencias con lo previsto: el usuario ya había creado el repositorio y su remoto, y las copias `backup-*` y el `.autosave` quedaron en su primer commit, así que `.gitignore` solo evita añadir otras nuevas.

**Alcance.** Solo archivos nuevos: `.gitignore`, `Herramientas/validar.py` y el repositorio local. `MechaCombat.json` no cambia.

**Contenido**
- `.gitignore`: `*.autosave`, `MechaCombat.backup-*.json` y `/Lost Signal/`.
- `validar.py` (solo lectura) comprueba: JSON y Links, orden de Links, `Temporal` igual en ambos mapas, recursos presentes en disco, e identificadores existentes en misiones, encuentros, jefes, armas y componentes.
- Primer commit con el estado actual, incluida esta documentación.

**Aceptación**
1. El tamaño y la huella de `MechaCombat.json` son idénticos antes y después.
2. `git status` queda limpio y el repositorio no contiene Lost Signal ni las copias.
3. El validador pasa sobre el proyecto real y falla sobre copias con un Link, un recurso y un ID rotos a propósito.

**Por qué esta y no un arreglo.** Es la única sin riesgo para el juego y convierte cada cambio posterior en reversible. Los arreglos E1-03 a E1-06 van justo después de tu prueba E1-02.

## 11. Documentación

| Documento | Acción |
|---|---|
| `13_AUDITORIA_Y_PLAN.md` | Creado. Plan y backlog vigentes |
| `CLAUDE.md`, `06`, `08`, `CHANGELOG` | Solo punteros, decisiones propuestas y registro |
| `02_ARCHITECTURE`, `04_SYSTEMS`, `05_DATA` | Corregir en E1-07: citan 38 objetos y `Boss_Canon*`, que ya no existen |
| `07_TESTING_PROTOCOL` | Añadir la ruta corta en E1-02 |
| `11_GUIA_CONTENIDO` | Ampliar con cada sistema que pase a datos |
| `14_LIBRERIAS.md` (contratos JavaScript) | Crear con la primera librería, no antes |
| `10_PLAN_SISTEMAS_BASE` | Histórico: lo sustituye este documento |
