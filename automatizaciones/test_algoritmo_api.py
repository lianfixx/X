#!/usr/bin/env python3
"""Pruebas sin costo de automatizaciones/algoritmo_api.py (no llaman a la API ni tocan git).

Correr: python3 -m unittest discover -s automatizaciones -p 'test_*.py'
"""
from __future__ import annotations

import json
import unittest

import algoritmo_api as aa

SKILL = '---\nname: x-viral\nmetadata:\n  version: "1.1.0"\n  release_date: "2026-11-10"\n  algoritmo_commit: "660cd74"\n---\n\n# x-viral\nCuerpo.\n'


def originales(**extra):
    base = {r: f"# Título de {r}\n\nTexto único de {r}.\n" for r in aa.PERMITIDAS}
    base[aa.SKILL_REL] = SKILL
    base[aa.ALGORITMO_REL] = "# Lo que dice el código de X\n\nFuente: commit `660cd74`.\nPeso `param.rs:10-12`.\n"
    base.update(extra)
    return base


class Decision(unittest.TestCase):
    def test_clasificar(self):
        self.assertEqual(aa.clasificar(0, "a", "a"), "sin_cambios")
        self.assertEqual(aa.clasificar(0, "a", "b"), "solo_commit")
        self.assertEqual(aa.clasificar(1, "a", "b"), "cambios")
        self.assertEqual(aa.clasificar(1, "a", "a"), "cambios")
        self.assertEqual(aa.clasificar(2, "a", "b"), "falla")

    def test_siguiente_paso(self):
        p = aa.siguiente_paso
        self.assertEqual(p("sin_cambios", None, False, False), "terminar")
        self.assertEqual(p("sin_cambios", None, True, True), "terminar")
        self.assertEqual(p("falla", None, True, False), "fallo")
        self.assertEqual(p("solo_commit", None, False, False), "rama_d")      # sin llave: la vía D no la necesita
        self.assertEqual(p("cambios", None, False, False), "no_configurado")
        self.assertEqual(p("cambios", None, True, False), "api")
        self.assertEqual(p("cambios", None, True, True), "seco")
        self.assertEqual(p("cambios", ("ya_en_pr", "r", "u"), True, False), "ya_propuesto")
        self.assertEqual(p("solo_commit", ("rama_lista_sin_pr", "r", ""), True, False), "ya_propuesto")

    def test_estados_documentados(self):
        for e in aa.ESTADOS:
            self.assertIn(e, aa.LEGIBLE)


class Costos(unittest.TestCase):
    def test_costo_sonnet(self):
        self.assertAlmostEqual(aa.costo("claude-sonnet-5-5", 1_000_000, 100_000), 3.0)

    def test_modelo_desconocido_se_cobra_como_el_mas_caro(self):
        self.assertEqual(aa.precio("otro-modelo"), aa.PRECIO_DESCONOCIDO)
        self.assertEqual(aa.precio("claude-sonnet-5-5"), (2.0, 10.0))

    def test_presupuesto_respeta_tope(self):
        ent = 60_000
        mt = aa.presupuesto_salida(1.0, ent)
        self.assertLessEqual(mt, aa.MAX_TOKENS)
        self.assertLessEqual(aa.costo(aa.MODELO, ent, mt), 1.0)
        # Con un tope chico la salida máxima baja y el costo máximo nunca pasa el tope.
        for tope in (0.05, 0.2, 0.3):
            mt = aa.presupuesto_salida(tope, ent)
            if mt:  # con 0 la corrida no llama (queda «tope»)
                self.assertLessEqual(aa.costo(aa.MODELO, ent, mt), tope + 1e-9)
        self.assertEqual(aa.presupuesto_salida(0.05, ent), 0)

    def test_presupuesto_sin_dinero(self):
        self.assertEqual(aa.presupuesto_salida(0.1, 10_000_000), 0)
        self.assertLess(aa.presupuesto_salida(0.13, 60_000), aa.MIN_TOKENS_SALIDA)

    def test_tokens_aprox_cuenta_de_mas(self):
        self.assertGreaterEqual(aa.tokens_aprox("a" * 3000), 1000)


