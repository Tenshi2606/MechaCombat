# 05 — Diccionario de datos

Solo estructuras con peso arquitectónico. Para el valor exacto, extraerlo del JSON (`AI_Workflow/TOKEN_EFFICIENCY.md §Comandos`).

## Globales
### `Datos` (catálogos, solo lectura)
| Ruta | Clave (ID) | Campos principales |
|---|---|---|
| `Datos.Armas[ID]` | `AMETRALLADORA_01`, `RIFLE_01`, `CANON_PESADO_01`, `ESCOPETA_01`, `LANZAMISILES_01`, `PLASMA_01`, `ESPADA_LASER_01`, `GATLING_01`, `LASER_01`, `LANZA_01`, y de hombro `MISILES_HOMBRO_01`, `CANON_LINEAL_01`, `MORTERO_01`, `LASER_HOMBRO_01` | Dano, Impacto, Cadencia, Alcance, Velocidad, Dispersion (grados entre disparos), NumDisparos, Patron, Municion (0=∞), Recarga, CostoEnergia, Proyectil |
| `Datos.Componentes[ID]` | 42 (`ARM_*`, `HOM_*`, `CAB_*`, `NUC_*`, `PIE_*`, `GEN_*`, `PRO_*`, `SO_*`) | Tipo (= valor de `ConfigGame.Mecha.Slots`), Nombre, Descripcion, Peso, Precio (0 = no se vende), Consumo, `Mod_*` (Aceleracion, CapacidadPeso, CooldownBoost, CosteBoost, DuracionBoost, EnergiaMax, Estabilidad, Giro, Integridad, LockOn, Regeneracion, Velocidad, VelocidadBoost, Salto, Planeo, Dano, Kits, Recompensa, Descuento, `Res_<Tipo>` en puntos), Arma (brazos y hombros; un hombro sin arma es blindaje). Los `Mod_*` ausentes valen 0 |
| `Datos.Instalaciones[ID]` | `Fundicion`, `Reactor`, `Laboratorio`, `Armeria`, `Logistica`, `Comercio` | Nombre, Descripcion, Max, Aleaciones[] y Datos[] (coste de cada nivel), Efecto{Mod_*} por nivel |
| `Datos.Proyectiles[ID]` | 9 (`BALA_*`, `OBUS`, `PERDIGON`, `MISIL`, `PLASMA`, `MISIL_ENEMIGO`) | Objeto (de `Grp_Proyectiles`), Animacion, TipoDano, Tinte, Estela, Sonido, Explosion (radio, 0 = no), Giro (grados/s de guiado, 0 = no) |
| `Datos.Sonidos[Nombre]` | 16 | Archivo, Volumen (0-1), MinEntre (s), VarTono |
| `Datos.Musica[Tema]` | Menu, Combate, Jefe | ruta del archivo |
| `Datos.Efectos[Objeto]` | Impacto, Explosion | Particulas, Vel, Vida, Radio, Color, Anillo, Sacudida |
| `Datos.Enemigos[Tipo]` | Artilleria, Asalto, Explorador, Perseguidor, Tanque, Torreta, Lanzador, Duelista, Rival, Dron, Generador, y piezas `Boss_*` y `AC_*` | Familia, Comportamiento (modo), Dist*, Estrafe*, IntegridadMax, Velocidad, Dano, Impacto, Estabilidad*, Sobrecarga*, AtaqueTipo, IntervaloAtaque, Proy*, Area*, Telegrafo, NumDisparos, CadenciaRafaga, Dispersion, Escala, Tinte, Animacion, `Fases["2"]` (cañones), SpawnMaxActivas (opcional), Proyectil, Objetivo (1 = cuenta para "Destruir"), ModDano[TipoDano] (opcional, delta: 0,5 = +50 %; el HUD lo muestra solo), Salto (velocidad, 0 = no salta), Evasion (0-1, salta al ver una bala), Vuelo (altura fija), Equipo{Slot: pieza} (opcional: se dibuja por piezas) |
| `Datos.Jefes[ID]` | `Jefe_Prueba` | PosX/Y, Orden{1..n}→Slot, Partes[Slot]{Tipo,Rol,OffX,OffY}, Fases[N]{Amplitud,Periodo,Protegido,Vulnerable,Umbral}, Aviso, MinProtegido, MultProtegido, MultVulnerable, BonoCanon, TransicionFase, Efectos. **Redundantes sin uso:** Fase1, Fase2, UmbralFase2 |
| `Datos.Misiones[ID]` | `CT_01`…`CT_08`, `PRUEBA_*` | Nombre, Descripcion, Informe, Tipo, Escenario, Requiere, Jefe (ID de Datos.Jefes o ""), Creditos, Aleaciones, Datos, Refuerzos{R<N>:{Tipo, Punto \| X,Y}}, Encuentros{ID:1} (opcional), Objetivo{Tipo: Eliminar/Sobrevivir/Destruir, Tiempo, Texto}, SinColocados (1 = retira los enemigos puestos a mano en el mapa) |
| `Datos.Encuentros[ID]` | `Oleada_1`…`5`, `Prueba_*` (7) | Activacion (Inicio/Tiempo/Dependencia/Evento), Tiempo, Requiere, Enemigos{N<N>:{Tipo,Cantidad,Punto \| X,Y}}, MaxEncuentro |
| `Datos.Escenarios[ID]` | `Esc_01`, `Esc_02`, `Esc_03` | Escena, Nombre, Ancho, Alto, Margen |

