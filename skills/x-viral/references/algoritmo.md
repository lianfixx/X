# Lo que dice el código de X

Fuente: <https://github.com/xai-org/x-algorithm>, commit `303c941` (24/12/2026; `home-mixer/params/param.rs` y `vm-ranker/params.rs` sincronizados desde producción el 23/12/2026). Primera versión verificada el 10/11/2026 (commit `660cd74`) por tres agentes de IA que leyeron el código por separado, más comprobaciones directas y una revisión independiente; actualizada el 21/12/2026 contra `706805e` y el 28/12/2026 contra `303c941` por la revisión semanal, leyendo el diff de los parámetros y de cada archivo citado. Las rutas son del repositorio de X; cuando se abrevian, `scoring.rs`, `weights.rs` e `inputs.rs` son los de `xai-value-model/`, `filters/…` son los de `home-mixer/filters/` y `eventProcessing.strato` es `phoenix-rankall-strato/lib/eventProcessing.strato`.

Cuando `xviral.py pesos comparar` avise de cambios, este archivo se actualiza antes de seguir publicando.

## Cómo leer los números

1. **Los pesos multiplican probabilidades predichas, no conteos.** Para cada lector y cada post, el modelo (Phoenix) predice la probabilidad de cada acción; el puntaje es la suma de peso × probabilidad. X lo aclaró en el código el 14/08/2026 (`home-mixer/params/param.rs:474-502`, `xai-value-model/scoring.rs:30-58`, `README.md`): decir «un reporte cancela 468 likes» o «copiar el enlace vale 40 likes» es incorrecto. La probabilidad base de un reporte es más de mil veces menor que la de un like; por eso su peso es tan grande.
2. **Solo cuenta lo que pasa en Inicio.** Una acción entra al sistema si ocurre sobre un post servido en la línea de tiempo de Inicio. Llegar directo al post, por ejemplo coordinándose en un grupo de chat, «no tiene efecto en el ranking» (`home-mixer/params/param.rs:498-502`).
3. **Las recomendaciones son personales.** Los reportes o bloqueos de un grupo afectan sobre todo a lectores parecidos a ese grupo, no a todos.
4. **Son valores por defecto de producción.** Desde diciembre de 2026 X sincroniza desde producción los dos archivos, `home-mixer/params/param.rs` y `vm-ranker/params.rs` (README, «Experiments and Configuration»), y ya coinciden en todos los pesos que comparten. El puntaje vivo lo calcula `vm-ranker` (`ComputeValueModel = true`, `vm-ranker/params.rs:343-347`) con la misma fórmula de `xai-value-model/scoring.rs`; home-mixer solo usa su cálculo si esa llamada falla, y ahí faltan tres términos pequeños (tiempo en el perfil, continuación de video, tiempo futuro). X experimenta con una parte del tráfico, así que no todos los lectores ven exactamente estos valores.
5. **El sistema corrige la costumbre de cada lector.** Antes de sumar, `vm-ranker` recentra las probabilidades de like, respuesta, repost, cita, abrir el post, compartir, copiar el enlace y mandar por mensaje según lo que ese lector suele hacer comparado con el promedio (`UserDebiasEnabled = true`, fuerza 1.0, recorte 1.0; `vm-ranker/params.rs:405-428`, `vm-ranker/scoring/debias.rs`). Así, quien da like a todo no infla los posts que ve y pesa más lo que un lector hace fuera de su costumbre.
6. **Lo que no está en el repositorio no está probado.** X no publica las instrucciones del clasificador Grox ni algunas reglas, y oculta umbrales con valores ficticios, declarados como tales (`12.34`, `9.99`).

## Pesos de las acciones

`data/pesos.json` tiene la lista completa y vigente. Los principales:

