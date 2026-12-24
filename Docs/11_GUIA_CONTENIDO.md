# 11 · Guía para añadir contenido (solo datos)

Todo lo de abajo se edita en **Variables globales > Datos / MenuData** dentro de GDevelop. No hace falta tocar eventos.

## Añadir un jefe por piezas
1. **Una entrada por pieza en `Datos.Enemigos`.** Copia una existente (`AC_Nucleo`, `AC_Generador`, `AC_BrazoRafaga`, `AC_BrazoCanon`, `AC_Piernas`) y cambia `Nombre`, `Stats.IntegridadMax`, `Configuracion.Tinte` ("R;G;B"), `Configuracion.Escala` y el ataque (`Ataque.Tipo` Disparo/Rafaga/Area, `Stats.Dano`, `Ataque.Intervalo`…). `Comportamiento.Familia` debe seguir siendo `Jefe`.
   - Opcional `Fases.<n>`: valores de ataque que la pieza usa al entrar en la fase n (ver `AC_BrazoRafaga`).
2. **El jefe en `Datos.Jefes.<ID>`** (copia `Jefe_AC_Goliat`):
   - `Orden`: "1","2"… → nombre de cada slot, en orden de aparición. **El núcleo se llama siempre `Nucleo`.**
   - `Partes.<Slot>`: `Tipo` (clave de Datos.Enemigos), `Rol` (`Nucleo` o cualquier otro texto), `OffX`, `OffY` (posición respecto al centro).
   - Reglas de puzzle opcionales por pieza:
     | Campo | Efecto |
     |---|---|
     | `Escudo = 1` | Mientras esta pieza viva el núcleo es inmune y no abre ventanas. |
     | `AlDestruir.AbrirNucleo = s` | Al destruirla abre el núcleo s segundos de inmediato. |
     | `AlDestruir.ReducirProteccion = 1` | Acorta la fase protegida y alarga la vulnerable (usa `BonoCanon`). |
     | `AlDestruir.Ralentizar = f` | Multiplica el periodo de patrulla (2 = mitad de velocidad). |
     | `Mensaje = "texto"` | Aviso de 2,5 s en el panel del jefe. |
   - `Fases."1"`, `"2"`…: `Amplitud`, `Periodo`, `Protegido`, `Vulnerable`; desde la 2 añade `Umbral` (0-1 de vida del núcleo). El HUD dibuja una marca por cada umbral.
3. **Contrato en `Datos.Misiones.CT_xx`**: `Tipo = "Jefe"`, `Jefe = <ID>`, `Escenario`, `Requiere`, recompensas.
4. **Lista de contratos**: añade `CT_xx` a `MenuData.Contratos.Lista`. La ficha se genera sola.

## Añadir un enemigo
1. Copia una entrada de `Datos.Enemigos` (`Asalto`, por ejemplo) con otro nombre.
2. En el objeto `Enemigo`, añade una animación **con el mismo nombre** y escríbelo en `Configuracion.Animacion`. El dibujo mira a la derecha.
3. Ataque: `Ataque.Tipo` (Contacto, Disparo, Rafaga, Area, Ninguno) y `Ataque.Proyectil` (clave de `Datos.Proyectiles`).
4. Opcional: `ModDano.<TipoDano>` (0.5 = recibe 50 % más, -0.4 = 40 % menos). El HUD enseña solo la debilidad.
5. `Altura`: `Salto` (velocidad; 235 sube 50, 0 = no salta), `Evasion` (0-1), `Vuelo` (altura fija) y `VueloMax` (hasta dónde sube a por ti; 0 = no vuela). Con `Equipo{Slot: pieza}` se dibuja con piezas reales, como `Rival`.

## Añadir un arma de fuego
1. Copia una entrada de `Datos.Armas`. `NumDisparos` y `Dispersion` (grados entre disparos) hacen abanicos; `Proyectil` decide aspecto, tipo de daño, sonido, `Explosion` (radio) y `Giro` (guiado, necesita objetivo fijado).
2. Crea su pieza (siguiente apartado) con `Tipo = "Brazo"` u `"Hombro"` y `Arma`.

## Añadir una pieza
1. Copia una entrada de `Datos.Componentes`. Pon en `Mod` y `Res` solo lo que cambie algo (`Mod.Salto`, `Mod.Techo`, `Mod.ConsumoVuelo`, `Res.Explosivo = 20`…). El `Peso` también decide la agilidad.
2. Añádela con 0 en `Perfil.Inventario.Componentes`.
3. Dibujo: animación con el mismo ID en el objeto `MechaPieza` (128×128, mirando a la derecha, origen en el centro).
4. Traducción en `Idiomas.Traducciones.en.Datos.Componentes`.

## Añadir un mapa
1. En GDevelop, crea un **diseño externo** `Mapa_05` asociado a la escena `Combate` (o duplica `Mapa_04`) y coloca terreno, `PuntoSpawn` y `Luz`.
2. Entrada en `Datos.Escenarios`: `Nombre`, `Mapa = "Mapa_05"`, `Bioma`, `Ancho`, `Alto`, `Margen`.
3. Úsala en una misión (`Escenario`). No hay que crear escena ni eventos.

