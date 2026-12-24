# 02 — Arquitectura real

_Actualizado el 2026-12-24 (tercera mejora: una escena de combate, mapas como datos, vuelo, cámara y luz; ver `16`)._ _Verificado por inspección estática del JSON el 2026-12-11. Fuente de verdad: `MechaCombat.json`._

## 1. Piezas del proyecto
- **Escenas:** `Menu` (primera) y `Combate` (única escena de juego). Capas de `Combate`: base, `Luz` (iluminación), `UI`, `Transicion`.
- **Mapas:** diseños externos `Mapa_01` a `Mapa_04`, elegidos por `Datos.Escenarios[ID].Mapa` y vestidos por `Datos.Biomas[Bioma]`. Un mapa nuevo no crea escena ni eventos (`11`).
- **Otros diseños externos:** `Combate_Comun` (jugador y pintores), `UI_Menu_Principal` (fondo). La interfaz no tiene instancias: la dibuja `mcUI`.
- **Eventos externos:** 30 (29 lógicos + `00_LEEME_Arquitectura`, solo documentación, no enlazado).
- **Objetos:** 29 globales + los de escena en `Menu`. Sin comportamientos (behaviors) asignados. Sin extensiones de funciones (`eventsFunctionsExtensions` vacío).
- **JavaScript:** librerías `mc*` y el bloque multitáctil de `Controles_Tactiles`. Ver `14_LIBRERIAS.md`.
- **Recursos:** todos presentes en `assets/`.

## 2. Patrón general
1. **Escenas finas:** `Combate` contiene solo Links en 4 grupos: `1) Arranque`, `2) Inicialización`, `3) Solicitudes de la escena`, `4) Sistemas`. `Menu` añade lógica propia de contratos en su grupo 3.
2. **Bus de solicitudes:** los sistemas no se llaman entre sí; escriben una petición en una variable y el dueño la consume en el mismo fotograma (por eso el orden de Link importa).
3. **Datos → instancia:** `Core_Enemigos` G1 copia `Datos.Enemigos[Tipo]` a las variables del objeto cuando `Identidad.IdUnico = 0` (sirve igual para enemigos colocados a mano y creados por spawn).
4. **Productor único por responsabilidad:** daño (`Core_Dano`), creación de enemigos (`Core_Spawn`), creación de proyectiles (`Core_Disparo`), stats (`Mecha_Estadisticas`), entrada (`Combate_Jugador` G1), audio (`Sistema_Sonido`), cámara (`Sistema_Camara`), percepción (`Sistema_Navegacion`), victoria (`Combate_Misiones` G4), flujo de estados (`Sistema_Estados`), tiempo (`Sistema_Estados` G3).

## 3. Orden de ejecución (contrato)
`Herramientas/validar.py` comprueba este orden; si cambia, se actualizan los dos.

**Menu:** `Sistema_UI`, `Sistema_Base`, `Mecha_Estadisticas` → init de escena → solicitudes de contratos (eventos en la escena) → `Sistema_Estados`, `MotorMenus`, `Sistema_Transiciones`, `Sistema_Guardado`, `Sistema_Sonido`.