### `ConfigGame` (parámetros globales, solo lectura)
`Animacion` (Mapa estado→visual, Estados visuales con prioridad), `Armas` (desplazamiento por lado), `Combate` (IntegridadMax base, invulnerabilidades, duraciones), `Dano.{Tipos[T]{Mult, Resiste}, Resistencias[]}`, `Alturas`, `Opciones{Categorias[], Lista}`, `Menu.Estilo` (colores), `Debug.Mostrar`, `Energia`, `Estabilidad.{Jugador,Enemigos}`, `LockOn.DistanciaMax`, `Mecha` (Slots, SlotArma, Orden, Opcionales, Ficha, FichaArma, Pinturas, EscalaCombate, CapacidadBase, FactorPesoMin, PenalizacionExceso), `Movimiento`, `Spawn` (MaxActivas 20, MaxPorFuente 12, MaxPorEncuentro 8, MaxReintentos 8, IntervaloReintento 2), `Tactil`, `Camara`, `Rangos[]{Id, Max (daño recibido / vida), Bono}`, `Reparacion{Usos, Fraccion, Enfriamiento}`, `Tiempo.Escalas[MenuEstado]`, `UI.Layouts[escena]`, `Ventana`.

### `Perfil` (persistente)
`Version` · `Base[ID]` (nivel) · `Rangos[CT_xx]` (posición en ConfigGame.Rangos, 1 = mejor) · `Info{Fecha, Tiempo}` · `Progreso` (mapa plano: `Creditos`, `Aleaciones`, `Datos` + un contador por contrato completado `CT_xx`) · `Inventario.Componentes[ID]` (cantidad) · `Mecha.Equipo[Slot]` (ID de componente, "" = hombro vacío) · `Mecha.Pintura`.

### `Opciones` (persistente, aparte de la partida)
`Idioma`, `Tactil` (0 Auto, 1 Activados, 2 Ocultos), `Pantalla`, `Zoom`, `Sacudida`, `Musica`, `SFX`, `Silencio`, `UltimaRanura`, `Teclas{Arriba…HombroDerecho}`. Storage `MechaCombat/Opciones`.

