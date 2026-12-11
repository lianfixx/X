# Revisión del algoritmo por la API, con relevo de la suscripción

Emi, 10/12/2026: «Arma los tres». Esta es la parte de X. La revisión semanal del algoritmo la hace primero la API de Claude, con créditos de API; la tarea programada de la suscripción («Revisión semanal del algoritmo de X (x-viral)», lunes 12:47) queda de respaldo y solo trabaja cuando la API no terminó. Sigue el método de la skill `api-relevo` de `lianfixx/MATRIZ` (vía D sin modelo primero, vía A solo si hace falta, estado público por corrida, relevo S).

## Piezas

| Pieza | Qué hace |
|---|---|
| [`.github/workflows/algoritmo-api.yml`](../.github/workflows/algoritmo-api.yml) | Lunes 18:47 UTC (12:47 en Ciudad de México) y a mano desde Actions, con `seco` y `max_usd`. |
| [`automatizaciones/algoritmo_api.py`](../automatizaciones/algoritmo_api.py) | Decide, compara, llama a la API si hace falta, valida, abre la rama y el pull request y escribe el estado. Solo biblioteca estándar. |
| [`automatizaciones/test_algoritmo_api.py`](../automatizaciones/test_algoritmo_api.py) | Pruebas sin costo; corren dentro de `python3 ia/verificar.py ci`. |
| `automatizaciones/algoritmo-api.json` | Estado de la última corrida. Solo lo escribe el script. Público: no lleva texto del modelo. |
| [`.github/workflows/algoritmo.yml`](../.github/workflows/algoritmo.yml) | Sin cambios: sigue marcando en rojo cada lunes si X cambió. |

## Qué hace cada corrida

1. **Sin modelo, costo cero.** Clona `xai-org/x-algorithm` (solo lectura: nada de X se ejecuta, `git diff` va sin `textconv` ni diff externos) y corre lo mismo que la tarea: `xviral.py pesos comparar --repo … --sellar`.
   - **Sin cambios y mismo commit** → estado `sin_cambios`. Como la tarea, deshace el sello y no toca la skill.
   - **Commit nuevo sin cambios de parámetros** → rama `algoritmo-api/<commit de X>` con `pesos.json` sellado, `algoritmo_commit` de SKILL.md al día (si no, `verificar.py ci` falla) y la entrada en `CHANGELOG.md`; pull request. Estado `solo_commit`.
   - **`comparar` falla** (por ejemplo, X cambió el formato de `param.rs`) → `fallo`.
2. **Antes de gastar:** si ya hay un pull request abierto cuyo `pesos.json` está en el commit vivo de X (de esta vía o de la suscripción) → `ya_en_pr`. Si la rama de esta vía ya existe sin pull request → `rama_lista_sin_pr`. No se repite el trabajo.
3. **Cambió algún parámetro, interruptor, archivo citado o «Notable Updates»:**
   - Sin el secreto `ANTHROPIC_API_KEY` → `no_configurado`. No se crea rama: la suscripción hace el trabajo completo.
   - Con llave, el script arma el material: la lista de cambios de `comparar`, las secciones nuevas del README de X, el diff numerado de `param.rs`, `vm-ranker/params.rs` y de cada archivo citado que cambió (número de línea del commit nuevo), el mapa de cada cita `archivo:línea` de `algoritmo.md` a su línea nueva, y los cuatro archivos que la tarea actualiza (`algoritmo.md`, `SKILL.md`, `playbook.md`, `redaccion.md`). Si el material pasa de 330 000 caracteres no se recorta: `fallo` y entra la suscripción.
   - Llama una vez a **Sonnet 5.5** (`claude-sonnet-5-5`, esfuerzo `high`, salida JSON con esquema, en flujo) con un tope de salida calculado para no pasar `max_usd`. El modelo devuelve reemplazos exactos, un resumen para el pull request y uno para el registro.
   - **El código comprueba todo:** solo esas cuatro rutas; cada fragmento a reemplazar existe una sola vez; el frontmatter de SKILL.md no lo toca el modelo; la primera línea y el tamaño de cada archivo se conservan; `algoritmo.md` cita el commit nuevo; cada cita `archivo:línea` existe y cabe en el archivo del commit nuevo; el costo real (de `usage`) no pasa el tope. Luego corre `xviral.py pesos extraer`, sube `metadata.version` (menor), `release_date` y `algoritmo_commit`, escribe la entrada de `CHANGELOG.md` y exige `python3 ia/verificar.py ci` aprobado. Si algo falla, restaura los archivos y queda `fallo` (o `tope`).
   - Rama `algoritmo-api/<commit de X>` y pull request con el resumen en lenguaje llano. Estado `ok`. Nunca fusiona.
