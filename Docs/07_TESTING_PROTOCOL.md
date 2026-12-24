# 07 — Protocolo de pruebas

Tres niveles. Todo informe debe decir cuál se hizo. Claude no puede abrir el editor, pero sí exportar el proyecto con el código fuente de GDevelop 5.6.288 y ejecutarlo en un navegador con entradas simuladas (**nivel 2b**, usado el 2026-12-24). El nivel 3 lo hace el usuario (o una sesión con el editor abierto) y se registra.

## Nivel 1 — Inspección estática
Leer eventos/datos implicados y razonar el flujo. Sirve para detectar rutas mal escritas, contratos rotos, orden de Links.

## Nivel 2 — Validación estructural (script, sin abrir GDevelop)
Ejecutar tras cualquier edición del JSON: `python Herramientas/validar.py` cubre los puntos 1, 2, 4, 5, 6 y 7, y parte del 3 (creación, grupos e instancias). El 8 se mira con `git diff --stat` y a mano.
1. El JSON parsea (`python3 -c "import json;json.load(open('MechaCombat.json',encoding='utf-8'))"`).
2. Cada Link apunta a un externo existente; el orden de Links de `Combate` sigue igual a `02_ARCHITECTURE.md §3` (salvo cambio registrado).
3. Todo objeto referenciado en eventos existe (global, de escena o grupo).
4. Recursos referenciados existen en disco.
5. Cada escenario tiene su mapa y su bioma; terreno con niveles válidos y paso libre bajo las plataformas; refuerzos dentro del mapa.
6. IDs referenciados en datos existen: `Misiones.Escenario`∈Escenarios, `Misiones.Requiere`∈Misiones, `Misiones.Jefe`∈Jefes, `Refuerzos/Encuentros.Tipo`∈Enemigos, `Componentes.Arma`∈Armas, `Armas.Proyectil`∈Proyectiles, `Perfil.Mecha.Equipo`∈Componentes del tipo correcto.
7. Todo enemigo citado tiene animación en el objeto `Enemigo`; todo sonido pedido existe en `Datos.Sonidos`, es un recurso y está en la precarga.
8. Diff acotado: solo cambiaron los externos/datos previstos (comparar con la copia de seguridad).

## Nivel 3 — Prueba real en GDevelop
### Prueba de humo (cada cambio que toque combate o flujo)
1. Abrir el proyecto: sin errores ni diagnósticos nuevos en el editor.
2. Vista previa desde `Menu`: botones responden, sonido de click.
3. Contratos → `CT_01` → fundido → combate en el Sector 7. Mover (WASD), apuntar, disparar ambas armas, boost (Espacio), lock-on (Q), pausa (Esc/P) y continuar.
4. Eliminar todos los enemigos → Victoria → recompensa sumada en el menú.
5. Recibir daño hasta morir → Derrota → Reintentar.
6. Taller: cambiar una pieza → entrar en combate → stats/HUD reflejan el cambio.
7. Taller: comprar una pieza → cerrar y reabrir la vista previa → la compra persiste.

### Ruta corta de la tercera mejora (la pendiente)
| # | Paso | Debe pasar |
|---|---|---|
| 1 | Abrir el proyecto y continuar tu partida | Siguen créditos, piezas y contratos |
| 2 | `CT_01`: Shift para saltar, Shift otra vez en el aire y mantener | Sube hasta el techo; al soltar se queda a esa altura; un toque corto la deja caer |
| 3 | Volar hasta gastar la energía | Cae y no puede volver a volar hasta recuperarse |
| 4 | Taller: montar piezas ligeras y luego pesadas | Cambia Agilidad en la ficha y se nota en velocidad y esquivas |
| 5 | `CT_09` (tras `CT_07`): pasar por debajo de un puente y por encima | Por debajo el puente se vuelve translúcido; por encima se pisa |
| 6 | Subir a una azotea por rampa y volando | Los drones te siguen en el aire; las balas chocan con los edificios |
| 7 | Opciones, Vídeo: Movimiento de cámara a 0 e Iluminación en NO | Zoom fijo y mapa sin sombras de luz, al momento |
| 8 | Móvil real | Sin tirones; mantener SALTO vuela |