| Acción que el modelo predice | Peso (igual en home-mixer y vm-ranker) |
|---|---|
| Acción de servidor `post_video` (ver abajo) | 25.0 |
| Copiar el enlace del post | 20.0 |
| Responder a un post original de alguien con quien el lector se sigue mutuamente | 5.0 + 15.0 |
| Citar | **7.0** (antes 5.0) |
| Responder | 5.0 |
| Mandarlo por mensaje directo | 5.0 |
| Seguir al autor desde el post | 4.0 |
| Compartir (menú) | 2.118 |
| Repostear | 1.0 |
| Like | 0.708 |
| Tiempo de lectura tras abrir el post | 0.385 |
| Abrir el post | 0.274 |
| Abrir un enlace | 0.2 |
| Ampliar foto, detenerse, clic en lo citado | 0.05 |
| Post original poco visto para el tamaño del autor (`post_unexplored`) | 0.02, ahora también fuera de red |
| Segundos en el perfil tras entrar a él | 0.01 por segundo (solo vm-ranker) |
| Clic al perfil | 0.0 |
| Pasar de largo sin detenerse | −0.02 |
| Bloquear al autor | −31.2 |
| Silenciar al autor | −58.8 |
| «No me interesa» | **−61.8** (antes −53.07 / −47.52) |
| Reportar | −234.0 |

La fórmula tiene 37 términos (`xai-value-model/scoring.rs:142-334`; eran 31 hasta el 18/12/2026). No hay término para foto, enlace, largo del texto, idioma ni hashtags: esas características entran solo como datos al modelo que predice.

- **`post_video` (25.0; el 10/11/2026 valía 0).** Es la probabilidad predicha de una acción de servidor llamada `SERVER_TWEET_POST_VIDEO` (etiqueta de entrenamiento `IsPostedVideo`; `phoenix/xrex/data/recsys/constants.py:86-88`, `home-mixer/params/param.rs:583-588`). El código publicado no explica qué la dispara: no es un multiplicador por llevar video ni un premio por subir video. Por el nombre parece la probabilidad de que el lector publique un video después de ver el post, pero eso es una inferencia. No usarlo como argumento para elegir formato.
- **`post_unexplored` (0.02).** Marca posts originales de menos de 24 horas con menos vistas que una meta proporcional a los seguidores del autor (3 % de los seguidores a las 24 horas; `phoenix/xrex/data/recsys/recsys_batch.py:137-165`). Desde diciembre también cuenta para lectores que no siguen al autor (`PostUnexploredIncludeOutOfNetwork = true`). Es un empujón pequeño a lo poco visto, no un cambio de juego.
- **Términos nuevos casi en cero:** tiempo predicho en los siguientes 5 minutos, centrado contra el resto del feed (0.000225), continuación de video (0.005) y video completo (0.0). Existe un modo multiplicativo de la fórmula, apagado (`ValueModelMode = weighted`).
- **Seis términos nuevos en 0 (24/12/2026):** «dormant in network» para like, repost, like o repost, tiempo de lectura y tiempo o like largos. Solo cuentan si el lector sigue al autor (`xai-value-model/scoring.rs:75-85` y `:291-331`, `vm-ranker/params.rs:96-131`). El código no explica qué es «dormant»; por el nombre parece la predicción para lectores poco activos, pero es una inferencia. Con peso 0 no cambian nada hoy.

Sobre el refuerzo de seguimiento mutuo: sube de 5 a 20 el peso de que **el lector responda**, cuando el post es original (ni respuesta ni repost) y autor y lector se siguen mutuamente (`xai-value-model/inputs.rs:21-25`, `weights.rs:142-149`). Historia: prueba A/B el 10/07/2026, lanzado en 20 el 13/07 y bajado a 15 el 24/07 (`docs/BIDIRECTIONAL_BOOST_CHANGE.md`).

## Ajustes después de la suma

Orden en `vm-ranker` (`vm-ranker/scoring/mod.rs:94-123`, `vm-ranker/scoring/value_model.rs:250-323`, `xai-value-model/scoring.rs:520-572`): corrección por lector → suma y desplazamiento → empujón de arranque → diversidad de autor × descuento fuera de red → quitar contenido repetido → selección por diversidad.