### Terreno (niveles)
Cada pieza se estira en el editor y lleva `Nivel`, la altura de su parte de arriba. Se pueden solapar: manda la más alta.
| Objeto | Para qué | Nivel recomendado |
|---|---|---|
| `Obstaculo` | Muros y cajas | 48: se salta por encima |
| `Colina` | Mesetas naturales | 34 = un salto; 68 = encima de otra |
| `Edificio` | Azoteas con fachada | 60, 110 y 150: tres pisos bien distintos |
| `Plataforma` | Puentes; se pasa por debajo y por encima | 50 o más, o el mecha no cabe (el validador avisa) |
| `Rampa` | Subir andando. `Hacia` = lado alto (E, O, N, S); `Desde` = altura del lado bajo | El `Nivel` del sitio al que llega |

Consejos: el salto normal sube unos 50 y el techo de vuelo base es 150, así que todo lo obligatorio debe quedar por debajo. Deja siempre una rampa a la primera azotea: las orugas no vuelan. Separa los niveles al menos 40 para que se distingan. Los enemigos de suelo no usan los puentes: pon arriba drones, torretas o duelistas.

### Luces
Arrastra `Luz`: `Radio`, `Color` ("R;G;B") y `Altura`. Una luz alumbra lo que está a su altura o más abajo; en una azotea de `Nivel` 60 pon `Altura` 68. El ambiente está en `Datos.Biomas.<ID>.Luz.Ambiente`: no bajes de unos 110 por canal o los enemigos se pierden. Se dibujan como mucho 44 luces a la vez, las visibles primero.

### Bioma
Copia una entrada de `Datos.Biomas` y cambia colores: suelo, relieve, ambiente y dirección del sol. El mismo mapa con otro bioma parece otro sitio.

## Añadir una instalación de la base
Copia una entrada de `Datos.Instalaciones`: `Max`, costes por nivel y `Efecto` con cualquier `Mod` o `Res`. Aparece sola; caben 6 en pantalla.

## Añadir una opción o un idioma
- Opción: variable en `Opciones`, entrada en `ConfigGame.Opciones.Lista` y texto `Op_<ID>`. Si no la lee nadie más, añade su efecto en `mcOpciones`.
- Idioma: `Idiomas.Orden`, `Idiomas.Lista` y una copia de `Idiomas.Traducciones.en`. El validador dice lo que falta.

## Añadir una misión
En `Datos.Misiones.CT_xx`: `Objetivo.Tipo` = `Eliminar`, `Sobrevivir` (con `Tiempo` en segundos) o `Destruir` (unidades con `Configuracion.Objetivo = 1`, como `Generador`). Unidades: `Refuerzos` (desde el inicio) o `Encuentros` (oleadas; ver `Datos.Encuentros.Oleada_1`). `SinColocados = 1` retira las del mapa. Después, la lista (paso 4 de los jefes). Máximo 12 `Refuerzos`; para más, `Encuentros`.

## Añadir un sonido
Archivo en `assets/`, recurso en el proyecto, entrada en `Datos.Sonidos`, y una línea en `Sistema_Sonido` grupo 2 (precarga). Para que suene: `Temporal.Sonido.Pide.<Nombre> = 1`.

## Añadir un arma cuerpo a cuerpo
1. Copia `Datos.Armas.ESPADA_LASER_01`. Campos: `Clase = "Melee"`, `Dano`, `Impacto` (rompe estabilidad), `Alcance` (radio del tajo), `Arco` (grados), `Cadencia` (s entre tajos), `CostoEnergia`, `EmbestidaVel`, `EmbestidaDuracion`, `Recuperacion`.
2. Crea su pieza en `Datos.Componentes` (copia `ARM_ESPADA_LASER_01`, `Tipo = "Brazo"`, `Arma = <ID>`, `Precio` > 0 para venderla).
Cualquier campo nuevo se lee directo de `Datos.Armas[Melee.Arma]` en `Combate_Armas` G2.

## Ajustar el movimiento (sin eventos)
- `ConfigGame.Movimiento`: `Velocidad`, `Aceleracion`, `Desaceleracion`, `VelocidadBoost` (Quick Boost), `TasaBoost` (lo seco que es el esquive), `Asalto.{RetardoActivacion, Velocidad, CosteInicio, Consumo, Giro, Tasa}`.
- `ConfigGame.Movimiento.Agil`: cuánto ganan velocidad, esquiva y enfriamiento los montajes ligeros. `ConfigGame.Alturas.Vuelo`: `Techo`, `Subida`, `Consumo`, `Mantener` (fracción del consumo al quedarse quieto).
- `ConfigGame.Camara`: `AlejaAltura`, `AlejaVelocidad`, `Encuadre`, `GolpeEsquiva`, `GolpeCaida`. `ConfigGame.Luz`: tamaños y colores de las luces móviles.
- `ConfigGame.Energia`: `Max`, `Regeneracion`, `Recuperacion` (espera tras gastar), `CosteBoost`, `DuracionBoost`, `CooldownBoost`, `Sobrecarga` (bloqueo al vaciarse).
- `ConfigGame.Estabilidad.Jugador`: `Base`, `DuracionTambaleo`, `FactorVelocidadTambaleo` (0 = inmóvil), `FactorDano`, `MultDanoAturdido`, `InvulnerabilidadPost`.
- Las piezas (`Mod.VelocidadBoost`, etc.) modifican Quick Boost y Assault Boost a la vez.

## Límites conocidos
- Las piezas de jefe eligen su dibujo con `Configuracion.Animacion` (animaciones `Jefe_*` del objeto `Boss_Pieza`) y su color con `Configuracion.Tinte`.
- Al terminar, pasar `python Herramientas/validar.py`.