### Otras globales
- `Idiomas{Base, Orden[], Lista[cod].Nombre, Traducciones[cod]}`: cada traducción repite la ruta original (`Textos.Activo.Btn_Volver`, `Datos.Misiones.CT_01.Nombre`).
- `Guardado`: `Ranura` (0 ninguna, 1-3), `PerfilInicial` (JSON del Perfil por defecto), `LegacyRevisado`, `Legacy`, `Temp`, `Config{GuardadoActivo, VersionActual}`, `SolicitudGuardado`, `CargaHecha`, `Estado{Aplicable, EscrituraBloqueada, Resultado, VersionLeida}`, `JSONTexto`, `Carga`, `Iter`.
- `Escenario`: `MenuDestino` (pantalla que abre el menú al volver de un combate), `Contrato`, `Escenario`, `Encuentro` (ID de jefe), `Transiciones{Solicitud{Modo,Destino,Efecto}, Activa, DB, Estado, Progreso…}`.
- `MenuData[estado]{Titulo, Titular, Panel, Fondo, Atras ("@" = anterior), Monedas, Botones[]{Clave, Menu | Accion, Si, Confirma, Peligro}}`. Estados: Titulo, Ranuras, Principal, Contratos (con `Lista[]`), Taller, Base, Opciones, Pausa, Victoria, Derrota.
- `Textos.Activo[Clave]`: todos los textos visibles (`Btn_*`, `UI_*`, `Hud_*`, `Op_*`, `St_*`…). `{0}` es un hueco.

## Escena: `Temporal` (idéntica en todos los mapas; Menu solo `Partida`, `UI`, `Mecha` y `Sonido`)
| Rama | Dueño (escribe) | Contenido |
|---|---|---|
| `Partida.Flujo{Solicitud, MenuEstado, MenuAnterior}` | Solicitud: cualquiera; MenuEstado: `Sistema_Estados` (y escenas al iniciar) | Bus de flujo |
| `Partida.Tiempo{Delta, Real, Reloj}`, `Partida.Escala` | `Sistema_Estados` | Delta escalado para gameplay; Reloj solo avanza en Jugando |
| `Partida.Estado.Finalizada`, `Partida.Mision/Escenario` | Sistema_Estados / Escenario_Base | |
| `Escenario{Ancho, Alto, Margen}` | `Escenario_Base` | Arena activa |
| `Entrada{MovX,MovY,MovLong,AimX,AimY,Boost,Lock,Salto,Armas.{Izquierda,Derecha,HombroIzquierdo,HombroDerecho}}` | `Combate_Jugador` G1 | Entrada unificada |
| `Tactil.*` | `Controles_Tactiles` (JS) | Solo lo lee `Combate_Jugador` |
| `Mecha.Stats.*` (+`Armas[Lado]`) | `Mecha_Estadisticas` | Stats finales, `Res[TipoDano]` (multiplicador), `Puntos[Resistencia]` |
| `Combate.Dano.Cola`, `Combate.EnemigosEliminados`, `Combate.SiguienteId`, `Combate.Estadisticas` | atacantes encolan / `Core_Dano` | |
| `Disparo.Cola`, `Disparo.N` | solicitantes / `Core_Disparo` | |
| `Spawn.{Pendientes, Hay, Siguiente, Resultados, HayResultados, Creados, Rechazados, UltimoMotivo}` | solicitantes / `Core_Spawn` | |
| `Encuentros.{Estado[ID], Pendientes, Completados, Fallidos, Invalidos, Frame}` | `Sistema_Encuentros` | |
| `Jefe.*` | `Combate_Jefe` | Fase, ventana, partes |
| `Mision.{Tipo, Tiempo, Restantes, Cumplido, Aviso (clave de texto), Rango, Ganado, GanaAleaciones, GanaDatos, Pagado…}` | `Combate_Misiones` | Objetivo, avisos y resultados |
| `Sonido.{Pide[Nombre], Musica}` | cualquiera pide / `Sistema_Sonido` | |
| `Camara.{X, Y, Sacudida}` | `Sistema_Camara` (Sacudida: `Sistema_Efectos`) | |
| `ObjetivoActual.{Id, …}` | `Combate_LockOn` | |
| `Anim.*`, `UI.*`, `Debug.Impactos` | Core_Animacion, MotorMenus/Sistema_UI, Core_Dano | |

Escena `Menu`: `Contratos{Id, Req, Libre}`.