class Rutas(unittest.TestCase):
    def test_solo_rutas_permitidas(self):
        for r in aa.PERMITIDAS:
            self.assertTrue(aa.ruta_permitida(r))
        for r in ("ia/REGLAS.md", "skills/x-viral/references/../../../ia/REGLAS.md", "/etc/passwd",
                  "skills/x-viral/data/pesos.json", ".github/workflows/control.yml", "CHANGELOG.md", "", None, 3):
            self.assertFalse(aa.ruta_permitida(r), r)

    def test_edicion_fuera_de_rutas_se_rechaza(self):
        with self.assertRaises(aa.ErrorSalida):
            aa.aplicar_ediciones(originales(), [{"ruta": "ia/REGLAS.md", "buscar": "x", "reemplazar": "y"}])


class Ediciones(unittest.TestCase):
    def test_aplica_en_orden(self):
        o = originales()
        n = aa.aplicar_ediciones(o, [
            {"ruta": aa.ALGORITMO_REL, "buscar": "commit `660cd74`", "reemplazar": "commit `26cc435`"},
            {"ruta": aa.ALGORITMO_REL, "buscar": "`26cc435`.", "reemplazar": "`26cc435` (11/12/2026)."},
        ])
        self.assertIn("26cc435` (11/12/2026)", n[aa.ALGORITMO_REL])
        self.assertEqual(o[aa.ALGORITMO_REL].count("660cd74"), 1)  # no muta el original

    def test_fragmento_inexistente_o_repetido(self):
        o = originales(**{aa.ALGORITMO_REL: "# T\n\nhola hola\n"})
        with self.assertRaises(aa.ErrorSalida):
            aa.aplicar_ediciones(o, [{"ruta": aa.ALGORITMO_REL, "buscar": "adiós", "reemplazar": "x"}])
        with self.assertRaises(aa.ErrorSalida):
            aa.aplicar_ediciones(o, [{"ruta": aa.ALGORITMO_REL, "buscar": "hola", "reemplazar": "x"}])

    def test_formas_invalidas(self):
        for ed in (None, [], "texto", [{"ruta": aa.ALGORITMO_REL}], [{"ruta": aa.ALGORITMO_REL, "buscar": " ", "reemplazar": "x"}],
                   ["no es objeto"]):
            with self.assertRaises(aa.ErrorSalida):
                aa.aplicar_ediciones(originales(), ed)


class Validacion(unittest.TestCase):
    def test_resultado_bueno(self):
        o = originales()
        n = dict(o)
        n[aa.ALGORITMO_REL] = o[aa.ALGORITMO_REL].replace("660cd74", "26cc435")
        self.assertEqual(aa.validar_resultado(o, n, "26cc4357479"), [])

    def test_frontmatter_titulo_tamano_y_commit(self):
        o = originales()
        n = dict(o)
        n[aa.SKILL_REL] = SKILL.replace('"1.1.0"', '"9.9.9"')
        n[aa.ALGORITMO_REL] = "# Otro título\n"
        errores = " | ".join(aa.validar_resultado(o, n, "26cc4357479"))
        self.assertIn("frontmatter", errores)
        self.assertIn("primera línea", errores)
        self.assertIn("commit nuevo", errores)
        n2 = dict(o)
        n2[aa.ALGORITMO_REL] = o[aa.ALGORITMO_REL].replace("660cd74", "26cc435") + "x" * 5000
        self.assertTrue(any("tamaño" in e for e in aa.validar_resultado(o, n2, "26cc435")))