| Ajuste | Valor hoy | Dónde |
|---|---|---|
| Puntajes negativos | Todo post con suma negativa queda comprimido por debajo de cualquier post positivo (`NEGATIVE_SCORES_OFFSET = 0.001`). | `weights.rs:4`, `scoring.rs:371-380` |
| Señales que no cuentan por etiqueta | Si Grox marca el post como hecho para provocar respuestas, compartidos o clics, esas predicciones se borran de la suma: con `PROMOTES_REPLIES` no cuenta responder (y también se marcan los clics); con `PROMOTES_SHARES` no cuentan compartir, copiar el enlace ni mandar por mensaje; con `PROMOTES_CLICKS` no cuentan abrir el post ni el tiempo de lectura después. **Activo por defecto.** Existe además un interruptor apagado para que, si el post citado tiene `PROMOTES_SHARES`, la cita también pierda compartir (`VMRankerPropagateQuotedPromotesShares = false`, `home-mixer/scorers/vm_ranker.rs:191`). Under the Hood lo explica así: «no se cuentan al ordenar este post en Inicio». | `home-mixer/scorers/vm_ranker_engagement_labels.rs:27-35`, `vm-ranker/scoring/value_model.rs:224-249`, `vm-ranker/params.rs:387-392`, `under-the-hood/strato/lib/underTheHoodLabels.strato:111-125` |
| Empujón de arranque | A un post por petición se le sube el puntaje al del lugar 16; después se le aplican los ajustes de abajo, así que un post de fuera de red termina más abajo. Requisitos: post original, autor con hasta **50,000** seguidores, menos de **2 horas** de publicado, menos de **200** vistas en Inicio, ya dentro del 97 % superior de los candidatos con puntaje y, **nuevo**, escrito en un idioma que el lector entiende (si X conoce sus idiomas). Entre los que cumplen se elige por sorteo ponderado por likes por vista (un post con cero likes puede salir). No aplica en feeds de tema y depende de grupos de experimento. | `home-mixer/scorers/author_cold_start.rs:95-131` y `:356-362`, `param.rs:779-858` |
| Diversidad de autor | El segundo post del mismo autor en un feed vale ×0.625, el tercero ×0.4375, con piso ×0.25 (0.75 × 0.5^k + 0.25). | `vm-ranker/params.rs:259-276`, `scoring.rs:393-395` |
| Fuera de red | ×0.75 para posts de cuentas que el lector no sigue, **y también** para respuestas y reposts de cuentas que sí sigue. ×0.5 en feeds de tema. Hay factores nuevos para tratar por separado interacción y tiempo de lectura, apagados (−1). | `vm-ranker/params.rs:277-330`, `scoring.rs:416-453` |
| Contenido repetido | **Nuevo y activo.** Del mismo post original, del post citado o de la misma imagen o video (por identificador o por huella MD5 del archivo) sobrevive en cada feed solo el de mayor puntaje; los demás se descartan. Subir la misma imagen que ya circula, o citar un post que ese lector también tiene en su feed, pone a competir las dos piezas. | `vm-ranker/scoring/content_dedup.rs`, `vm-ranker/params.rs:393-404` |
| Selección por diversidad (DPP) | De los 150 mejores elige hasta 50 que no se parezcan entre sí (θ = 0.65). Los elegidos conservan su puntaje; los demás quedan en 0. | `vm-ranker/params.rs:349-373`, `vm-ranker/args.rs:18-19`, `vm-ranker/dpp.rs` |

Existen y están **apagados** por defecto: un descenso de ×0.3 para posts de fuera de red con muchos reposts por like o muchas aperturas de enlace (`NegativityDemotionEnabled = false`, `vm-ranker/params.rs:453-494`, `vm-ranker/scoring/negativity_demotion.rs`) y un ajuste por un modelo «crítico» (`CriticWeight = 0.0`). Si X los enciende, la revisión semanal lo verá.

El reporte de Santi decía que el empujón era para cuentas de hasta 1,000 seguidores con menos de 1,000 vistas: esos umbrales cambiaron.

## De dónde salen los candidatos

Cada vez que alguien abre Para ti (`home-mixer/candidate_pipeline/phoenix_candidate_pipeline.rs`):

