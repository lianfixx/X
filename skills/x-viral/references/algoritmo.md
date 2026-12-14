# Lo que dice el código de X

Fuente: <https://github.com/xai-org/x-algorithm>, commit `0045f53` (11/12/2026; `param.rs` y `vm-ranker/params.rs` sincronizados desde producción el 10/12/2026). Verificado por primera vez el 10/11/2026 (commit `660cd74`) por tres agentes de IA que leyeron el código por separado, más comprobaciones directas y una revisión independiente; actualizado el 14/12/2026 contra `0045f53` leyendo el diff y releyendo cada archivo citado que cambió. Lo que cambió ese mes está en «Cambios del 14/12/2026», al final. Las rutas son del repositorio de X; cuando se abrevian, `scoring.rs`, `weights.rs` e `inputs.rs` son los de `xai-value-model/`, `filters/…` son los de `home-mixer/filters/` y `eventProcessing.strato` es `phoenix-rankall-strato/lib/eventProcessing.strato`.

Cuando `xviral.py pesos comparar` avise de cambios, este archivo se actualiza antes de seguir publicando.

## Cómo leer los números

1. **Los pesos multiplican probabilidades predichas, no conteos.** Para cada lector y cada post, el modelo (Phoenix) predice la probabilidad de cada acción; el puntaje es la suma de peso × probabilidad. X lo aclaró en el código el 14/08/2026 (`home-mixer/params/param.rs:467-495`, `README.md`): decir «un reporte cancela 468 likes» o «copiar el enlace vale 40 likes» es incorrecto. La probabilidad base de un reporte es más de mil veces menor que la de un like; por eso su peso es tan grande.
2. **Solo cuenta lo que pasa en Inicio.** Una acción entra al sistema si ocurre sobre un post servido en la línea de tiempo de Inicio. Llegar directo al post, por ejemplo coordinándose en un grupo de chat, «no tiene efecto en el ranking» (`home-mixer/params/param.rs:491-495`).
3. **Las recomendaciones son personales.** Los reportes o bloqueos de un grupo afectan sobre todo a lectores parecidos a ese grupo, no a todos.
4. **Son valores por defecto.** `home-mixer/params/param.rs` y `vm-ranker/params.rs` leen los mismos interruptores en producción. Desde el 10/12/2026 los dos se sincronizan desde producción y coinciden en todos los pesos que comparten; `vm-ranker` tiene además tres pesos chicos propios (tiempo en el perfil 0.01, continuar viendo video 0.005, y uno en 0). El puntaje vivo lo calcula `vm-ranker` (`ComputeValueModel = true`, `vm-ranker/params.rs:301-306`); home-mixer solo sirve su cálculo si esa llamada falla.
5. **Lo que no está en el repositorio no está probado.** X no publica las instrucciones del clasificador Grox ni algunas reglas, y oculta umbrales con valores ficticios, declarados como tales (`12.34`, `9.99`).

## Pesos de las acciones

`data/pesos.json` tiene la lista completa y vigente. Los principales:

| Acción que el modelo predice | home-mixer | vm-ranker |
|---|---|---|
| Copiar el enlace del post | 20.0 | 20.0 |
| Responder a un post original de alguien con quien el lector se sigue mutuamente | 5.0 + 15.0 | igual |
| Responder | 5.0 | 5.0 |
| Mandarlo por mensaje directo | 5.0 | 5.0 |
| Citar | 5.0 | 5.0 |
| Seguir al autor desde el post | 4.0 | 4.0 |
| Compartir (menú) | 2.118 | 2.118 |
| Repostear | 1.0 | 1.0 |
| Like | 0.708 | 0.708 |
| Tiempo de lectura tras abrir el post | 0.385 | 0.385 |
| Abrir el post | 0.274 | 0.274 |
| Abrir un enlace | 0.2 | 0.2 |
| Ampliar foto, detenerse, clic en lo citado | 0.05 | 0.05 |
| Clic al perfil | 0.0 | 0.0 |
| Pasar de largo sin detenerse | −0.02 | −0.02 |
| Bloquear al autor | −31.2 | −31.2 |
| «No me interesa» | −55.72 | −55.72 |
| Silenciar al autor | −58.8 | −58.8 |
| Reportar | −234.0 | −234.0 |

