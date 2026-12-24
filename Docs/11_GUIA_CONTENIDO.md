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
4. **Botón en `MenuData.Contratos.Botones`**: copia uno y pon `Accion = Contrato_CT_xx`, `Clave = Btn_CT_xx`. El texto del botón se genera solo.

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
- Todas las piezas usan el mismo sprite (`Boss_Pieza`); se distinguen por escala y tinte. Para aspecto propio habría que añadir animaciones al objeto y un campo de datos que las elija.
- Armas del jugador: `NumDisparos` y `Dispersion` solo funcionan en enemigos; no crear escopetas para el jugador todavía.
