# 11 · Guía para añadir contenido (solo datos)

Todo lo de abajo se edita en **Variables globales > Datos / MenuData** dentro de GDevelop. No hace falta tocar eventos.

## Añadir un jefe por piezas
1. **Una entrada por pieza en `Datos.Enemigos`.** Copia una existente (`AC_Nucleo`, `AC_Generador`, `AC_BrazoRafaga`, `AC_BrazoCanon`, `AC_Piernas`) y cambia `Nombre`, `IntegridadMax`, `Tinte` ("R;G;B"), `Escala` y el ataque (`AtaqueTipo` Disparo/Rafaga/Area, `Dano`, `IntervaloAtaque`…). `Familia` debe seguir siendo `Jefe`.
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
2. En el objeto `Enemigo`, añade una animación **con el mismo nombre** y escríbelo en `Animacion`. El dibujo mira a la derecha.
3. Ataque: `AtaqueTipo` (Contacto, Disparo, Rafaga, Area, Ninguno) y `Proyectil` (clave de `Datos.Proyectiles`).
4. Opcional: `ModDano.<TipoDano>` (0.5 = recibe 50 % más, -0.4 = 40 % menos). El HUD enseña solo la debilidad.
5. Altura: `Salto` (velocidad; 235 sube 50, 0 = no salta), `Evasion` (0-1) y `Vuelo` (altura fija). Con `Equipo{Slot: pieza}` se dibuja con piezas reales, como `Rival`.

## Añadir un arma de fuego
1. Copia una entrada de `Datos.Armas`. `NumDisparos` y `Dispersion` (grados entre disparos) hacen abanicos; `Proyectil` decide aspecto, tipo de daño, sonido, `Explosion` (radio) y `Giro` (guiado, necesita objetivo fijado).
2. Crea su pieza (siguiente apartado) con `Tipo = "Brazo"` u `"Hombro"` y `Arma`.

## Añadir una pieza
1. Copia una entrada de `Datos.Componentes`. Pon solo los `Mod_*` que cambien algo (`Mod_Res_Explosivo = 20`, `Mod_Salto`, `Mod_Planeo`…).
2. Añádela con 0 en `Perfil.Inventario.Componentes`.
3. Dibujo: animación con el mismo ID en el objeto `MechaPieza` (128×128, mirando a la derecha, origen en el centro).
4. Traducción en `Idiomas.Traducciones.en.Datos.Componentes`.

## Colocar una colina
Arrastra `Colina` al mapa, dale tamaño y pon `Nivel` (34 = un salto; 68 = encima de otra). Para subir andando, `Rampa` con el mismo `Nivel` y `Hacia` (E, O, N, S = lado alto). Se pueden solapar.

## Añadir una instalación de la base
Copia una entrada de `Datos.Instalaciones`: `Max`, costes por nivel y `Efecto` con cualquier `Mod_*`. Aparece sola; caben 6 en pantalla.

## Añadir una opción o un idioma
- Opción: variable en `Opciones`, entrada en `ConfigGame.Opciones.Lista` y texto `Op_<ID>`. Si no la lee nadie más, añade su efecto en `mcOpciones`.
- Idioma: `Idiomas.Orden`, `Idiomas.Lista` y una copia de `Idiomas.Traducciones.en`. El validador dice lo que falta.

## Añadir una misión
En `Datos.Misiones.CT_xx`: `Objetivo.Tipo` = `Eliminar`, `Sobrevivir` (con `Tiempo` en segundos) o `Destruir` (unidades con `Objetivo = 1`, como `Generador`). Unidades: `Refuerzos` (desde el inicio) o `Encuentros` (oleadas; ver `Datos.Encuentros.Oleada_1`). `SinColocados = 1` retira las del mapa. Después, la lista (paso 4 de los jefes). Máximo 12 `Refuerzos`; para más, `Encuentros`.

## Añadir un sonido
Archivo en `assets/`, recurso en el proyecto, entrada en `Datos.Sonidos`, y una línea en `Sistema_Sonido` grupo 2 (precarga). Para que suene: `Temporal.Sonido.Pide.<Nombre> = 1`.

## Añadir un arma cuerpo a cuerpo
1. Copia `Datos.Armas.ESPADA_LASER_01`. Campos: `Clase = "Melee"`, `Dano`, `Impacto` (rompe estabilidad), `Alcance` (radio del tajo), `Arco` (grados), `Cadencia` (s entre tajos), `CostoEnergia`, `EmbestidaVel`, `EmbestidaDuracion`, `Recuperacion`.
2. Crea su pieza en `Datos.Componentes` (copia `ARM_ESPADA_LASER_01`, `Tipo = "Brazo"`, `Arma = <ID>`, `Precio` > 0 para venderla).
Cualquier campo nuevo se lee directo de `Datos.Armas[Melee.Arma]` en `Combate_Armas` G2.

## Ajustar el movimiento (sin eventos)
- `ConfigGame.Movimiento`: `Velocidad`, `Aceleracion`, `Desaceleracion`, `VelocidadBoost` (Quick Boost), `TasaBoost` (lo seco que es el esquive), `Asalto.{RetardoActivacion, Velocidad, CosteInicio, Consumo, Giro, Tasa}`.
- `ConfigGame.Energia`: `Max`, `Regeneracion`, `Recuperacion` (espera tras gastar), `CosteBoost`, `DuracionBoost`, `CooldownBoost`, `Sobrecarga` (bloqueo al vaciarse).
- `ConfigGame.Estabilidad.Jugador`: `Base`, `DuracionTambaleo`, `FactorVelocidadTambaleo` (0 = inmóvil), `FactorDano`, `MultDanoAturdido`, `InvulnerabilidadPost`.
- Las piezas (`Mod_VelocidadBoost`, etc.) modifican Quick Boost y Assault Boost a la vez.

## Límites conocidos
- Las piezas de jefe eligen su dibujo con `Animacion` (animaciones `Jefe_*` del objeto `Boss_Pieza`) y su color con `Tinte`.
- Al terminar, pasar `python Herramientas/validar.py`.