La fórmula tiene 30 términos (`xai-value-model/scoring.rs:122-270`). No hay término para video, foto, enlace, largo del texto, idioma ni hashtags: esas características entran solo como datos al modelo que predice. El código trae dos variantes nuevas apagadas por defecto: un modo «multiplicativo» (`ValueModelMode = weighted`, `vm-ranker/params.rs:169-174`) y un peso por ver completo un video de más de 30 segundos (`CompletionWeight = 0`, `vm-ranker/params.rs:120-131`). Hoy no cambian nada.

**Cada lector se mide contra sí mismo (desde diciembre de 2026).** Antes de sumar, `vm-ranker` corrige las probabilidades de like, responder, repostear, citar, abrir el post y compartir (menú, copiar enlace, mensaje directo) según la costumbre de ese lector frente al promedio: a quien da like a todo se le baja la probabilidad de like y a quien casi nunca responde se le sube la de responder, con un tope (`UserDebiasEnabled = true`, alfa 1.0, recorte 1.0, `vm-ranker/params.rs:363-404`; `vm-ranker/scoring/debias.rs:212-235`). Lo que cuenta es que un post despierte en cada lector más de lo que ese lector suele hacer.

Sobre el refuerzo de seguimiento mutuo: sube de 5 a 20 el peso de que **el lector responda**, cuando el post es original (ni respuesta ni repost) y autor y lector se siguen mutuamente (`xai-value-model/inputs.rs:21-23`, `weights.rs:129-136`). Historia: prueba A/B el 10/07/2026, lanzado en 20 el 13/07 y bajado a 15 el 24/07 (`docs/BIDIRECTIONAL_BOOST_CHANGE.md`).

## Ajustes después de la suma

Orden en `vm-ranker` (`xai-value-model/scoring.rs:440-492`, `vm-ranker/scoring/mod.rs:96-122`): corrección por lector → suma y desplazamiento → empujón de arranque → diversidad de autor × descuento fuera de red → duplicados de contenido → selección por diversidad.

| Ajuste | Valor hoy | Dónde |
|---|---|---|
| Puntajes negativos | Todo post con suma negativa queda comprimido por debajo de cualquier post positivo (`NEGATIVE_SCORES_OFFSET = 0.001`). | `weights.rs:4`, `scoring.rs:291-300` |
| Empujón de arranque | A un post por petición se le sube el puntaje al del lugar 16; después se le aplican los ajustes de abajo, así que un post de fuera de red termina más abajo. Requisitos: post original, autor con hasta **50,000** seguidores, menos de **2 horas** de publicado, menos de **200** vistas en Inicio, ya dentro del 97 % superior de los candidatos con puntaje y, desde diciembre de 2026, **escrito en un idioma que el lector entiende** (posts sin texto o sin idioma detectado no se descartan por esto). Entre los que cumplen se elige por sorteo ponderado por likes por vista (un post con cero likes puede salir). No aplica en feeds de tema y depende de grupos de experimento. | `home-mixer/scorers/author_cold_start.rs:83-131, 351-363`, `param.rs:765-846` |
| Diversidad de autor | El segundo post del mismo autor en un feed vale ×0.625, el tercero ×0.4375, con piso ×0.25 (0.75 × 0.5^k + 0.25). | `vm-ranker/params.rs:217-234`, `scoring.rs:313-315` |
| Fuera de red | ×0.75 para posts de cuentas que el lector no sigue, **y también** para respuestas y reposts de cuentas que sí sigue. ×0.5 en feeds de tema. | `vm-ranker/params.rs:235-264`, `scoring.rs:336-345` |
| Duplicados de contenido (nuevo) | En cada feed, si dos candidatos llevan el mismo post (original, repost o cita), la misma foto o video (mismo id) o el mismo archivo (misma huella MD5), solo queda el de mayor puntaje; los demás salen. Activo por defecto. | `vm-ranker/params.rs:351-362`, `vm-ranker/scoring/content_dedup.rs` |
| Selección por diversidad (DPP) | De los 150 mejores elige hasta 50 que no se parezcan entre sí (θ = 0.65). Los elegidos conservan su puntaje; los demás quedan en 0. Hay una variante con ventana deslizante, apagada (`DppWindow = 0`). | `vm-ranker/params.rs:307-344`, `vm-ranker/dpp.rs` |