### Ruta corta de la segunda mejora (menús, taller y base)
| # | Paso | Debe pasar |
|---|---|---|
| 1 | Abrir el proyecto y pulsar vista previa | Ningún aviso; título con música; si había partida, CONTINUAR |
| 2 | Opciones: idioma, volumen, una tecla | Cambian al momento y siguen al reabrir |
| 3 | Taller: pasar por las piezas | Verde mejora, rojo empeora; compra con confirmación; el mecha cambia de forma |
| 4 | `CT_01`: Shift izquierdo, y mantenerlo en el aire | Salta; al mantener, vuela y gasta energía |
| 5 | Subir a una colina saltando y a otra por la rampa | Andando contra la pared no se sube; los enemigos también saltan |
| 6 | Comprar un arma de hombro y usarla (`F` o `R`) | Dispara y se ve su recarga en el HUD |
| 7 | Base: mejorar una instalación | Baja Aleaciones y Datos; se nota en la ficha del taller |
| 8 | `CT_07` y `CT_08` | Mesetas con drones; duelo contra dos mechas hechos de piezas |
| 9 | Móvil real | Botones SALTO, H.IZQ y H.DER cómodos, sin tirones |

### Ruta E1-02: fases 3 y 4, y errores sospechados (sustituida por la anterior; P1 a P5 corregidos)
Desde `Menu`, con una ranura vacía. Anotar bien o mal en cada paso; si falla, qué se vio.

| # | Paso | Debe pasar |
|---|---|---|
| 1 | `CT_01`: tocar Espacio y luego mantenerlo | Impulso corto; al mantener, vuelo recto hacia la mira que gasta energía |
| 2 | Agotar la energía | Barra roja de sobrecarga y recuperación posterior |
| 3 | Ganar `CT_01` y `CT_02` (950 CR en total), comprar y equipar la espada láser (500 CR) y usarla en `CT_01` | Embestida y tajo; daña lo que tiene delante |
| 4 | Ganar `CT_03` | Antes de ganarlo `CT_06` está bloqueado; después se puede jugar |
| 5 | `CT_06`: disparar al núcleo de Goliat con el generador vivo | Aviso de blindaje; el núcleo no baja |
| 6 | Destruir el generador y después el núcleo | Núcleo expuesto unos segundos, fase 2 a media vida, victoria y pago |
| 7 | Con dos enemigos solapados, una sola bala (P1) | *Se espera el fallo:* bajan los dos |
| 8 | Activar SILENCIO, cerrar, volver a cargar la ranura (P2) | *Se espera el fallo:* el botón dice OFF aunque no suene |
| 9 | Táctil activado: morir pulsando Pausa a la vez, varios intentos (P4) | Siempre sale Derrota. Si no, anotar |
| 10 | Disparar a un enemigo pegado a un muro (P5) | La bala cuenta una sola vez |

### Pruebas de integración por sistema
| Sistema | Prueba |
|---|---|
| Jefe | `CT_03` (requiere `CT_02`): cañones independientes, ventana vulnerable, fase 2 al 50 %, victoria al morir el núcleo |
| Spawn/Refuerzos | `CT_02` (5 refuerzos por X/Y) |
| Encuentros | `CT_04`: oleadas por inicio, tiempo y dependencia |
| Guardado | borrar Storage, arrancar (valores por defecto), comprar/ganar, reiniciar, comprobar |
| Alturas | Rampa, pared, salto, vuelo, techo, caída, puente por debajo y por encima, bala contra colina, onda de suelo esquivada saltando |
| Idiomas | Cambiar a inglés y recorrer todas las pantallas |
| Táctil | Opciones → ACTIVADOS en PC; en móvil real con AUTO |
| Rendimiento | Profiler en combate con máximo de enemigos (`MaxActivas` 20) y ráfagas |

### Regresiones
Tras cambiar un sistema, repetir la humo + la fila de la tabla de cada sistema que **consuma** sus salidas (ver contratos en `05_DATA_DICTIONARY.md`).

## Criterios de aceptación de una tarea
- Nivel 2 completo sin fallos.
- Lista concreta de pruebas de nivel 3 entregada al usuario.
- La tarea se marca "verificada en GDevelop" solo cuando el usuario confirma el nivel 3.
- Documentación afectada actualizada.

## Registro de errores
Añadir en `AI_Workflow/CHANGELOG.md` bajo "Errores conocidos" con: ID `BUG-NNN`, fecha, pasos para reproducir, resultado esperado/obtenido, sistema, nivel en que se detectó, estado (abierto/corregido/no reproducible).