**Combate (vale para todos los mapas):**
```
1  Sistema_UI, Sistema_Base, Mecha_Estadisticas
2  Escenario_Base
3  (libre)
4  Controles_Tactiles → Sistema_Estados → Combate_Jugador → Combate_Armas
   → Sistema_Navegacion → Core_Enemigos
   → Core_Disparo → Sistema_Alturas → Core_Proyectiles → Core_Dano → Combate_Jefe
   → Sistema_Efectos → Sistema_Camara → Sistema_Luz → Core_Animacion
   → Combate_LockOn → UI_HUD → MotorMenus → Sistema_Transiciones → Sistema_Guardado
   → Combate_Misiones → Sistema_Encuentros → Core_Spawn (último que cambia el juego) → Sistema_Sonido
```
Reglas derivadas (verificadas en cabeceras y eventos):
- `Sistema_UI` primero (crea los pintores) y `Sistema_Base` después (define las librerías que usan todos).
- `Sistema_Alturas` entre `Core_Disparo` y `Core_Proyectiles`: da altura a la bala recién creada antes de que impacte.
- `Sistema_Luz` después de `Sistema_Camara`: la capa de luz copia la cámara del mismo fotograma.
- `UI_HUD` define el HUD y `MotorMenus` presenta: menú o HUD, uno por fotograma.
- `Controles_Tactiles` antes de `Sistema_Estados` (publican solicitudes que este consume).
- Atacantes (`Combate_Armas`, `Core_Enemigos`) → `Core_Disparo` (crea proyectiles) → `Core_Proyectiles` (mueve/impacta, encola daño) → `Core_Dano` (aplica). Daño y animación después de los atacantes.
- `Sistema_Navegacion` antes de `Core_Enemigos` (publica `Percepcion`). `Sistema_Efectos` antes de `Sistema_Camara` (publica la sacudida). `Sistema_Sonido` al final (recoge las peticiones del fotograma).
- `Sistema_Encuentros` antes de `Core_Spawn`; `Core_Spawn` último para crear en el mismo fotograma lo pedido.
- Unir externos o reordenar Links **cambia el comportamiento**: requiere decisión registrada.

## 4. Flujos principales
- **Arranque de partida:** Menú → botón `Contrato_CT_xx` → escena valida `Requiere` → escribe `Escenario.Contrato/Escenario/Encuentro` y `Escenario.Transiciones.Solicitud` → `Sistema_Transiciones` hace fundido y cambia a la escena `Combate`.
- **Inicio de mapa:** `Escenario_Base` crea el diseño externo `Datos.Escenarios[..].Mapa`, copia contexto a `Temporal.Partida`, dimensiones a `Temporal.Escenario`, inicializa jugador y estado `Jugando`; `Mecha_Estadisticas` calcula `Temporal.Mecha.Stats`; `Combate_Misiones` pide refuerzos; `Sistema_Encuentros` registra encuentros; `Combate_Jefe` crea piezas si `Escenario.Encuentro` existe en `Datos.Jefes` (y borra enemigos y obstáculos de la arena).
- **Disparo:** `Combate_Armas` (o `Core_Enemigos`) → `Temporal.Disparo.Cola["D<N>"]` → `Core_Disparo` crea `Proyectil`/`ProyectilEnemigo` → `Core_Proyectiles` → `Temporal.Combate.Dano.Cola["H<N>"]` → `Core_Dano`.
- **Muerte:** `Core_Dano` G3 marca `Estado.Vivo=0`/`Muriendo`, suma `EnemigosEliminados`, destruye tras `DuracionMuerte`; el jugador muerto → solicitud `Derrota`.
- **Victoria:** `Combate_Misiones` G4 evalúa `Datos.Misiones[ID].Objetivo.Tipo` (Eliminar, Sobrevivir, Destruir) → solicitud `Victoria` → G3 calcula rango, paga y pide guardado. Los botones de resultados pasan por `Escenario.MenuDestino`.
- **Guardado:** cualquier sistema pone `Guardado.SolicitudGuardado = 1`; `Sistema_Guardado` serializa solo `Perfil` a Storage `"MechaCombat"`, grupo `"Progreso"`. Carga única por ejecución con validación de IDs y versión.

## 5. Datos y persistencia
| Raíz | Ámbito | Vida | Rol |
|---|---|---|---|
| `Datos` | global | ejecución (solo lectura) | Catálogos |
| `ConfigGame` | global | ejecución (solo lectura) | Parámetros/balance global |
| `MenuData`, `Textos` | global | ejecución | Definición de menús / textos visibles |
| `Perfil` | global | **persistente** (Storage) | Progreso del jugador |
| `Guardado` | global | ejecución | Estado del sistema de guardado |
| `Escenario` | global | ejecución | Paso de contexto Menú→mapa y transiciones |
| `Temporal` | **escena** | se reinicia al entrar en la escena | Estado de sesión/combate y buses |
| `Opciones` | global | **persistente** (Storage aparte) | Idioma, vídeo, sonido y teclas |
| `Idiomas` | global | ejecución | Traducciones |
| `Contratos` | escena (`Menu`) | escena | Variables de trabajo del menú |
Detalle → `05_DATA_DICTIONARY.md`.