El reporte de Santi decía que el empujón era para cuentas de hasta 1,000 seguidores con menos de 1,000 vistas: esos umbrales cambiaron.

## De dónde salen los candidatos

Cada vez que alguien abre Para ti (`home-mixer/candidate_pipeline/phoenix_candidate_pipeline.rs`):

- El modelo lee las últimas 1,024 acciones del lector, consultadas en cada petición (`param.rs:1343-1354`).
- Fuentes activas por defecto: hasta 1,200 posts de cuentas que sigue (Thunder), 1,000 de la recuperación de Phoenix, 800 de SimClusters y 500 de una lista de populares.
- 22 filtros antes de puntuar (el 22.º, de contenido sensible leve para quien no lo consume, está apagado por defecto): duplicados, más de 48 horas, propios, ya vistos, autores bloqueados o silenciados, palabras silenciadas, y **reposts y respuestas de cuentas que el lector no sigue** (`filters/oon_retweet_reply_filter.rs`).
- Se toman los 50 mejores, pasan por el filtro de visibilidad y quedan 35. Con módulos, la respuesta tiene hasta 48 elementos.
- Por conversación sobrevive un solo post, el de mayor puntaje (`filters/dedup_conversation_filter.rs`). Entre un post y su repost queda el que llegó primero (`filters/retweet_deduplication_filter.rs`).

## Cómo llega un post a quien no sigue al autor

Índices de recuperación (`phoenix-rankall-strato/…/phoenixRankAllCandidateProcessor.strato:538-600`, `phoenix-rankall/src/config/mod.rs`):

- Quedan fuera: posts de comunidades, reposts, y posts marcados por el filtro de visibilidad o como contenido adulto.
- **Las citas pasan** como post original.
- Las respuestas no entran al índice principal, pero tienen índices propios (`1fav_reply`, `32fav_reply`) cuando reciben likes. El reporte de Santi decía que nunca se indexan; hoy no es así, aunque el filtro de arriba las sigue quitando de Para ti para no seguidores.
- El índice que alimenta Inicio (`1fav_1day`) se escribe cuando llega un like. El primero dispara la indexación (con unos 2 minutos de retraso del flujo) y hay reintentos al llegar a 2, 4, 8… likes. Las copias del índice se publican cada 180 segundos.
- Existe un índice `tail` para autores con menos de 1,000 seguidores que admite posts con 0 likes, pero pertenece a una fuente (`EnableSidSource`) **apagada por defecto**. No contar con él.
- La recuperación compara el historial del lector con el post (modelo de dos torres). Para Inicio se entrena con likes y, desde octubre de 2026, también con posts en los que la gente se detiene a leer (`phoenix/xrex/configs/xrecsys_two_tower.py:279-296`).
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

Video: para entrar a los índices de video, **todas** las piezas del post deben ser video de más de 10 segundos; un clip corto o una imagen añadida lo descalifica (`eventProcessing.strato:403-418`). Esos índices tienen ventanas más largas que las de un post normal (la mayoría de 48 a 720 horas). Los pesos propios de video están en 0 o casi (abrir video bajó a 0 en `vm-ranker` y continuar viendo quedó en 0.005). Desde diciembre de 2026 los videos que un modelo de X marca como generados por IA van además a un índice propio (`ai_video_model`, `phoenixRankAllCandidateProcessor.strato:383-385, 413-422`); en lo publicado solo se ve usado para entrenar y medir la recuperación, no como castigo ni premio. El carrusel de video también dejó de repetir videos ya vistos (`EnableVideoCarouselSeenFilter = true`).