class Citas(unittest.TestCase):
    ARCHIVOS = {"home-mixer/params/param.rs", "xai-value-model/scoring.rs", "vm-ranker/params.rs",
                "home-mixer/filters/oon_retweet_reply_filter.rs", "phoenix-rankall-strato/lib/eventProcessing.strato",
                "phoenix-rankall-strato/columns/phoenix_rank_all/phoenixRankAllCandidateProcessor.strato",
                "grox/flows/ptos/task.py"}

    def test_extrae_citas(self):
        t = "(`home-mixer/params/param.rs:382-410`, `README.md`) y `scoring.rs:79` y `filters/x.rs`"
        self.assertEqual(aa.citas(t), [("home-mixer/params/param.rs", 382, 410), ("scoring.rs", 79, 79)])

    def test_resolver_abreviaturas(self):
        r = aa.resolver
        self.assertEqual(r("param.rs", self.ARCHIVOS), "home-mixer/params/param.rs")
        self.assertEqual(r("scoring.rs", self.ARCHIVOS), "xai-value-model/scoring.rs")
        self.assertEqual(r("filters/oon_retweet_reply_filter.rs", self.ARCHIVOS),
                         "home-mixer/filters/oon_retweet_reply_filter.rs")
        self.assertEqual(r("phoenix-rankall-strato/…/phoenixRankAllCandidateProcessor.strato", self.ARCHIVOS),
                         "phoenix-rankall-strato/columns/phoenix_rank_all/phoenixRankAllCandidateProcessor.strato")
        self.assertEqual(r("task.py", self.ARCHIVOS), "grox/flows/ptos/task.py")
        self.assertIsNone(r("registry.rs", self.ARCHIVOS))

    def test_validar_citas(self):
        lineas = {"home-mixer/params/param.rs": 100, "xai-value-model/scoring.rs": 50}.get
        bien = "`param.rs:10-20` y `xai-value-model/scoring.rs:1-50` y `skills/x-viral/SKILL.md:9999`"
        self.assertEqual(aa.validar_citas(bien, self.ARCHIVOS, lambda r: lineas(r, 0)), [])
        mal = "`param.rs:90-120` y `registry.rs:3` y `scoring.rs:20-10`"
        self.assertEqual(len(aa.validar_citas(mal, self.ARCHIVOS, lambda r: lineas(r, 0))), 3)

    def test_mapear_linea(self):
        viejas = ["a", "b", "c", "d"]
        nuevas = ["x", "a", "b", "C", "d"]
        self.assertEqual(aa.mapear_linea(viejas, nuevas, 1), 2)
        self.assertEqual(aa.mapear_linea(viejas, nuevas, 4), 5)
        self.assertIsNone(aa.mapear_linea(viejas, nuevas, 3))


class Material(unittest.TestCase):
    def test_numerar_diff(self):
        diff = ("diff --git a/f b/f\nindex 1..2 100644\n--- a/f\n+++ b/f\n@@ -10,3 +12,4 @@ fn x\n"
                " uno\n-dos\n+DOS\n+tres\n cuatro\n\\ No newline at end of file\n")
        n = aa.numerar_diff(diff).splitlines()
        self.assertEqual(n[0], "@@ -10,3 +12,4 @@ fn x")
        self.assertEqual(n[1], "   12 | uno")
        self.assertEqual(n[2], "    - - dos")
        self.assertEqual(n[3], "   13 + DOS")
        self.assertEqual(n[4], "   14 + tres")
        self.assertEqual(n[5], "   15 | cuatro")
        self.assertEqual(len(n), 6)

    def test_secciones_readme(self):
        readme = "# X\n## Notable Updates\n### December 1, 2026\nNuevo A.\n### November 10, 2026\nViejo.\n## Otra\nZ\n"
        t = aa.secciones_readme(readme, ["December 1, 2026"])
        self.assertIn("Nuevo A.", t)
        self.assertNotIn("Viejo", t)
        self.assertEqual(aa.secciones_readme(readme, ["Enero 1, 2000"]), "")


