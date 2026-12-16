import json
import sys
import threading
import unittest
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from bioacustica.core import BANDAS_HZ, analisar, grafico_svg  # noqa: E402
from bioacustica.server import criar_servidor  # noqa: E402


class TestNucleo(unittest.TestCase):
    def test_demo_deterministica(self):
        self.assertEqual(analisar(), analisar())

    def test_rotulada_e_ficticia(self):
        r = analisar()
        self.assertTrue(r["simulacao_rotulada"])
        self.assertIn("SIMULAÇÃO ROTULADA", r["aviso"])
        self.assertTrue(all("fictíci" in e["especie"] for e in r["por_especie"]))

    def test_grade_dimensoes_e_faixa(self):
        r = analisar({"duracao_s": 30})
        self.assertEqual(len(r["grade"]), 30)
        self.assertTrue(all(len(l) == len(BANDAS_HZ) for l in r["grade"]))
        self.assertTrue(all(0 <= v <= 1 for l in r["grade"] for v in l))

    def test_contas_do_detector(self):
        s = analisar()["resumo"]
        self.assertEqual(s["acertos"] + s["falsos_alarmes"], s["deteccoes"])
        self.assertLessEqual(s["acertos"], s["plantados"])
        self.assertTrue(0 <= s["precisao"] <= 1 and 0 <= s["revocacao"] <= 1)

    def test_limiar_alto_detecta_menos(self):
        baixo = analisar({"limiar": 0.35})["resumo"]["deteccoes"]
        alto = analisar({"limiar": 0.95})["resumo"]["deteccoes"]
        self.assertGreater(baixo, alto)

    def test_chuva_sobe_banda_aguda(self):
        seca = analisar({"chuva": 0.0, "seed": 7})
        chuvosa = analisar({"chuva": 1.0, "seed": 7})
        media = lambda r: sum(l[-1] for l in r["grade"]) / len(r["grade"])  # noqa: E731
        self.assertGreater(media(chuvosa), media(seca))

    def test_seed_muda_a_mata(self):
        self.assertNotEqual(analisar({"seed": 1})["grade"],
                            analisar({"seed": 2})["grade"])

    def test_parametros_invalidos(self):
        for p in ({"duracao_s": 5}, {"limiar": 2}, {"chuva": -1}, {"vento": 9}):
            with self.assertRaises(ValueError):
                analisar(p)

    def test_grafico_deterministico(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("espectrograma simulado", grafico_svg())


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = criar_servidor(0)
        cls.porta = cls.servidor.server_address[1]
        cls.fio = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.fio.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def _get(self, rota):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{rota}") as r:
            return r.status, r.read().decode()

    def test_health(self):
        status, corpo = self._get("/api/health")
        dados = json.loads(corpo)
        self.assertEqual(status, 200)
        self.assertEqual(dados, {"ok": True, "agente": "ara966", "nome": "Bioacústica",
                                 "porta": 9660, "simulacao_rotulada": True})

    def test_demo_e_pagina(self):
        _, corpo = self._get("/api/demo")
        self.assertTrue(json.loads(corpo)["simulacao_rotulada"])
        _, pagina = self._get("/")
        self.assertIn("gravador de campo", pagina.lower())
        self.assertIn("Simulação rotulada", pagina)
        self.assertNotIn("http://", pagina.replace("http://127.0.0.1", ""))
        self.assertNotIn("https://", pagina)

    def test_post_analisar_e_erro(self):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/analisar",
            data=json.dumps({"limiar": 0.8}).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            self.assertEqual(json.loads(r.read())["params"]["limiar"], 0.8)
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/analisar",
            data=b'{"limiar": 5}', headers={"Content-Type": "application/json"})
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(req)
        self.assertEqual(ctx.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