Idioma: no hay filtro que exija coincidencia de idioma, pero el idioma del post y del lector sí son datos del modelo. Decir que «el idioma no cuenta» es ir más lejos que el código.

Editar: solo se descartan las versiones viejas; no hay castigo por editar.

## Visibilidad y etiquetas

No hay un interruptor secreto: hay reglas con nombre en `visibility-filtering/rules/levels.rs` (el archivo `registry.rs` que cita el reporte de Santi ya no existe).

- Posts de cuentas que el lector sigue: nivel `TimelineHome`, **41 reglas** (`levels.rs:329-342`; la 41.ª, de diciembre de 2026, retiene en un país posts de apuestas que su ley prohíbe).
- Posts recomendados a quien no sigue al autor: esas 41 **más 25** (66 en total; `levels.rs:344-381`). En diciembre salió de esta lista la regla de contenido sensible leve para usuarios nuevos. Once de las 26 son etiquetas de cuenta: sacan todos los posts del autor de las recomendaciones a quienes no lo siguen, mientras sus seguidores no notan nada. Eso es lo que se suele llamar *shadowban*.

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
- **Anzuelo de interacción**: Grox clasifica `SpamEngagementBaiting`, `SpamEngagementFarming`, `SpamCardManipulation` y, desde diciembre de 2026, `SpamPromotesShares` **sin exención** para cuentas grandes (`grox/flows/ptos/task_write_safety_post_annotations_result_sink.py:236-250`). Son cuatro categorías, no una.
- **Posts que piden respuestas, compartidos o clics (nuevo, diciembre de 2026)**: Grox puede etiquetar un post como `PROMOTES_REPLIES`, `PROMOTES_SHARES` o `PROMOTES_CLICKS` si parece hecho para provocar artificialmente esa acción (mismo archivo, `:252-286`). Efecto, según la herramienta oficial: esas acciones predichas **no cuentan** al ordenar el post en Inicio (`under-the-hood/strato/lib/underTheHoodLabels.strato:111-126`). En el código: `vm-ranker` quita del puntaje responder; compartir, mandar por mensaje y copiar el enlace; o abrir el post y el tiempo leyendo tras abrirlo (`home-mixer/scorers/vm_ranker_engagement_labels.rs:16-23`, `vm-ranker/scoring/value_model.rs:184-238`, activo por defecto). `PROMOTES_REPLIES` añade además `PROMOTES_CLICKS`, y `PROMOTES_SHARES` además pone `SpamHighRecall`, que saca el post de las recomendaciones a no seguidores. Así, pedir que comenten o que compartan puede anular justo las señales que más pesan (5 y 20).
- **Sentimiento negativo (nuevo)**: Grox marca posts con `NEGATIVE_SENTIMENT` y la etiqueta viaja a `vm-ranker` (`grox/flows/upa/task_apply_negative_sentiment_label.py`, `home-mixer/scorers/vm_ranker_debias_payload.rs:67`), pero ningún código publicado la usa para ordenar. Aparte hay una «degradación por negatividad», **apagada por defecto**, que multiplicaría por 0.3 posts de fuera de red con muchos reposts por like (más de 0.07 con 50 likes o más) o con una probabilidad de abrir enlace 1.5 veces la mediana (`vm-ranker/scoring/negativity_demotion.rs`, `vm-ranker/params.rs:405-446`). Vigilar si la encienden.
- **Escudo de cuenta grande**: en las reglas de botmaker y Grox, puntaje de reputación `user-cred-v2` ≥ 54 (o ≥ 66 para spam de respuestas); los 25,000 seguidores solo cuentan si no hay puntaje. En el servicio que aplica `llm_slop_user` los umbrales de exención son ficticios (`12.34`), es decir, desconocidos. Una cuenta nueva no tiene escudo en ningún caso.
- **Automatización** (`bdsm/`): un modelo mira secuencias de acciones; cuenta ráfagas con menos de un segundo entre acciones e interacciones sobre posts que nunca se mostraron en pantalla. Los umbrales están ocultos.
- **Acortadores**: no hay castigo específico. El veredicto se calcula sobre el destino final de la cadena de redirecciones (`scarecrow/legacy/UrlVerdictRegistry.scala:67-79`). Lo que cuenta es el dominio de destino.
- **Agatha** (reportes y bloqueos frente a likes de no seguidores): sus etiquetas duran una semana y, en lo publicado, afectan a búsqueda y notificaciones, no a Para ti. Cada persona que reporta cuenta contra un máximo de 100 cuentas.
- **Fallas del sistema**: no siempre se resuelven a favor del autor. Si falla la consulta de etiquetas, desde diciembre de 2026 se usan las últimas etiquetas guardadas de ese post cuando las hay (`visibility-filtering/hydration/sources/safety_labels.rs:78-90`); sin copia guardada, se trata como sin etiqueta. Si el post falta en la respuesta del filtro, se descarta.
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
| «Hay que optimizar para clics al perfil» | Ese peso es 0. Seguir desde el post pesa 4. |
| «Una acción vale N likes» | Lectura incorrecta de los pesos, según el propio código. |