class SSE(unittest.TestCase):
    def flujo(self, *eventos):
        lineas = []
        for ev in eventos:
            lineas += [f"event: {ev['type']}".encode(), f"data: {json.dumps(ev)}".encode(), b""]
        return lineas

    def test_texto_y_uso(self):
        datos = json.dumps({"ediciones": [], "resumen_pr": "r", "resumen_changelog": "c"})
        f = self.flujo(
            {"type": "message_start", "message": {"model": "claude-sonnet-5-5", "usage": {"input_tokens": 1200, "output_tokens": 1}}},
            {"type": "content_block_start", "index": 0, "content_block": {"type": "thinking", "thinking": ""}},
            {"type": "content_block_delta", "index": 0, "delta": {"type": "thinking_delta", "thinking": "…"}},
            {"type": "content_block_start", "index": 1, "content_block": {"type": "text", "text": ""}},
            {"type": "content_block_delta", "index": 1, "delta": {"type": "text_delta", "text": datos[:10]}},
            {"type": "content_block_delta", "index": 1, "delta": {"type": "text_delta", "text": datos[10:]}},
            {"type": "message_delta", "delta": {"stop_reason": "end_turn"}, "usage": {"output_tokens": 345}},
            {"type": "message_stop"},
        )
        texto, uso, stop, modelo = aa.parsear_sse(f)
        self.assertEqual(json.loads(texto)["resumen_pr"], "r")
        self.assertEqual(uso, {"entrada": 1200, "salida": 345})
        self.assertEqual((stop, modelo), ("end_turn", "claude-sonnet-5-5"))

    def test_error_en_flujo(self):
        f = self.flujo({"type": "error", "error": {"type": "overloaded_error", "message": "Overloaded"}})
        with self.assertRaises(aa.ErrorAPI):
            aa.parsear_sse(f)


class Registro(unittest.TestCase):
    def test_frontmatter(self):
        t = aa.actualizar_frontmatter(SKILL, "26cc435", "2026-12-14", subir_version=True)
        self.assertIn('algoritmo_commit: "26cc435"', t)
        self.assertIn('version: "1.2.0"', t)
        self.assertIn('release_date: "2026-12-14"', t)
        self.assertTrue(t.endswith("Cuerpo.\n"))
        t2 = aa.actualizar_frontmatter(SKILL, "26cc435")
        self.assertIn('version: "1.1.0"', t2)
        with self.assertRaises(aa.ErrorSalida):
            aa.actualizar_frontmatter("sin frontmatter", "26cc435")

    def test_insertar_entrada_arriba(self):
        cl = "# Registro de cambios\n\nLo más reciente arriba.\n\n## 2026-11-23 · Vieja\n- Agente: X\n"
        n = aa.insertar_entrada(cl, "## 2026-12-14 · Nueva\n- Agente: Y")
        self.assertLess(n.index("Nueva"), n.index("Vieja"))
        self.assertTrue(n.startswith("# Registro de cambios"))

    def test_entrada_de_estado_cumple_el_protocolo(self):
        for estado in aa.ESTADOS:
            res = {"fecha": "2026-12-14", "estado": estado, "commit_x": "26cc435747", "commit_guardado": "660cd7407c",
                   "cambios": 3, "costo_usd": 0.0, "run_id": "1", "rama": "algoritmo-api/26cc435747", "pr": "", "motivo": ""}
            e = aa.entrada_estado(res)
            self.assertRegex(e, r"^## 2026-12-14 · ")
            for campo in ("- Agente: ", "- Solicitud: ", "- Cambios: ", "- Archivos: ", "- Verificación: ", "- Pendiente: "):
                self.assertIn(campo, e)

    def test_combinar_changelog_sin_conflicto(self):
        base = "# Registro\n\n## 2026-11-23 · Vieja\n- Agente: X\n"
        rama = aa.insertar_entrada(base, "## 2026-12-14 · Cambio de la rama\n- Agente: R")
        main1 = aa.insertar_entrada(base, "## 2026-12-14 · Estado 1\n- Agente: S")
        main2 = aa.insertar_entrada(main1, "## 2026-12-21 · Estado 2\n- Agente: S")
        c = aa.combinar_changelog(main2, rama)
        self.assertEqual([e.splitlines()[0] for e in aa.entradas(c)],
                         ["## 2026-12-14 · Cambio de la rama", "## 2026-12-21 · Estado 2",
                          "## 2026-12-14 · Estado 1", "## 2026-11-23 · Vieja"])
        self.assertEqual(aa.combinar_changelog(main2, main1), main2)

    def test_mensaje_commit_con_actor(self):
        self.assertTrue(aa.mensaje_commit("T", "GitHub Actions (algoritmo-api)").rstrip().endswith(
            "IA-Actor: GitHub Actions (algoritmo-api)"))


if __name__ == "__main__":
    unittest.main()