## Variables de objeto
- **Unidades** (`Enemigo`, `Boss_Pieza`, esquema común): `Percepcion{Visible, Alerta, AnguloNav}` (la escribe `Sistema_Navegacion`), `Identidad{Tipo, IdUnico, Origen, Encuentro, Punto, TiempoAparicion}`, `Estado{Actual, Vivo, DanadoHasta, InvulnerableHasta, MuerteHasta, TambaleoHasta, UltimoGolpe, UltimoImpacto}`, `Stats`, `Comportamiento`, `Ataque`, `Combate{Integridad, Estabilidad, MultDanoRecibido, SobrecargaHasta…}`, `Configuracion{Animacion, Escala, IntegridadMaxManual, Tinte}`, `Temporal` (estado interno de IA), `Jefe{Slot, Rol, OffX, OffY}`, `Anim`.
- **Todas y los proyectiles:** `Altura{Z, VelZ, Suelo, Aire, Planeo, Alto}` (la escribe `Sistema_Alturas`; en proyectiles `Choca = 1` = tocó el terreno).
- **Terreno:** `Colina{Nivel}`, `Rampa{Nivel, Hacia E/O/N/S}`.
- **Jugador_Mecha:** `Configuracion`, `Movimiento`, `Recursos{Energia, Estabilidad, Integridad, RecuperacionHasta}`, `Estado` (mismo esquema base), `Boost`, `Apuntado{X,Y,Angulo}`, `Anim`.
- `Proyectil`/`ProyectilEnemigo`: `Balistica`. VFX: `Vida`. `PuntoSpawn`: `ID`, `Activo`.

## Identificadores
- `Identidad.IdUnico`: asignado por `Core_Enemigos` G1 desde `Temporal.Combate.SiguienteId`; 0 = sin inicializar. Jugador = 0 en los contratos de daño.
- `Identidad.Tipo`: clave de `Datos.Enemigos` (en el editor se fija por instancia/objeto).
- `Identidad.Origen` no vacío = creado por `Core_Spawn` (cuenta para límites).

## Contratos entre sistemas
| Contrato | Forma | Productores → Consumidor |
|---|---|---|
| Flujo | `Temporal.Partida.Flujo.Solicitud = "<Accion>"` | MotorMenus, Controles_Tactiles, Combate_Misiones, Core_Dano… → Sistema_Estados / escena (lo vacía quien lo consume) |
| Daño | `Temporal.Combate.Dano.Cola["H<N>"] = {AtacanteBando, AtacanteId, ObjetivoBando, ObjetivoId, Cantidad, Tipo, Impacto}` | Core_Proyectiles, Core_Enemigos → **Core_Dano** |
| Disparo | `Temporal.Disparo.Cola["D<N>"] = {Bando, X, Y, Angulo, Lado \| Proyectil, AtacanteId, Dano, Vel, Impacto, Alcance}` | Combate_Armas, Core_Enemigos → **Core_Disparo** |
| Spawn | `Temporal.Spawn.Pendientes["S<N>"] = {Tipo, Punto \| X,Y, Fuente, Encuentro?, Max*?}` + `Spawn.Hay = 1` | Combate_Misiones, Sistema_Encuentros → **Core_Spawn**; resultado en `Spawn.Resultados` (solo con Encuentro) |
| Stats | `Temporal.Mecha.Recalcular = 1` | Cualquiera → Mecha_Estadisticas; todos leen `Temporal.Mecha.Stats` |
| Guardado | `Guardado.SolicitudGuardado = 1`; ranura activa `Guardado.Ranura`; elegir ranura = `Ranura=N` + `CargaHecha=0` (Menu_Paneles) | Taller, base, pago → Sistema_Guardado |
| Escena | `Escenario.Transiciones.Solicitud{Modo:"Escena", Destino, Efecto}` | Menu, Sistema_Estados → Sistema_Transiciones |
| Sonido | `Temporal.Sonido.Pide.<Nombre> = 1`; `Temporal.Sonido.Musica = "<Tema>"` | Cualquiera → **Sistema_Sonido** |
| UI | `ConfigGame.UI.Layouts[escena]`, `MenuData[estado]`, `Textos.Activo[Clave]` | datos → Sistema_UI / MotorMenus |