«No está en el código publicado» no prueba que no exista en otra parte de X.

## Límites de este análisis

- Lo verificó una IA leyendo código, sin ejecutarlo ni medir cuentas reales. Describe reglas, no resultados.
- Los valores son los publicados el 11/12/2026 (commit `0045f53`) y X experimenta de forma continua.
- El diff de `660cd74` a `0045f53` tocó 602 archivos; se releyeron los citados aquí y los del puntaje, no el resto.
- No se publican las instrucciones de Grox (qué cuenta exactamente como texto de IA o como anzuelo), algunos umbrales ni algunas reglas.
- El modelo que predice las probabilidades es aprendido: ningún documento puede decir cuánto alcance tendrá un post.

## Cambios del 14/12/2026

Revisión de `660cd74` (10/11/2026) contra `0045f53` (11/12/2026). El README no trae «Notable Updates» nuevas: todo sale del código y de los parámetros.

| Qué cambió | Qué significa para la cuenta |
|---|---|
| `vm-ranker` calcula ahora el puntaje y sus pesos coinciden con los de home-mixer: like 0.708, compartir 2.118, abrir el post 0.274, «no me interesa» −55.72 (antes −53.07 / −47.52). | Los números de la tabla ya no tienen dos versiones. «No me interesa» pesa un poco más: el tema y el tono tienen que coincidir con lo que espera quien lo ve. |
| Corrección por lector: cada probabilidad de like, respuesta, repost, cita, clic y compartir se compara con la costumbre de ese lector. | Pesa más mover a quien rara vez interactúa que a quien da like a todo. No cambia la estrategia: señales caras y genuinas. |
| Etiquetas `PROMOTES_REPLIES`, `PROMOTES_SHARES` y `PROMOTES_CLICKS`: esas acciones dejan de contar para el post; `SpamPromotesShares` además lo saca de recomendaciones. | Pedir «comenta», «comparte» o «abre el post» de forma forzada puede anular las señales que más pesan. Ver [redaccion.md](redaccion.md). |
| Duplicados de contenido: mismo post, misma foto o video, o mismo archivo, solo uno por feed. | Reusar la misma imagen o video en dos posts, o citarse a sí mismo para «revivir» un post, compite contra sí mismo. |
| El empujón de arranque exige que el lector entienda el idioma del post. | Los posts en español reciben el empujón solo entre lectores que entienden español. |
| Visibilidad: +1 regla (apuestas retenidas por ley local) y −1 (contenido sensible leve para usuarios nuevos) en recomendaciones. | Sin efecto para los tres pilares. |
| Apagado por defecto: modo multiplicativo, peso por ver video completo, degradación por negatividad (×0.3), crítico, ventana de DPP, carrusel de videos populares. | Nada hoy. Si `pesos comparar` avisa que alguno se encendió, releer esta sección. |