4. **Pull request:** con `gh pr create` y el `GITHUB_TOKEN`. Si GitHub no deja que Actions abra pull requests en este repositorio, la rama queda subida y el estado es `rama_lista_sin_pr`; el workflow termina en verde.
5. **Estado:** el script escribe `automatizaciones/algoritmo-api.json` y su entrada en `CHANGELOG.md` en un commit propio sobre `main` (`IA-Actor: GitHub Actions (algoritmo-api)`). Si abrió una rama, después integra `main` en ella con un merge (sin reescribir historia) para que el pull request no quede en conflicto por `CHANGELOG.md`; solo toca ramas `algoritmo-api/…`.

En los registros de Actions solo salen conteos, costo, rama y enlace del pull request.

## Estados

| Estado | Qué pasó | ¿Entra la suscripción? |
|---|---|---|
| `sin_cambios` | X no cambió. Costo 0. | No |
| `solo_commit` | Commit nuevo de X sin cambios de parámetros; pull request sin modelo. Costo 0. | No |
| `ok` | La API actualizó la referencia y abrió el pull request. | No (solo comprueba) |
| `ya_en_pr` | Ya hay un pull request abierto con ese commit de X. | No |
| `rama_lista_sin_pr` | La rama está subida pero falta el pull request. | Solo para abrirlo |
| `no_configurado` | X cambió y falta `ANTHROPIC_API_KEY`. | Sí, revisión completa |
| `fallo` | La API, una comprobación o git no terminaron; ver `motivo`. | Sí, revisión completa |
| `tope` | El costo no cabía en `max_usd`. | Sí, revisión completa |

Campos del estado: `fecha` (día de México), `estado`, `motivo`, `commit_x`, `commit_guardado`, `cambios`, `modelo`, `entrada`, `salida`, `costo_usd`, `max_usd`, `run_id`, `rama`, `pr`.

## Lo que Emi tiene que hacer una vez

1. **Secreto `ANTHROPIC_API_KEY`** en `lianfixx/X` → Settings → Secrets and variables → Actions. Conviene una llave de un espacio de Claude Console con tope mensual (por ejemplo el espacio `matriz`, 10 USD al mes, o uno propio de 5 USD). Sin el secreto todo funciona igual, salvo que las semanas con cambios quedan `no_configurado` y las hace la suscripción.
2. **Permiso para abrir pull requests:** Settings → Actions → General → Workflow permissions → marcar «Allow GitHub Actions to create and approve pull requests». Sin él las ramas se suben y el estado queda `rama_lista_sin_pr`.
3. **Pegar el párrafo de abajo** al principio del prompt de la tarea programada.

## Costo

- Semana sin cambios o con commit sin cambios de parámetros: 0 USD.
- Semana con cambios: una llamada a Sonnet 5.5 (2 USD por millón de tokens de entrada, 10 de salida; precios de `skills/api-relevo/references/modelos-y-costos.md` de la Matriz, 25/11/2026). Con los cambios del commit `26cc435` de X (131 diferencias, 10/12/2026) el material mide unos 200 000 caracteres: cálculo conservador de 80 000 tokens de entrada, costo máximo de 0.48 USD con 32 000 tokens de salida; lo normal es menos. Tope por corrida: 1.00 USD (`max_usd`).
- Por qué Sonnet y no Opus: el trabajo es leer diffs y corregir texto con criterio, que es lo que la Matriz asigna a Sonnet; el código valida rutas, fragmentos, citas y el control, y Emi revisa el pull request antes de fusionar. Opus 5.5 costaría el doble. Si un pull request sale flojo, cambiar `MODELO` en el script a `claude-opus-5-5` (y anotarlo en `CHANGELOG.md`).

## Cómo se mantienen iguales las dos vías

