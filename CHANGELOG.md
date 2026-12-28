# Registro de cambios

Lo más reciente arriba. Formato en `ia/PROTOCOLO.md`, sección 3.

## 2026-12-28 · Revisión semanal del algoritmo de X: X cambió (commit 303c941)
- Agente: Claude Code (sesión en la nube, tarea programada «Revisión semanal del algoritmo de X (x-viral)»)
- Solicitud: tarea semanal de Emi (autorización permanente del 10/11/2026 para abrir el pull request, nunca para fusionarlo).
- Cambios: X publicó `7e15606` (23/12) y `303c941` (24/12) después del `706805e` del pull request #5, que sigue abierto. Esta rama parte de `main`, incorpora la rama del #5 (sin tocar su contenido; conflicto solo en este registro, resuelto conservando las dos entradas) y suma el tramo `706805e` → `303c941`: 22 cambios, sin «Notable Updates» nuevas. Verificado en el código, con archivo y línea: (1) seis pesos nuevos «dormant in network» en 0, solo para posts de cuentas que el lector sigue; la fórmula pasa de 31 a 37 términos; hoy no cambian el puntaje. (2) Filtro nuevo de casas de apuestas con licencia (23 filtros), apagado salvo para lectores de Australia y Reino Unido que lo pidieron; no toca a México. (3) Interruptores nuevos apagados: que la cita herede `PROMOTES_SHARES` del post citado, y volver a puntuar posts guardados después de un «no me gusta». (4) Filtro de interacción mínima para cuentas nuevas: ya no se activa por reactivación de la cuenta. (5) Reglas de visibilidad de Inicio y de recomendaciones idénticas en orden y contenido (41 + 25); solo cambió el formato del archivo. (6) Pesos, etiquetas `PROMOTES_*`, corrección por lector y empujón de arranque sin cambios de valor. Actualizados en `algoritmo.md` la fuente, el número de términos, los filtros, la nota de `PROMOTES_SHARES` y todas las citas de línea que se movieron; `data/pesos.json` regenerado; `vm_ranker.rs` y el filtro de apuestas añadidos a `CITADOS`; `metadata.version` 1.2.0 → 1.2.1, `release_date` y `algoritmo_commit` `303c941` en `SKILL.md`; `video-santi.md` apunta al commit nuevo. Sin cambios en pilares, límites ni reglas, ni en `playbook.md` ni `redaccion.md` (nada de lo nuevo cambia cómo escribir).
- Archivos: `skills/x-viral/references/{algoritmo,video-santi}.md`, `skills/x-viral/SKILL.md`, `skills/x-viral/data/pesos.json`, `skills/x-viral/scripts/xviral.py` y este registro (más lo que trae la rama del #5).
- Verificación: `xviral.py pesos comparar` contra `303c941` → 22 cambios frente a `706805e`; reglas de visibilidad comparadas expandidas en los dos commits → iguales; `pesos extraer` → commit `303c941ad2`; nuevo `comparar` → sin cambios; `python3 ia/verificar.py ci` → aprobado. El código de X se leyó sin ejecutarlo.
- Pendiente: que Emi revise y fusione este pull request; si lo fusiona, los #1 a #5 quedan reemplazados y se pueden cerrar. Qué significa «dormant» no está publicado.

## 2026-12-21 · Algoritmo de X por la API: el commit de X ya está en un pull request abierto
- Agente: GitHub Actions (workflow «algoritmo-api.yml», corrida 50940343692), sin modelo
- Solicitud: revisión semanal del algoritmo de X por la vía API (Emi, 10/12/2026: «Arma los tres»).
- Cambios: X en `706805eb64` contra `660cd7407c` guardado; 147 diferencias; costo 0.0000 USD. Pull request: https://github.com/lianfixx/X/pull/5.
- Archivos: `automatizaciones/algoritmo-api.json` y este registro.
- Verificación: `xviral.py pesos comparar` contra `xai-org/x-algorithm` → ya_en_pr.
- Pendiente: que Emi revise y fusione el pull request abierto.

## 2026-12-21 · Revisión semanal del algoritmo de X: X cambió (commit 706805e)
- Agente: Claude Code (sesión en la nube, tarea programada «Revisión semanal del algoritmo de X (x-viral)»)
- Solicitud: tarea semanal de Emi (autorización permanente del 10/11/2026 para abrir el pull request, nunca para fusionarlo). La vía API quedó `no_configurado` el 10 y el 15/12 por falta de llave, así que esta revisión hace el trabajo completo.
- Cambios: `pesos comparar` contra `xai-org/x-algorithm` en `706805e` (18/12/2026) dio 147 diferencias frente a `660cd74`, sin «Notable Updates» nuevas. Verificado en el código, con archivo y línea: (1) los dos archivos de parámetros ahora se sincronizan desde producción y coinciden en todos los pesos; el puntaje vivo lo calcula `vm-ranker` (`ComputeValueModel = true`). (2) Pesos: citar 5 → 7, «no me interesa» −53.07/−47.52 → −61.8, like 0.708 y compartir 2.118 en los dos, abrir el post 0.274, `post_video` 0 → 25 (acción de servidor sin definición publicada; no es premio por formato), `post_unexplored` 0.02 también fuera de red, tiempo en el perfil 0.01 por segundo; la fórmula pasa de 30 a 31 términos. (3) Nuevo y activo: corrección por costumbre del lector antes de sumar (debias); si Grox etiqueta un post con `PROMOTES_REPLIES`, `PROMOTES_SHARES` o `PROMOTES_CLICKS`, esas predicciones no cuentan; de un mismo post, post citado, imagen o video sobrevive una copia por feed. (4) El empujón de arranque exige que el lector entienda el idioma del post. (5) El modelo lee 2,048 acciones del lector (antes 1,024); 22 filtros (uno nuevo, apagado); reglas de visibilidad 41 + 25 = 66 (antes 40 + 26). (6) Apagados: descenso por negatividad y ajuste «crítico». Actualizados `algoritmo.md` (tabla de pesos, ajustes, candidatos, video, idioma, visibilidad, anzuelos, citas de línea al commit nuevo), el resumen de `SKILL.md`, `playbook.md`, `redaccion.md` y `video-santi.md`; `data/pesos.json` regenerado; seis archivos nuevos de X en la lista que vigila `comparar` (`CITADOS` de `xviral.py`). `metadata.version` 1.1.0 → 1.2.0 y `algoritmo_commit` `706805e`. Sin cambios en pilares, límites ni reglas.
- Archivos: `skills/x-viral/references/{algoritmo,playbook,redaccion,video-santi}.md`, `skills/x-viral/SKILL.md`, `skills/x-viral/data/pesos.json`, `skills/x-viral/scripts/xviral.py` y este registro.
- Verificación: `xviral.py pesos comparar` → 147 cambios; `pesos extraer` → commit `706805eb64`; nuevo `comparar` → sin cambios; `python3 ia/verificar.py ci` → aprobado. El código de X se leyó sin ejecutarlo.
- Pendiente: que Emi revise y fusione el pull request. Lo que dispara `post_video` y las etiquetas `PROMOTES_*` no está publicado.

## 2026-12-15 · Algoritmo de X por la API: X cambió y falta la llave de la API; le toca a la suscripción
- Agente: GitHub Actions (workflow «algoritmo-api.yml», corrida 49562791771), sin modelo
- Solicitud: revisión semanal del algoritmo de X por la vía API (Emi, 10/12/2026: «Arma los tres»).
- Cambios: X en `613091db28` contra `660cd7407c` guardado; 141 diferencias; costo 0.0000 USD. Motivo: falta el secreto ANTHROPIC_API_KEY en lianfixx/X.
- Archivos: `automatizaciones/algoritmo-api.json` y este registro.
- Verificación: `xviral.py pesos comparar` contra `xai-org/x-algorithm` → no_configurado.
- Pendiente: la tarea de la suscripción hace la revisión completa como antes.

## 2026-12-10 · Algoritmo de X por la API: X cambió y falta la llave de la API; le toca a la suscripción
- Agente: GitHub Actions (workflow «algoritmo-api.yml», corrida 48679531428), sin modelo
- Solicitud: revisión semanal del algoritmo de X por la vía API (Emi, 10/12/2026: «Arma los tres»).
- Cambios: X en `26cc435747` contra `660cd7407c` guardado; 131 diferencias; costo 0.0000 USD. Motivo: falta el secreto ANTHROPIC_API_KEY en lianfixx/X.
- Archivos: `automatizaciones/algoritmo-api.json` y este registro.
- Verificación: `xviral.py pesos comparar` contra `xai-org/x-algorithm` → no_configurado.
- Pendiente: la tarea de la suscripción hace la revisión completa como antes.

## 2026-12-10 · Revisión del algoritmo por la API, con relevo de la suscripción
- Agente: Claude Code (claude-opus-5-5), subagente de la sesión que coordina los tres flujos por API
- Solicitud: Emi, 10/12/2026, «Arma los tres» (radar de video, X y Cloudflare por la API, con la suscripción solo de respaldo); esta entrada es la parte de X. Transmitido por la sesión coordinadora.
- Cambios: (1) Workflow nuevo `algoritmo-api.yml` (lunes 12:47 de Ciudad de México y a mano, con `seco` y `max_usd`; acciones fijadas por SHA; `contents` y `pull-requests` de escritura; grupo de concurrencia). (2) Script `automatizaciones/algoritmo_api.py`: primero sin modelo (`pesos comparar --sellar`); sin cambios termina con costo 0; commit nuevo sin cambios de parámetros abre rama y pull request sin modelo; solo si cambió algo llama a Sonnet 5.5 con diffs numerados y mapa de citas, valida en código rutas, fragmentos, frontmatter, citas `archivo:línea` contra el commit nuevo, tope de costo y `verificar.py ci`, regenera `pesos.json`, sube versión y abre el pull request (nunca fusiona). Sin llave queda `no_configurado`; si GitHub no deja abrir pull requests queda `rama_lista_sin_pr`. Estado público en `automatizaciones/algoritmo-api.json` con su entrada en este registro, y merge de `main` en la rama del pull request para que no quede en conflicto. (3) Pruebas sin costo, añadidas a `verificar.py ci`. (4) `docs/relevo-api.md` con el flujo, los estados, la sincronía con la tarea y el párrafo para pegar en ella. (5) Una línea en el README. `algoritmo.yml` y la tarea programada no se tocaron.
- Archivos: `.github/workflows/algoritmo-api.yml`, `automatizaciones/{algoritmo_api.py,test_algoritmo_api.py}`, `docs/relevo-api.md`, `ia/verificar.py`, `README.md` y este registro.
- Verificación: `python3 ia/verificar.py ci` → aprobado (incluye 28 pruebas nuevas); vía D local contra X real en `660cd74` → `sin_cambios` con `pesos.json` intacto; contra una copia de ese código con otro commit → `solo_commit`, con rama, estado y merge probados contra un remoto local y un `gh` simulado que rechaza el pull request → `rama_lista_sin_pr`, rama sin conflicto con `main`; contra X vivo (`26cc435`, 131 diferencias) sin llave → `no_configurado`, y en seco → unos 80 000 tokens estimados, costo máximo 0.48 USD; vía A con respuesta simulada → `ok`, y con cita fuera de archivo → `fallo` con archivos restaurados; llamada real a la API, workflow en GitHub y `gh pr create` real → no ejecutados.
- Pendiente: que Emi añada el secreto `ANTHROPIC_API_KEY`, active «Allow GitHub Actions to create and approve pull requests» y pegue el párrafo de `docs/relevo-api.md` en la tarea; primera corrida real. X ya tiene cambios de parámetros desde el 10/11/2026 (commit `26cc435`): la próxima revisión los tomará.

## 2026-11-23 · Meme de la consulta de expedientes
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 23/11/2026, por la Matriz de Redes: «un meme perfecto para publicar en X»; eligió en este chat el concepto «el acuerdo».
- Cambios: imagen original 1080×1350 con formato de acuerdo judicial («se tiene por NO CARGADA la página… Así lo acordó y firma el Servidor 502»), sin usar el meme de otra cuenta ni afirmar que cerraron la consulta. Pieza en el panel para el martes 24 a las 9:00, sin enlace; la Matriz subió la imagen desde el Drive de Emi y la propuso.
- Archivos: este registro.
- Verificación: `xviral.py revisar` → sin errores; revisión del panel → sin errores; `python3 ia/verificar.py ci` → aprobado.
- Pendiente: «Agregar y aprobar» de Emi.

## 2026-11-19 · Hilo de la guía en el post del mapa
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 19/11/2026, en este chat: la guía y los hilos eran para el post ya publicado sobre la Matriz (17/11) y para futuras publicaciones.
- Cambios: pieza nueva en el panel que responde al post del mapa con la guía y, debajo, la invitación a TikTok (sin aprobar; hoy 19:30). El video del domingo queda sin hilo. Lección anotada; la confusión vino de entender «el del cerebro» como el video del domingo.
- Archivos: `cuenta/aprendizajes.md` y este registro.
- Verificación: revisión del panel → sin errores; `python3 ia/verificar.py ci` → aprobado.
- Pendiente: que Emi comparta el PDF y apruebe la pieza.

## 2026-11-19 · Texto largo publicado y semana aprobada
- Agente: Claude Code (sesión en la nube)
- Solicitud: seguimiento de la semana en X.
- Cambios: el texto largo sobre la portada 2027 de The Economist salió por el panel el 18/11 a las 11:49 (hora de México): <https://x.com/emilianomilla_/status/2123111444216439283>; anotado en `cuenta/publicados.jsonl` (el texto final pudo cambiar con la reescritura de Emi). Emi aprobó y quedaron programados pagos digitales (jueves 19), boletines (viernes 20) y los dos videos de The Economist (sábado 21 y domingo 22). El hilo de la guía no se añadió al video del domingo porque ya estaba aprobado: Emi lo agrega y reaprueba, o lo publica desde la app. El PDF de la guía sigue privado en Drive.
- Archivos: `cuenta/publicados.jsonl` y este registro.
- Verificación: estado del panel; enlace de Drive sin sesión → pide iniciar sesión; `python3 ia/verificar.py ci` → aprobado.
- Pendiente: compartir el PDF; hilo del domingo; métricas a 48 horas.

## 2026-11-18 · Hilos en los mejores posts y guía descargable
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 18/11/2026, en este chat: hilos de 1 a 5 respuestas solo en los posts perfectos; para el post del cerebro, una guía hecha en Claude Design para descargar e invitación a su TikTok. Eligió entregar la guía con enlace directo (no «comenta para obtenerla»), alojarla en Google Drive y usar el TikTok @emiliano_milla_.
- Cambios: guía de una página «Antes de firmar lo que te dio una IA» (siete revisiones, lo que sí y no se deja a la IA), diseñada en un lienzo de Claude Design y exportada a PDF carta; subida al Drive de Emi (privada hasta que él la comparta). Dos respuestas redactadas para el video del domingo 22 y pedido a la Matriz de Redes de que el panel publique respuestas encadenadas. Lección en `cuenta/aprendizajes.md`.
- Archivos: `cuenta/aprendizajes.md` y este registro.
- Verificación: PDF de una página revisado en imagen; `python3 ia/verificar.py ci` → aprobado.
- Pendiente: que Emi revise la guía, la comparta con «Cualquier persona con el enlace» y apruebe las respuestas; soporte de hilos en el panel.

## 2026-11-18 · Textos para los dos videos de The Economist
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 18/11/2026, en el chat de la Matriz de Redes (transmitido por esa sesión): los dos videos de Vox Studio sobre la portada salen el sábado 21 y el domingo 22.
- Cambios: dos piezas de X en el panel, «lista para aprobar», a las 10:00 de cada día, con la postura que Emi dictó. El video de cada una se propondrá cuando esté en el panel; Emi lo acepta.
- Archivos: este registro.
- Verificación: `xviral.py revisar` → sin errores (avisa de la fórmula «no es…, es…», que son palabras literales de Emi); revisión del panel → sin errores; `python3 ia/verificar.py ci` → aprobado. Los videos no se han visto.
- Pendiente: ids de los videos, propuesta de archivos y aprobación de Emi.

## 2026-11-18 · Seguimiento del miércoles: métricas del DOF a las 48 horas
- Agente: Claude Code (sesión en la nube)
- Solicitud: tarea programada del 18/11/2026 («X: métricas y material de la semana») y pedido de Emi de la noche anterior («Cancela tú», sobre las tres opciones cortas de The Economist).
- Cambios: (1) Métricas del post del DOF a las 48 horas, leídas por el panel con la API de X: 4 vistas, 0 me gusta, 0 respuestas; anotadas en `cuenta/publicados.jsonl`. (2) El lanzamiento del martes lleva 2 me gusta y 0 respuestas a las 24 horas (dato público). (3) Las tres opciones cortas de The Economist fueron retiradas por la Matriz de Redes a pedido de Emi. (4) El texto largo no fue aprobado antes de las 8:30; se movió su hora propuesta a las 19:30 (borrador sin aprobar). (5) Sin material de Emi para estilo de vida; las piezas del jueves y viernes siguen sin aprobar. (6) En los índices del DOF del 17 y 18/11 no aparece la determinación de Hacienda del artículo 13 (búsqueda por título, no exhaustiva).
- Archivos: `cuenta/publicados.jsonl` y este registro.
- Verificación: estado del panel leído con la llave de Claude; `python3 ia/verificar.py ci` → aprobado.
- Pendiente: aprobaciones de Emi; material de estilo de vida; métricas del lanzamiento a las 48 horas.

## 2026-11-18 · Premium en prueba y texto largo sobre The Economist
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 18/11/2026, en este chat: pidió un texto profundo y periodístico sobre la portada 2027 de The Economist y después avisó: «Ya, tenemos 7 días de Premium».
- Cambios: `cuenta/perfil.json` pasa a `"premium": true` con la nota de que es la prueba gratis de 7 días (vence hacia el 25/11/2026). El texto largo (2,462 caracteres) quedó redactado y validado en local. Se pidió a la Matriz de Redes que el panel acepte textos largos en X, porque hoy corta en 280.
- Archivos: `cuenta/perfil.json` y este registro.
- Verificación: `xviral.py revisar` del texto largo → sin errores ni avisos; `python3 ia/verificar.py ci` → aprobado. No se ha probado publicar un post largo por la API.
- Seguimiento (mismo día): la Matriz de Redes desplegó el cambio (el panel acepta hasta 25,000 caracteres en X hasta el 25/11/2026) y el texto quedó en el panel como «lista para aprobar» para el miércoles 18 a las 8:30.
- Pendiente: que Emi reescriba y apruebe, y cancele las tres opciones cortas; revisar hacia el 25/11 si conserva Premium y, si no, volver a `false`.

## 2026-11-18 · The Economist, segunda ronda: Emi rechazó las primeras opciones
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 18/11/2026, en este chat: «Está horrible, busca algo más crítico, interesante (busca teorías) opina, analiza, razona, natural, humano, controversial».
- Cambios: se miró la portada y lo que publicaron los medios sobre las teorías que desató; las dos piezas del panel se reescribieron y se añadió una tercera, con tres ángulos distintos (las teorías, el robot y el cerebro, pronosticar sin responder). Siguen como «lista para aprobar»; solo sale una. Lección anotada en `cuenta/aprendizajes.md`.
- Archivos: `cuenta/aprendizajes.md` y este registro.
- Verificación: `xviral.py revisar` → sin errores; revisión del panel → sin errores; `python3 ia/verificar.py ci` → aprobado.
- Pendiente: que Emi elija, reescriba y apruebe una, y cancele las otras.

## 2026-11-18 · Post sobre la portada 2027 de The Economist (dos opciones)
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 18/11/2026, en el chat de la Matriz de Redes (transmitido por esa sesión): un post de X sobre el tuit de @TheEconomist de «The World Ahead 2027», polémico, natural y humano.
- Cambios: dos opciones de pilar ia-derecho en el panel, «lista para aprobar», para el miércoles 18 a las 9:00 (solo sale una). A cita el tuit (lleva enlace, 0.20 USD); B es solo texto. Ángulo de la Matriz: en el derecho mexicano el rechazo a la IA llegó antes que el uso, y el riesgo es firmar sin verificar. Sin despachos, clientes ni autoría de IA.
- Archivos: este registro (los borradores quedan en `cuenta/privado/`, que no se sube).
- Verificación: tuit leído en los datos públicos de X (texto, 17/11/2026 00:35 UTC, 64,006 me gusta, 3,096 respuestas al 18/11) y portada leída por OCR («Artificial intelligence: Acceleration, risks and backlash»); el artículo de pago no se leyó y no se cita. `xviral.py revisar` → sin errores; revisión del panel → sin errores (275 y 278 caracteres); `python3 ia/verificar.py ci` → aprobado.
- Pendiente: que Emi reescriba y apruebe una y cancele la otra antes de las 9:00.

## 2026-11-17 · Lanzamiento publicado por la API
- Agente: Claude Code (sesión en la nube)
- Solicitud: tarea programada de Emi para el martes 17/11/2026 («Revisar primera publicación por API en X»).
- Cambios: el panel de la Matriz de Redes publicó el post de lanzamiento (opción A, con la imagen del mapa) a las 9:00 (hora de México): <https://x.com/emilianomilla_/status/2122706559125901364>. La imagen, cuya subida adelantada había vencido, la volvió a subir el panel sin intervención. Anotado en `cuenta/publicados.jsonl`.
- Archivos: `cuenta/publicados.jsonl` y este registro.
- Verificación: bitácora del panel → «Publicado en x» a las 15:00:56 UTC; post abierto sin sesión → visible, con el texto aprobado; datos públicos del post → una foto adjunta; `python3 ia/verificar.py ci` → aprobado.
- Pendiente: que Emi responda a quien comente en las dos primeras horas; métricas a las 48 horas; aprobar los borradores del jueves y del viernes; material para estilo de vida.

## 2026-11-16 · Borradores sin dos puntos (preferencia de Emi)
- Agente: Claude Code (sesión en la nube)
- Solicitud: seguimiento de la tarea programada del 16/11/2026. La sesión de LinkedIn informó una preferencia de Emi: los dos puntos «suenan muy IA, lo quiero fluido».
- Cambios: los dos borradores de X de esta semana se reescribieron sin dos puntos, en el archivo local y en el panel (siguen como «lista para aprobar»; solo se editan borradores que dejó Claude). La lección quedó en `cuenta/aprendizajes.md` y en `cuenta/voz.md`, marcada como dicha para LinkedIn y por confirmar para X. La sesión de LinkedIn confirmó además el texto literal de los artículos 13, 15 y 16 y que la postura usada en el borrador del jueves la reescribió Emi el 13/11.
- Archivos: `cuenta/aprendizajes.md`, `cuenta/voz.md` y este registro.
- Verificación: `python3 skills/x-viral/scripts/xviral.py semana` → sin errores; revisión del panel → sin errores, 280 y 278 caracteres; `python3 ia/verificar.py ci` → aprobado.
- Pendiente: los de la entrada de abajo.

## 2026-11-16 · Arranque de la primera semana en X
- Agente: Claude Code (sesión en la nube)
- Solicitud: tarea programada de Emi para el lunes 16/11/2026 («Arranque de la primera semana en X»).
- Cambios: (1) Perfil público visto sin sesión: 28 posts, 42 seguidos, 2 seguidores, bio y categoría puestas, sin sitio web; anotado en `cuenta/perfil.json`. (2) Panel: el post del DOF sigue publicado; el lanzamiento A fue aprobado otra vez por Emi el 16/11 a las 02:07 UTC, ya con la imagen del mapa que propuso la Matriz de Redes, y queda programado para el martes 17 a las 9:00. La subida adelantada de la imagen vence antes de esa hora; el código del panel la repite solo (`porVencer` en `worker/index.js`). (3) La Matriz de Redes confirmó que no tiene material real de Emi para estilo de vida ni postura política dictada por él. (4) Semana armada y validada con `xviral.py semana` (archivo local, sin subir): lanzamiento del martes, política del jueves sobre la Ley de Economía Digital para Pagos Digitales y Electrónicos y IA + Derecho del viernes. Los dos borradores nuevos quedaron en el panel como «lista para aprobar», con hora sugerida y motivo. (5) La ley se leyó en el DOF del 04/11/2026 (artículos 13, 15 y 16 y transitorios primero y tercero) antes de redactar. (6) Estilo de vida (miércoles y sábado) y política del domingo no se redactan hasta que Emi dé material: se pidió en una sola tanda por la Matriz de Redes.
- Archivos: `cuenta/perfil.json` y este registro.
- Verificación: `python3 skills/x-viral/scripts/xviral.py semana` → sin errores (ia-derecho 2, lifestyle 0, politica 1); revisión del panel → sin errores, 280 y 278 caracteres; DOF → <https://dof.gob.mx/nota_detalle.php?codigo=5803017&fecha=04/11/2026>; `python3 ia/verificar.py ci` → aprobado.
- Pendiente: que Emi reescriba y apruebe los dos borradores; material de Emi para estilo de vida y política; comprobar el martes 9:10 que salió el lanzamiento; métricas del DOF a las 48 horas; antes del jueves, revisar si Hacienda ya publicó los sectores del artículo 13.

## 2026-11-15 · Emi: «que siempre pida mi aprobación»
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 15/11/2026, en el chat de la Matriz de Redes (informado por esa sesión): «que siempre pida mi aprobación».
- Cambios: corrige la entrada de abajo. La función del panel que adjuntaba un archivo a una pieza ya aprobada sin pedir aprobación fue retirada por la Matriz de Redes. Ahora una IA solo **propone** el archivo (`POST /api/claude/pieza/<id>/propuesta`) y Emi lo acepta en el panel con «Agregar y aprobar». Sigue permitido mover la hora de una pieza aprobada sin tocar texto ni archivos. En esta skill no cambia nada: la regla 1 ya exige la aprobación de Emi para cada post.
- Archivos: este registro.
- Verificación: mensaje de la Matriz de Redes del 15/11/2026 y su documentación en `lianfixx/REDES` (`skills/matriz-redes/references/panel.md`, `AGENTS.md`).
- Pendiente: ninguno.

## 2026-11-15 · Primer post por la API: DOF con video, y auditoría del camino de video
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 14/11/2026: adelantar el post del DOF al domingo; «HAZLO TÚ, TODO TIENE QUE ESTAR AUTOMATIZADO»; «TÚ YA TIENES EL VIDEO EN DRIVE, Hazlo y audita a fondo».
- Cambios: (1) El video del DOF (`castorena-pagos-digitales-v5.mp4` en Drive y en la computadora en la nube de Emi; 56 s, 1080×1920, H.264/AAC, 39 MB) se subió al panel; Emi lo adjuntó a la pieza y la aprobó el 14/11 a las 23:24. (2) Revisión del video: texto en pantalla leído por OCR en 28 cuadros, sin el nombre del despacho; el audio no se revisó. (3) En `lianfixx/REDES` (panel), por pedido de Emi: adjuntar a una pieza aprobada el archivo que le faltaba; prueba de conexión con X; subida adelantada de archivos; y una corrección: una caída pasajera de X al renovar el permiso ya no borra la conexión. El código de subida se cotejó con la guía oficial de X. (4) Prueba real el 15/11 a las 05:30 UTC: X respondió como `@emilianomilla_` y el video quedó subido y procesado once horas antes. (5) El panel publicó el post a las 10:30 (hora de México) con el video. Anotado en `cuenta/publicados.jsonl`.
- Archivos: `cuenta/{publicados.jsonl,perfil.json}`, `skills/x-viral/references/api.md` y este registro. En `lianfixx/REDES`: `worker/{index.js,prueba.mjs}`, su documentación y su registro.
- Verificación: bitácora del panel → «Publicado en x» a las 16:30:56 UTC; post abierto sin sesión desde la computadora en la nube → visible, con el texto aprobado y el video; `python3 ia/verificar.py ci` → aprobado en los dos repositorios (31 pruebas del Worker).
- Pendiente: métricas a las 48 horas (el panel las lee solo); lanzamiento A el martes 17/11 a las 9:00; que Emi responda a quien comente.

## 2026-11-13 · API de X conectada al panel
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 13/11/2026: conectar la API de X («hazlo tú»; «tienes permiso tácito de todo»).
- Cambios: diagnóstico con la bitácora del panel (lectura con la llave de Claude guardada en box): el primer intento de «Conectar X» falló al canjear el código (401, Client Secret que no coincidía). La Matriz de Redes añadió el reintento como app pública; Emi volvió a guardar la app y reconectó. A las 17:36 UTC la bitácora registra «Conectó X (OAuth 2.0, app confidencial)» y «regreso correcto». `cuenta/perfil.json` y `references/api.md` reflejan la conexión.
- Archivos: `cuenta/perfil.json`, `skills/x-viral/references/api.md` y este registro.
- Verificación: estado del panel → `x2` (token OAuth 2.0) guardado, `x_app` guardada; publicación real → no ejecutada todavía.
- Pendiente: créditos y tope de gasto en la consola; aprobar el lanzamiento en el panel y hacer la primera publicación con Emi mirando.

## 2026-11-13 · Cuenta de X abierta
- Agente: Claude Code (sesión en la nube)
- Solicitud: la sesión «Matriz de Redes Sociales», 13/11/2026: Emi dijo «listo» tras quitar el candado; confirmarlo.
- Cambios: comprobado en el perfil público a las 16:28 UTC: ya no aparece «These posts are protected» y se ven las pestañas de posts. `cuenta/perfil.json` pasa a `"protegida": false`; la skill y el plan lo reflejan. Siguen pendientes el nombre con acento y el sitio web.
- Archivos: `cuenta/perfil.json`, `skills/x-viral/SKILL.md`, `skills/x-viral/references/playbook.md` y este registro.
- Verificación: perfil público abierto desde box sin sesión → sin candado; `python3 ia/verificar.py ci` → aprobado.
- Pendiente: nombre con acento y sitio web en el perfil; aprobación del lanzamiento en el panel.

## 2026-11-13 · Perfil de X revisado: bio y categoría puestas, candado aún visible
- Agente: Claude Code (sesión en la nube)
- Solicitud: la sesión «Matriz de Redes Sociales», 13/11/2026: Emi dijo que ya quitó el candado; comprobarlo.
- Cambios: `cuenta/perfil.json` y `cuenta/perfil-publico.md` con lo visto en el perfil público a las 16:21 UTC: bio nueva (versión de Emi), categoría «Lawyer & Law Firm», 26 posts, 2 seguidores; **la página pública sigue diciendo «These posts are protected»**; el nombre sigue sin acento y no aparece el sitio web.
- Archivos: `cuenta/perfil.json`, `cuenta/perfil-publico.md` y este registro.
- Verificación: perfil público abierto desde box sin sesión → candado visible.
- Pendiente: que Emi confirme el ajuste «Proteger tus posts» en su teléfono; nombre con acento y sitio web.

## 2026-11-13 · Regla: nunca decir que lo hizo una IA
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 13/11/2026, por medio de la sesión «Matriz de Redes Sociales»: «jamás en nada digas que lo armó una IA». Las herramientas las construyó él, con IA.
- Cambios: límite nuevo en `pilares.md`, `ia/REGLAS.md` y la regla 3 de la skill; `revisar` da error si un texto atribuye la autoría a una IA («lo escribió una IA», «generado por IA», «texto de IA») y deja pasar «armé una IA que…», «trabajo con IA», «uso IA». Los borradores de la campaña de lanzamiento cumplen.
- Archivos: `skills/x-viral/{SKILL.md,references/pilares.md,scripts/xviral.py,scripts/test_xviral.py}`, `ia/REGLAS.md` y este registro.
- Verificación: `python3 ia/verificar.py ci` → aprobado; `xviral.py revisar cuenta/privado/lanzamiento.json` → sin errores.
- Pendiente: ninguno nuevo.

## 2026-11-13 · x-viral 1.1.0: publicación por la API oficial, perfil y administración
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 13/11/2026: «usaremos la API»; panel para ver, editar y publicar los posts (o autorizar desde Claude); perfil completo y cómo administrarlo, «sin temor a gastar, pero sin gastar a lo bruto»; usar las herramientas de creador; texto para el formulario de la cuenta de desarrollador. Abrió su cuenta de desarrollador ese día.
- Cambios: (1) Regla nueva: lo que Emi apruebe puede publicarse por la API oficial de X; sigue prohibido iniciar sesión como persona, interactuar por él y escribir las llaves fuera del panel (`ia/REGLAS.md`, `AGENTS.md`, `CLAUDE.md`, instrucciones de proyecto, regla 1 de la skill, `programacion.md`). (2) `references/api.md`: arquitectura (panel de la Matriz de Redes en Cloudflare con las llaves como secretos; aprobación desde el panel o desde Claude), precios oficiales (0.015 USD por post, 0.20 con enlace), tope de 10 USD al mes sin recarga automática, enlaces en la bio, app con lectura y escritura sin mensajes directos. (3) `references/perfil-y-administracion.md`: perfil completo, privacidad y seguridad, notificaciones, Premium (no da ventaja en el ranking), herramientas de creador (analítica, Creator Studio, Original Content Rewards, Media Studio, artículos, listas), rutina y política de gasto. (4) `revisar` avisa del costo cuando un post lleva enlace. (5) El panel se le encargó a la sesión de la Matriz de Redes, dueña del panel de todas las redes.
- Archivos: `skills/x-viral/{SKILL.md,references/api.md,references/perfil-y-administracion.md,references/programacion.md,scripts/xviral.py,scripts/test_xviral.py}`, puentes de la skill, `cuenta/perfil.json`, `ia/{REGLAS,INSTRUCCIONES_PROYECTO}.md`, `AGENTS.md`, `CLAUDE.md`, `README.md` y este registro.
- Verificación: `python3 ia/verificar.py ci` → aprobado (pruebas de `xviral.py` y `verificar.py`, skill y puentes); conexión con la API → no hecha (faltan la app y sus llaves); precios → resumen de la página oficial vía búsqueda, no abierta directamente.
- Pendiente: Emi crea la app y fija el tope de gasto; la Matriz de Redes construye el panel con la publicación; primera publicación de prueba con Emi mirando; reinstalar la skill 1.1.0 en Claude.

## 2026-11-13 · Coordinación con la Matriz de Redes y campaña de lanzamiento
- Agente: Claude Code (sesión en la nube)
- Solicitud: la sesión «Matriz de Redes Sociales», 13/11/2026, con respuestas de Emi: objetivos marca personal > influencia política > comunidad; aprobación en paquete semanal; campaña de lanzamiento «lo que construí uniendo IA y Derecho» con un post en X y, después, un post derivado de su video del DOF.
- Cambios: ninguno en la skill. El recordatorio del lunes 16/11 a las 8:00 ya no pregunta a Emi por su cuenta: lee lo que junte la Matriz de Redes, le manda lo que falte para X y le entrega la semana como parte del paquete semanal. Se respondió a la Matriz con el encaje en la primera semana, la recomendación de quitar la protección antes de lanzar (condición del lanzamiento), el formato propuesto (post original de texto autosuficiente con imagen opcional; el video del DOF nativo en un post aparte, 2 a 4 días después), el riesgo de contenido (nada de Castorena, INDEP, expedientes ni cifras de asuntos) y ocho preguntas para Emi.
- Archivos: este registro.
- Verificación: mensaje entregado y recordatorio actualizado según la herramienta de sesiones.
- Pendiente: respuestas de Emi por medio de la Matriz; borrador del lanzamiento.

## 2026-11-13 · Perfil público propuesto y Matriz de Redes
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 13/11/2026: «dame la descripción perfecta para X» y crear una sesión que sea la matriz de redes sociales, que decida y que todo se documente y retroalimente entre redes y video.
- Cambios: `cuenta/perfil-publico.md` con nombre, biografía (tres opciones contadas con el contador de la skill), ubicación y enlace a emilianomilla.site, con su razonamiento. Se abrió la sesión «Matriz de Redes Sociales» con un encargo detallado (integrantes, modelo de datos, criterios de decisión, contrato de datos entre skills, ciclos diario, semanal, mensual y trimestral, protocolos, registro en la Matriz General); repositorio previsto `lianfixx/REDES`. Se avisó a las sesiones de LinkedIn, TikTok e Instagram. x-viral adoptará el contrato de datos cuando la Matriz de Redes lo proponga.
- Archivos: `cuenta/perfil-publico.md` y este registro.
- Verificación: `python3 ia/verificar.py ci` → aprobado; sesión creada y mensajes entregados según la herramienta de sesiones.
- Pendiente: Emi elige biografía y la cambia; crear `lianfixx/REDES` junto con los otros tres repositorios.

## 2026-11-13 · Skills hermanas para LinkedIn, TikTok e Instagram
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 13/11/2026: hacer algo como x-viral para LinkedIn, TikTok e Instagram (Reels), cada una en su propia sesión.
- Cambios: ninguno en la skill. Se abrieron tres sesiones de Claude Code, una por red, con un encargo que usa este repositorio como plantilla de método y estructura, y que traslada lo aprendido aquí (fuente primaria, preguntas juntas, auditoría independiente, nadie inicia sesión en las cuentas de Emi, frontera con Vox Studio). Repositorios previstos: `lianfixx/LinkedIn`, `lianfixx/TikTok` y `lianfixx/Instagram`. No se pudieron crear: la llave de GitHub del box no tiene permiso para crear repositorios; los crea Emi con Muse.
- Archivos: este registro.
- Verificación: sesiones creadas (lo confirma la herramienta de sesiones); creación de repositorios por API → rechazada con 403.
- Pendiente: crear los tres repositorios vacíos.

## 2026-11-11 · Skill 1.0.3 instalada en Claude
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026, en chat de Claude Code: reporte de Muse sobre la reinstalación de la skill.
- Cambios: ninguno en la skill. Se registra que Muse reemplazó en claude.ai la versión 1.0.2 por la 1.0.3 (descargada de `main`), sin eliminar la anterior; queda una sola skill «x-viral», activada, con la descripción vigente. La app la muestra como «v2 · actual», su contador interno de reemplazos.
- Archivos: este registro.
- Verificación: según el reporte de Muse que pasó Emi; esta sesión no puede ver los ajustes de claude.ai.
- Pendiente: cierra el punto (b) de la entrada 1.0.3. Siguen (a) y (c).

## 2026-11-11 · x-viral 1.0.3: X bloquea el inicio de sesión; Emi publica, la IA entrega
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026, en chat de Claude Code: reporte del encargo de Muse. Hechas: rama por defecto `main`, conector de GitHub en la tarea semanal, skill x-viral 1.0.2 instalada en Claude (y vox-studio 0.12.0). Bloqueadas: iniciar sesión en X y leer datos del perfil, porque X rechazó el inicio de sesión en box y en la máquina virtual el 10 y el 11/11 («Sorry, you are not allowed to log in at this time»). Instrucción de Emi: no intentar iniciar sesión en X.
- Cambios: el modo de trabajo pasa de «programar con aprobación» a «la IA entrega cada post aprobado listo para copiar y Emi lo publica o programa». Queda prohibido en `ia/REGLAS.md` intentar iniciar sesión en X. Ajustados la skill (regla 1, flujo, estado de la cuenta), `programacion.md` (modo vigente, formato de entrega, vía con navegador como no disponible), el plan (Emi revisa sus 24 posts y quita la protección desde su teléfono; métricas por captura), los encargos, `AGENTS.md`, `CLAUDE.md` y las instrucciones de proyecto. Puente con Vox Studio: ya está en `main` y atendió la petición (sección «Solo video» de su skill); se quitó `vox_ref` del perfil y se cerró `puente/PETICION-vox.md`. `docs/PROMPT-MUSE.md` queda cerrado con su resultado.
- Archivos: `skills/x-viral/SKILL.md` y sus dos puentes, `skills/x-viral/references/{programacion,playbook,prompts,conexion-vox,portabilidad}.md`, `cuenta/perfil.json`, `puente/PETICION-vox.md`, `ia/{REGLAS,INSTRUCCIONES_PROYECTO}.md`, `docs/PROMPT-MUSE.md`, `AGENTS.md`, `CLAUDE.md`, `README.md` y este registro.
- Verificación: `python3 ia/verificar.py ci` → aprobado; `xviral.py vox leer` → aprobado, lee de la rama `main` de Vox Studio; estado de las tareas de Muse → según el reporte de Emi, no comprobado por esta sesión salvo la existencia de `main`; inicio de sesión en X → no intentado, por instrucción.
- Pendiente: (a) Emi: revisar sus 24 posts y quitar la protección desde su teléfono; pasar la fecha exacta de «Se unió» y el número de seguidores; decidir Premium. (b) Volver a instalar en Claude la versión 1.0.3 de la skill (la instalada es la 1.0.2 y aún habla de programar desde box). (c) Primera semana el 16/11/2026.

## 2026-11-10 · Candidatas de conversación, encargo para Muse y fecha de arranque
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 10/11/2026, en chat de Claude Code: sugerir cuentas candidatas, dar un encargo para que Muse haga lo que falta, empezar a publicar el lunes siguiente; dijo que piensa contratar Premium y que recuerda que su cuenta tiene cerca de un año.
- Cambios: `cuenta/mutuals.md` con 24 cuentas candidatas en tres pilares, cada una abierta en X ese día para comprobar que existe (se descartaron siete que ya no existen o cambiaron de dueño); `docs/PROMPT-MUSE.md` con el encargo para Muse (rama por defecto, sesión de X en box, conector de GitHub para la tarea semanal, instalar la skill en claude.ai y traer datos); `cuenta/perfil.json` con el arranque el 16/11/2026, la intención de Premium y la nota sobre la fecha de creación (X muestra abril de 2026).
- Archivos: `cuenta/mutuals.md`, `cuenta/perfil.json`, `docs/PROMPT-MUSE.md`, `README.md` y este registro.
- Verificación: `python3 ia/verificar.py ci` → aprobado; perfiles de las 24 candidatas → abiertos uno por uno desde box; encargo para Muse → no ejecutado (lo corre Emi).
- Pendiente: los de la entrada anterior; correr el encargo de Muse; con sesión de X en box, leer los 24 posts existentes y revisarlos con Emi antes de quitar la protección.

## 2026-11-10 · x-viral 1.0.2: estado real de la cuenta, ejemplo de semana y rama main
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 10/11/2026, en chat de Claude Code: hacer lo mejor con la rama principal (con su permiso expreso), mantener público el repositorio, explicar lo pendiente, y continuar, auditar, mejorar y finalizar.
- Cambios: (1) Se vio el perfil público de `@emilianomilla_` desde box: creada en abril de 2026, 24 posts, 42 seguidos, 2 seguidores y posts protegidos. Queda en `cuenta/perfil.json`, en la skill y como paso 0 del plan (quitar la protección y revisar antes los 24 posts existentes); `revisar --para programado` avisa mientras `protegida` sea `true`. (2) Ejemplo de semana completo y válido en `skills/x-viral/assets/semana.ejemplo.json`, cubierto por una prueba. (3) El plan explica qué son las cuentas de `cuenta/mutuals.md` (de otras personas, para conversar) y por qué. (4) El control valida también que `cuenta/perfil.json` se pueda leer. (5) Pruebas corridas en Python 3.9, 3.11, 3.12 y 3.13. (6) Rama `main` creada con este contenido.
- Archivos: `cuenta/{perfil.json,README.md}`, `skills/x-viral/{SKILL.md,assets/semana.ejemplo.json}`, `skills/x-viral/scripts/{xviral.py,test_xviral.py}`, `skills/x-viral/references/{playbook.md,redaccion.md,portabilidad.md}`, `ia/verificar.py`, `docs/AUDITORIA-2026-11-10.md`, `README.md` y este registro.
- Verificación: `python3 ia/verificar.py ci` → aprobado (48 pruebas de `xviral.py`, 3 de `verificar.py`); las mismas pruebas con Python 3.9, 3.11 y 3.12 → aprobado; `xviral.py semana skills/x-viral/assets/semana.ejemplo.json` → aprobado sin avisos; workflow «Control de la skill» en GitHub sobre 1.0.1 → aprobado; lectura de los 24 posts existentes → bloqueada (cuenta protegida y box sin sesión de X); programación en X y tarea semanal → no ejecutadas.
- Pendiente: (a) Emi: revisar sus 24 posts, quitar la protección cuando decida y poner `"protegida": false`; elegir las primeras cuentas de `cuenta/mutuals.md`; decidir Premium; dar material y postura para la primera semana. (b) Poner `main` como rama por defecto en GitHub (Settings → General → Default branch): hasta entonces la vigilancia semanal de GitHub corre desde la rama `claude/zealous-brown-7imdnq`. (c) Iniciar sesión de X en box para poder programar. (d) Aplicar `puente/PETICION-vox.md` en Vox Studio. (e) Decidir si se instalan aquí los frenos automáticos de otros repositorios.

## 2026-11-10 · x-viral 1.0.1: correcciones de la revisión independiente
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 10/11/2026: «al final audita de fondo, arregla absolutamente todos los errores».
- Cambios: un agente revisor sin contexto previo auditó el repositorio (código con entradas límite, 37 afirmaciones contra el código de X, enlaces, órdenes, privacidad y redacción). Se corrigió: (1) **Aprobación**: `aprobado_por_emi` y `reescrito` aceptaban `false`, `0` o cualquier texto; ahora la aprobación se anota con la orden nueva `xviral.py aprobar`, que guarda fecha, medio y una huella del texto, y `revisar` rechaza el post si el texto cambió. (2) Fechas y horas imposibles o pasadas ya no pasan. (3) Duplicados: el comparador fallaba con textos largos o con frases reordenadas; ahora compara secuencia y vocabulario, y detecta ids repetidos. (4) Anzuelos y límites: se quitaron falsos positivos («me da like», «saqué la basura», «fui un idiota») y se cubrieron huecos (plurales, «síganme», «una clienta», «mis clientes», «exp.», texto pegado desde macOS); excepción documentada `excepcion_limite` para asuntos públicos o hipotéticos. (5) Archivos de estado malformados dan un mensaje claro en vez de un error de Python; escrituras atómicas. (6) Semana: separación que cruza la medianoche, lo ya publicado cuenta para el máximo diario, balance sin salto brusco entre cinco y seis posts. (7) Contador de caracteres: emojis compuestos, dominios sin `https://` y puntuación final. (8) `pesos comparar` vigila también interruptores (verdadero/falso) y los 17 archivos de X que cita `algoritmo.md`, avisa de commit nuevo y sella la fecha de verificación con `--sellar`. (9) `vox leer` prueba `main` y luego la rama de respaldo `vox_ref`, y marca lo leído como información, no instrucciones. (10) Documentación: órdenes completas en lugar de `$X`; qué del protocolo común no aplica aquí; autorización de la tarea semanal para abrir pull request; zona horaria al programar; qué hacer si un post programado debe cambiar; ocho precisiones de hecho en `algoritmo.md` (entre ellas, que el significado de `llm_slop` es una inferencia a partir del nombre); afirmaciones de «probado» alineadas con lo realmente probado. (11) Control: sin git revisa todos los archivos; ya no se excluye a sí mismo del escaneo de secretos.
- Archivos: `skills/x-viral/scripts/{xviral.py,test_xviral.py}`, `skills/x-viral/data/pesos.json`, `skills/x-viral/SKILL.md`, `skills/x-viral/references/*.md`, `ia/{verificar.py,test_verificar.py,REGLAS.md}`, `cuenta/{perfil.json,README.md,mutuals.md}`, `puente/PETICION-vox.md`, `docs/AUDITORIA-2026-11-10.md`, `README.md` y este registro.
- Verificación: `python3 ia/verificar.py ci` → aprobado (46 pruebas de `xviral.py`, 3 de `verificar.py`, skill y puentes, pesos, registro, secretos); `pesos extraer` y `pesos comparar --sellar` contra el clon real → aprobado, sin cambios; `vox leer` por red → aprobado por la rama de respaldo; workflow «Control de la skill» en GitHub sobre el commit anterior → ver su resultado en la pestaña Actions; Python 3.9 a 3.12 → no ejecutado (solo hay 3.13 en esta máquina); programación en X y tarea semanal → no ejecutadas.
- Pendiente: los de la entrada anterior. Además, hallazgo de la revisión que decide Emi: el repositorio es público y sus reglas mencionan su relación con dos despachos y con Acción Juvenil; si prefiere no exponerlo, volver privado el repositorio.

## 2026-11-10 · x-viral 1.0.0: skill de X a partir del video de Santi, auditada contra el código vigente
- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 10/11/2026, en chat de Claude Code: analizar el video de Santi Muñoz sobre el algoritmo de X, su reporte y el repositorio `xai-org/x-algorithm` para crear una skill; usar box; preguntar todo lo necesario; auditar a fondo; pilares de estilo de vida y gym, IA + Derecho en México y opinión política; documentar todo en GitHub; que sirva en cualquier IA; conectarla con Vox Studio con instrucciones separadas. Respuestas de Emi el mismo día: cuenta nueva `@emilianomilla_`; objetivos de marca personal, influencia política y comunidad de IA + Derecho; pilares a partes iguales; política como analista jurídico con postura, crítico independiente; programar con su aprobación; todas las funciones; revisión semanal automática; rama y pull request a `main`; los cuatro límites; todos los formatos.
- Cambios: (1) Transcripción del video obtenida desde box y analizada; encargo de Santi reconstruido. (2) Reporte de Santi cotejado contra el commit `660cd74` del código de X por tres verificaciones independientes: 19 correcciones documentadas en `docs/AUDITORIA-2026-11-10.md`, entre ellas que los pesos no son equivalencias entre acciones, que el primer like no se puede fabricar fuera de Inicio y que cambiaron el empujón de arranque, el número de reglas de visibilidad y la duración de la etiqueta por texto de IA. (3) Skill `x-viral` con nueve referencias (errata corregida el 10/11/2026: decía «ocho»), script `xviral.py` (pesos del algoritmo desde el código vivo, revisión de borradores y semanas, balance, registro de publicados, aprendizajes y puente con Vox Studio) y datos `pesos.json`. (4) Estado inicial de la cuenta en `cuenta/` y puente en `puente/`. (5) Puentes para Claude Code y agentes, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, instrucciones de proyecto para ChatGPT y Gemini. (6) Protocolo común entre IA (copia de `lianfixx/VIDEOS-IA-SKILL-MILLA`), reglas propias, control `ia/verificar.py` y dos workflows: control en cada push y vigilancia semanal del algoritmo.
- Archivos: `skills/x-viral/**`, `.claude/skills/x-viral/SKILL.md`, `.agents/skills/x-viral/SKILL.md`, `cuenta/**`, `puente/**`, `ia/**`, `.github/workflows/{control,algoritmo}.yml`, `docs/AUDITORIA-2026-11-10.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `README.md`, `.gitignore` y este registro.
- Verificación: `python3 ia/verificar.py ci` → aprobado (35 pruebas de `xviral.py`, 3 de `verificar.py`, `check_skill.py` sobre la skill y sus dos puentes, pesos legibles, registro, secretos); `xviral.py pesos extraer` y `pesos comparar` contra el clon real de `xai-org/x-algorithm` → aprobado, sin diferencias; `xviral.py vox leer` con copia local y por red contra la rama de trabajo de Vox Studio → aprobado, contra `main` → no disponible (Vox Studio aún no está fusionado allá); enlaces relativos de todos los Markdown → 0 rotos; workflows de GitHub → no ejecutados hasta el primer push; programación en X → no ejecutada; revisión independiente de la skill por otro agente → en curso al momento de este commit, sus correcciones irán en la entrada siguiente.
- Pendiente: (a) Emi: primeras correcciones de voz, cuentas iniciales de `cuenta/mutuals.md`, fecha de creación de la cuenta y si contrata Premium. (b) Programar en X no se ha ejecutado contra la cuenta real. (c) Aplicar `puente/PETICION-vox.md` en el repositorio de Vox Studio. (d) Decidir si se instalan aquí los frenos automáticos de otros repositorios (`guard.py`, hooks). (e) El repositorio es público: decidir si se vuelve privado para sincronizar borradores.