## 6. Separación de responsabilidades (resumen)
Ver tabla completa en `04_SYSTEMS_CATALOG.md`. Lo que **no** debe hacerse fuera de su dueño: restar integridad, crear enemigos, crear proyectiles, calcular stats, leer input, cambiar `MenuEstado`, cambiar de escena, escribir Storage.

## 7. Riesgos de acoplamiento y discrepancias detectadas
1. **[resuelto 2026-12-24: una sola escena `Combate`]** **`Temporal` declarado en cada mapa** (hoy idénticos, lo comprueba el validador; `Menu` tiene una versión reducida). Cada escena nueva debe copiarlo; si divergen, un sistema puede leer rutas que no existen. Riesgo medio.
2. **[resuelto 2026-12-24]** **`Grp_Unidades` y `Grp_Enemigos` tienen exactamente los mismos 9 objetos.** La migración a `Grp_Unidades` está a medias: la usan `Combate_Jugador`, `UI_HUD`, `Combate_LockOn`, `Core_Dano`, `Core_Animacion`, `Core_Proyectiles`; siguen con `Grp_Enemigos` `Core_Enemigos`, `UI_HUD`, `Combate_Jefe`, `Core_Spawn`, `Sistema_Encuentros`. Un objeto añadido a solo uno de los dos grupos se comportará a medias. `Grp_Combatientes` (incluye `Jugador_Mecha`) solo la usa `Core_Animacion`.
3. **[resuelto 2026-12-24]** **`Enemigo_Base`** (plantilla) no pertenece a ningún grupo; comentarios de `Combate_Jefe` (G1 y G7) dicen que las piezas se crean "como Enemigo_Base" y que la victoria cuenta "0 Enemigo_Base": **obsoleto**, el código crea `Boss_Nucleo/CanonIzq/CanonDer` y cuenta `Grp_Unidades`.
4. **Datos duplicados de jefe:** `Datos.Jefes.Jefe_Prueba` tiene `Fase1`, `Fase2`, `UmbralFase2` **y** `Fases{1,2}`; `Boss_Canon*` tienen `Fase2` y `Fases.2`. Los eventos solo leen `Fases[...]`. Los campos viejos son redundantes y pueden contradecirse al balancear.
5. **Comentario de `Core_Spawn`** dice que GDevelop no puede crear objetos por nombre dinámico. La referencia oficial documenta la acción **"Create an object from its name"** (`CreateByName`, requiere un grupo). La rama por tipo actual funciona; es una oportunidad, no un error.
6. **Tiempo:** `Sistema_Estados` declara ser la única fuente de escala temporal (`Temporal.Partida.Tiempo.Delta`), pero los VFX (`EstelaBoost`, `Impacto`, `Explosion`) envejecen con `TimeDelta()` real (siguen en pausa). Las transiciones usan tiempo real a propósito.
7. **[resuelto 2026-12-24]** **Menú de contratos semi-manual:** cada contrato necesita un evento `Contrato_CT_xx` en la escena `Menu` además de su botón en `MenuData` (documentado en el LEEME). No escala bien.
8. **`Perfil.Progreso` mezcla monedas y banderas de misión** (`Creditos`, `Aleaciones`, `Datos` junto a `CT_01`…). `Progreso.Datos` (moneda) comparte nombre con la raíz `Datos` (catálogos): fácil confusión al leer.
9. **Variable de objeto `Temporal`** en enemigos con el mismo nombre que la variable de escena `Temporal`; la cabecera de `Core_Enemigos` lista `Temporal.AtaqueEstado` etc. como si fueran de escena. Sin colisión técnica (se accede vía objeto), pero confunde.
10. **[resuelto 2026-12-24]** **Victoria con enemigos 0 + eliminados > 0:** una misión sin enemigos nunca termina; una misión con objetivos distintos de eliminar necesitará otra condición (hoy no existe sistema de objetivos).
11. `MechaCombat.json.autosave` es más antiguo (2026-12-09 06:41, 844 KB) que el JSON (16:59, 1,99 MB). No usarlo como referencia.