- El modelo que puntúa lee las últimas **2,048** acciones del lector (antes 1,024), consultadas en cada petición; la recuperación sigue con 1,024 (`param.rs:1398-1409`).
- Fuentes activas por defecto: hasta 1,200 posts de cuentas que sigue (Thunder), 1,000 de la recuperación de Phoenix, 800 de SimClusters y 500 de una lista de populares.
- 23 filtros antes de puntuar (el de contenido adulto leve está apagado por defecto; el nuevo del 24/12/2026 quita posts de casas de apuestas con licencia que el lector no sigue, apagado salvo para lectores en Australia y Reino Unido que lo pidieron, `filters/licensed_gambling_content_filter.rs`; no toca a México): duplicados, más de 48 horas, propios, ya vistos, autores bloqueados o silenciados, palabras silenciadas, y **reposts y respuestas de cuentas que el lector no sigue** (`filters/oon_retweet_reply_filter.rs`).
- Se toman los 50 mejores, pasan por el filtro de visibilidad y quedan 35. Con módulos, la respuesta tiene hasta 48 elementos (`home-mixer/params/config.rs:20-25`).
- Por conversación sobrevive un solo post, el de mayor puntaje (`filters/dedup_conversation_filter.rs`). Entre un post y su repost queda el que llegó primero (`filters/retweet_deduplication_filter.rs`).

## Cómo llega un post a quien no sigue al autor

Índices de recuperación (`phoenix-rankall-strato/…/phoenixRankAllCandidateProcessor.strato:538-600`, `phoenix-rankall/src/config/mod.rs`):

- Quedan fuera: posts de comunidades, reposts, y posts marcados por el filtro de visibilidad o como contenido adulto.
- **Las citas pasan** como post original.
- Las respuestas no entran al índice principal, pero tienen índices propios (`1fav_reply`, `32fav_reply`) cuando reciben likes; las respuestas a uno mismo no entran. El reporte de Santi decía que nunca se indexan; hoy no es así, aunque el filtro de arriba las sigue quitando de Para ti para no seguidores.
- El índice que alimenta Inicio (`1fav_1day`) se escribe cuando llega un like. El primero dispara la indexación (con unos 2 minutos de retraso del flujo) y hay reintentos al llegar a 2, 4, 8… likes. Las copias del índice se publican cada 180 segundos.
- Existe un índice `tail` para autores con menos de 1,000 seguidores que admite posts con 0 likes, pero pertenece a una fuente (`EnableSidSource`) **apagada por defecto**. No contar con él.
- La recuperación compara el historial del lector con el post (modelo de dos torres). Para Inicio se entrena con likes y, desde octubre de 2026, también con posts en los que la gente se detiene a leer (`phoenix/xrex/configs/xrecsys_two_tower.py:288-301`).
- SimClusters: un post hereda los intereses de quienes le dan like (vida media de 8 horas) y se sirve a lectores afines.

**Consecuencia práctica:** quién interactúa primero orienta a quién se le enseña después. Y solo vale si esa persona vio el post en su Inicio.

## El reloj

| Momento | Qué pasa |
|---|---|
| 0 a 2 h | Ventana del empujón de arranque (menos de 200 vistas en Inicio). |
| Primer like | Entra al índice de descubrimiento. |
| 24 h | Sale de los índices de un día (`1fav_1day`, `post_creation`). Se mide desde la publicación. |
| 48 h | Fuera de Para ti (`MAX_POST_AGE`), de Thunder y de SimClusters. |
| 72 h | SimClusters ignora likes sobre posts de 3 días o más. |

No existe una variable de velocidad ni de «hora dorada». Sí existen estas ventanas.

Video: para entrar a los índices de video, **todas** las piezas del post deben ser video de más de 10 segundos; un clip corto o una imagen añadida lo descalifica (`eventProcessing.strato:403-418`). Esos índices tienen ventanas más largas que las de un post normal (la mayoría de 48 a 720 horas). Desde diciembre, un video que un modelo de X marca como generado por IA entra además a un índice propio (`ai_video_model`, `phoenixRankAllCandidateProcessor.strato:383-385` y `:413-421`); el código publicado no dice que eso lo castigue ni lo premie. Los pesos de ver video siguen en 0 o casi; el de `post_video` (25) no es un premio por formato (ver «Pesos de las acciones»). X ya etiqueta videos con marca de agua de terceros, casi estáticos o de baja resolución y manda esas etiquetas al ranking, pero en el código publicado `vm-ranker` todavía no las usa (`home-mixer/scorers/vm_ranker_engagement_labels.rs:42-48`).

