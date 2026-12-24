# 14 · Librerías JavaScript

Viven en un evento JavaScript de su externo. Cada una se registra en `runtimeScene.getGame()` con `version` y no depende de las otras. Si una falla, se corrige en su externo; ningún evento llama a sus funciones, solo leen y escriben variables.

| Librería | Externo | Lee | Escribe | Contrato |
|---|---|---|---|---|
| `mcNav` | `Sistema_Navegacion` | `Obstaculo`, `Jugador_Mecha`, `Temporal.Escenario`, `Comportamiento.DistDeteccion` | `Percepcion.{Visible, Alerta, AnguloNav}` de `Enemigo` y `Boss_Pieza` | Rejilla de 32 px con distancias desde el jugador; se recalcula al cambiar este de celda, como mucho cada 0,2 s. El coste casi no depende del número de enemigos. Los obstáculos se leen de nuevo si cambia su cantidad, no si se mueven |
| `mcFx` | `Sistema_Efectos` | objetos vivos, `Datos.Efectos`, `Datos.Proyectiles` | dibuja en `FxPintor`; `Temporal.Camara.Sacudida` | Solo observa. Máximo 350 partículas |
| `mcSonido` | `Sistema_Sonido` | `Temporal.Sonido`, `Datos.Sonidos`, `Datos.Musica`, `Perfil.Audio` | pone a 0 cada petición atendida | Peticiones iguales en un fotograma suenan una vez; `MinEntre` limita la repetición. Música en el canal 1 |

El bloque de `Controles_Tactiles` (multitáctil) no es una librería: solo publica `Temporal.Tactil`.