| Tarea de la suscripción | Vía API |
|---|---|
| Paso 2, clonar X solo para leer | Paso «Clonar el código de X» del workflow |
| Paso 3, `pesos comparar --sellar` | Igual, dentro del script |
| Paso 4, sin cambios: deshacer y no subir nada | `sin_cambios`; solo se sube el archivo de estado |
| Paso 5, commit nuevo: `pesos.json`, registro, ci, rama y PR | `solo_commit` (además `algoritmo_commit`, que exige el control) |
| Paso 6, cambios: diff, verificar con archivo y línea, actualizar `algoritmo.md` y dependientes, `pesos extraer`, versión y `algoritmo_commit`, registro, ci, rama y PR | `ok`, con Sonnet 5.5 y las comprobaciones de código de arriba |
| Paso 7, no publicar, no cambiar pilares, límites ni reglas | Solo cuatro rutas permitidas; el prompt lo prohíbe; nunca fusiona |

Regla de la Matriz (23/11/2026): toda mejora va a las dos vías. Si cambia el procedimiento de la tarea, se cambia en el mismo trabajo el script y este documento, y al revés. Antes de cerrar un cambio, comparar el prompt de la tarea con esta tabla.

## Párrafo para la tarea programada

Pegar al principio del prompt de «Revisión semanal del algoritmo de X (x-viral)», antes del paso 1. Lo pega Emi (o una sesión con su pedido); este repositorio no cambia la tarea.

> PASO 0 · VÍA API (desde el 10/12/2026). La revisión la hace primero el workflow «Algoritmo de X por la API» de lianfixx/X; tú eres el respaldo. Añade y clona el repositorio como dice el paso 1 y lee automatizaciones/algoritmo-api.json (ver docs/relevo-api.md). Si no existe o su «fecha» no es de hoy, espera hasta 15 minutos haciendo git pull cada 5, por si el workflow está corriendo. Si la fecha es de hoy y el estado es «sin_cambios», «solo_commit», «ok» o «ya_en_pr», comprueba que sea cierto (para «sin_cambios», que «git ls-remote https://github.com/xai-org/x-algorithm HEAD» empiece con «commit_x»; para los demás, que la rama o el pull request de «rama» o «pr» exista y que su skills/x-viral/data/pesos.json tenga ese commit) y termina con una línea: «La API hizo la revisión del algoritmo de X (estado, costo USD). Nada que hacer de tu parte.» Si el estado es «rama_lista_sin_pr», abre el pull request de esa rama hacia main si tienes con qué (si no, dile a Emi el nombre de la rama) y termina. En cualquier otro caso (sin estado de hoy, «no_configurado», «fallo», «tope», o una comprobación que no cuadra) haz la revisión completa de los pasos 1 a 7 como siempre y pon en tu resumen el estado y el «motivo» que dejó la API. No edites automatizaciones/algoritmo-api.json: solo lo escribe el workflow.

## Probar

- Sin costo: Actions → «Algoritmo de X por la API» → Run workflow con `seco` marcado. No llama a la API ni escribe nada; el resumen dice qué haría, cuántos tokens calcula y el costo máximo.
- Local: `python3 automatizaciones/algoritmo_api.py --repo-x RUTA_DEL_CLON --seco`, o `--sin-publicar` para hacerlo todo en la copia local sin commit, push ni pull request (sin llave, una semana con cambios queda `no_configurado`).
- Pruebas: `python3 ia/verificar.py ci`.

## Límites conocidos

- El reloj de GitHub puede disparar horas tarde. El workflow y la tarea están a la misma hora, así que muchas semanas la tarea no encontrará estado de hoy y hará la revisión completa; si después corre el workflow, verá el pull request de la tarea y quedará `ya_en_pr` sin gastar. Para que la API trabaje de verdad, conviene mover la tarea más tarde (por ejemplo 15:47) o que el vigilante de la Matriz lance el workflow; lo decide Emi.
- Los pushes con `GITHUB_TOKEN` no disparan otros workflows: `control.yml` no corre sobre los commits del bot ni sobre su pull request. Por eso el script corre `python3 ia/verificar.py ci` antes de cada commit de rama.
- Cada corrida deja un commit de estado en `main` con su entrada en `CHANGELOG.md` (una por semana), para cumplir «todo commit con registro».
- El texto del modelo puede equivocarse aunque pase las comprobaciones (una cita puede caber en el archivo y apuntar a otra cosa): por eso el pull request nunca se fusiona solo.
- La vía API no lee el resto del repositorio de X (lo mismo que la tarea).