Idioma: no hay filtro que exija coincidencia de idioma, pero el idioma del post y del lector sí son datos del modelo, y desde diciembre el empujón de arranque solo se da con lectores que entienden el idioma del post. Decir que «el idioma no cuenta» es ir más lejos que el código.

Editar: solo se descartan las versiones viejas; no hay castigo por editar.

## Visibilidad y etiquetas

No hay un interruptor secreto: hay reglas con nombre en `visibility-filtering/rules/levels.rs` (el archivo `registry.rs` que cita el reporte de Santi ya no existe).

- Posts de cuentas que el lector sigue: nivel `TimelineHome`, **41 reglas** (la nueva retiene posts de apuestas donde la ley local lo exige).
- Posts recomendados a quien no sigue al autor: esas 41 **más 25** (66 en total; `visibility-filtering/rules/levels.rs:407-454`). Once de las 25 son etiquetas de cuenta: sacan todos los posts del autor de las recomendaciones a quienes no lo siguen, mientras sus seguidores no notan nada. Eso es lo que se suele llamar *shadowban*.

| Etiqueta | Qué la dispara | Efecto | Duración |
|---|---|---|---|
| `SpamHighRecall` (cuenta) | Señal `llm_slop_user`, cuenta que publica sobre todo spam, fijar un post con enlace malo. | Todos los posts fuera de las recomendaciones a no seguidores. | **7 días** por `llm_slop_user` (el reporte de Santi decía 30). |
| `SpamHighRecall` (post) | Texto sin sentido, respuestas en ráfaga, categorías de spam de Grox, enlace de mala reputación. | Ese post fuera de recomendaciones a no seguidores y de notificaciones. | 30 días en las dos primeras; las demás sin caducidad declarada. |
| `RiskyHighVizReply` | Señal `llm_slop_post`; respuesta en hilo ajeno con puntaje de spam ≥ 0.97. | Se usa en notificaciones de menciones y respuestas a no seguidores, no en Para ti. | 30 y 14 días. |
| `COPYPASTA_SPAM` | Grupos de texto duplicado. | Ninguna regla publicada la lee. | Sin caducidad. |
| `SPAM` | Enlace con veredicto «BAD», aplicado también a posts antiguos. | Invisible para todos menos el autor. | — |
| `MALICIOUS_URL`, `DO_NOT_AMPLIFY` | Reputación del dominio enlazado. | Fuera de recomendaciones a no seguidores. | — |
| Contenido sensible (cuenta) | 3 de los últimos 5 posts con la etiqueta, en 60 días. | Todo fuera de recomendaciones. | 7 días. |
| `FOSNR_CIVIC_INTEGRITY`, `FOSNR_VIOLENT_SPEECH`, conducta de odio, abuso | Según la herramienta oficial, «en respuesta a un reporte de usuario». | Invisible para todos menos el autor, que ve un aviso apelable. | — |
| Retención legal por país | Orden legal o ley local. | El post no se muestra en ese país. | — |

Precisiones que importan:

- **Qué es `llm_slop`**: el código solo muestra el nombre de la señal (literalmente «bazofia de modelo de lenguaje») y su consecuencia. Qué la dispara exactamente no está publicado. Que apunte a texto de IA publicado sin editar es una inferencia a partir del nombre, razonable pero no demostrada.
- **Anzuelo de interacción**: Grox clasifica `SpamEngagementBaiting`, `SpamEngagementFarming`, `SpamCardManipulation` y, nuevo, `SpamPromotesShares` **sin exención** para cuentas grandes: ponen la etiqueta de spam (`grox/flows/ptos/task_write_safety_post_annotations_result_sink.py:236-286`). `SpamPromotesReplies` y `SpamPromotesClicks` no ponen la etiqueta de spam, pero sí `PROMOTES_REPLIES` o `PROMOTES_CLICKS`, que borran esas señales del puntaje (ver «Ajustes después de la suma»). Un post que Grox lea como hecho para pedir respuestas, compartidos o clics pierde esas señales aunque no lo marque como spam. Las tres categorías `SpamPromotes…` son nuevas desde el 10/11/2026.
- **Escudo de cuenta grande**: en las reglas de botmaker y Grox, puntaje de reputación `user-cred-v2` ≥ 54 (o ≥ 66 para spam de respuestas); los 25,000 seguidores solo cuentan si no hay puntaje. En el servicio que aplica `llm_slop_user` los umbrales de exención son ficticios (`12.34`), es decir, desconocidos. Una cuenta nueva no tiene escudo en ningún caso.
- **Automatización** (`bdsm/`): un modelo mira secuencias de acciones; cuenta ráfagas con menos de un segundo entre acciones e interacciones sobre posts que nunca se mostraron en pantalla. Los umbrales están ocultos.
- **Acortadores**: no hay castigo específico. El veredicto se calcula sobre el destino final de la cadena de redirecciones (`scarecrow/legacy/UrlVerdictRegistry.scala:67-79`). Lo que cuenta es el dominio de destino.
- **Agatha** (reportes y bloqueos frente a likes de no seguidores): sus etiquetas duran una semana y, en lo publicado, afectan a búsqueda y notificaciones, no a Para ti. Cada persona que reporta cuenta contra un máximo de 100 cuentas.
- **Fallas del sistema**: no siempre se resuelven a favor del autor. Si falla la consulta de etiquetas, el post se trata como sin etiqueta; si el post falta en la respuesta del filtro, se descarta.
- **Política**: no hay reglas para México ni una categoría general de «contenido político». El filtro electoral de Brasil se retiró de home-mixer el 26/10/2026; queda una regla que solo aplica a lectores en Brasil. Grox enumera integridad cívica pero no la clasifica, y su etiqueta automática de insultos solo se aplica a posts en inglés. El riesgo real para opinión política está en los pesos negativos (silenciar, «no me interesa», bloquear, reportar) y en los reportes que acaban en una etiqueta `FOSNR`.

## Under the Hood

Herramienta oficial, en piloto: <https://x.com/i/jf/under_the_hood>. Muestra las etiquetas que limitan la visibilidad de la cuenta y de sus posts y, desde septiembre de 2026, las retenciones legales por país.

Requisitos (`under-the-hood/strato/columns/underTheHoodReport.User.strato:18-22`): cuenta de al menos **365 días** y 10 o más posts en el mes anterior. El reporte de un mes sale unos 10 días después de que termina. Depende de un interruptor que X va abriendo.

**Una cuenta nueva no puede usarla durante su primer año.** Mientras tanto, la señal a vigilar es: los seguidores interactúan como siempre pero dejan de llegar lectores nuevos.

## Lo que el código no respalda

| Se dice | En el código |
|---|---|
| «Los enlaces matan el alcance» | Abrir un enlace pesa +0.2. Cuenta la reputación del dominio. |
| «Los hashtags penalizan» | No aparecen en el cálculo. Tampoco premian. |
| «Hay una hora dorada» | No hay variable de velocidad. Hay ventanas de 2, 24 y 48 horas. |
| «Premium te sube en el feed» | No hay peso ni multiplicador por suscripción en el ranking. |
| «Importa la proporción seguidores/seguidos» | No aparece. |
| «Los hilos tienen ventaja» | Al revés: un post por conversación en cada feed. |
| «Hay que optimizar para clics al perfil» | El clic pesa 0; el tiempo en el perfil después, 0.01 por segundo. Seguir desde el post pesa 4. |
| «Una acción vale N likes» | Lectura incorrecta de los pesos, según el propio código. |

«No está en el código publicado» no prueba que no exista en otra parte de X.

## Límites de este análisis

- Lo verificó una IA leyendo código, sin ejecutarlo ni medir cuentas reales. Describe reglas, no resultados.
- Los valores son los publicados el 18/12/2026 (sincronizados el 17/12) y X experimenta de forma continua.
- No se publican las instrucciones de Grox (qué cuenta exactamente como texto de IA o como anzuelo), algunos umbrales ni algunas reglas.
- El modelo que predice las probabilidades es aprendido: ningún documento puede decir cuánto alcance tendrá un post.
