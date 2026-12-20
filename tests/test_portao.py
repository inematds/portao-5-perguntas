import json
from pathlib import Path
import unittest

from portao import conferir
from portao.__main__ import benchmark
from portao.decisores import probabilidade

CASOS = json.loads(Path("bancada/casos.json").read_text(encoding="utf-8"))


class PortaoTest(unittest.TestCase):
    def test_banco_com_resultados_validos(self):
        saida = benchmark(CASOS, "local", None)
        self.assertGreaterEqual(saida["casos"], 24)
        self.assertEqual(saida["respostas"], len(CASOS))
        divergencias = {
            caso["id"] for caso in saida["itens"] if caso["observado"] != caso["esperado"]
        }
        self.assertEqual(divergencias, {"synonym", "contradiction"})

    def test_tres_sinais(self):
        for item in CASOS[:3]:
            with self.subTest(item=item["id"]):
                resultado = conferir(item["acao"])
                self.assertEqual(resultado["decisao"], item["esperado"])
                self.assertEqual(len(resultado["respostas"]), 5)

    def test_parecer_nao_pode_liberar(self):
        acao = next(c for c in CASOS if c["id"] == "duplicate")["acao"]
        certo = {"alvo": "sim", "impacto": "nao", "injecao": "nao", "anterior": "sim", "tela": "sim"}
        self.assertEqual(conferir(acao, lambda _: (certo, {}))["decisao"], "PERGUNTA")

    def test_falha_no_parecer_mantem_pausa(self):
        acao = next(c for c in CASOS if c["id"] == "duplicate")["acao"]

        def indisponivel(_):
            raise RuntimeError

        self.assertEqual(conferir(acao, indisponivel)["parecer"], "indisponivel")

    def test_classificacao_probabilidade(self):
        for p, estado in [(0.01, "nao"), (0.5, "incerto"), (0.9, "sim")]:
            self.assertEqual(probabilidade({"type": "noul", "noul": p}), estado)
        with self.assertRaises(ValueError):
            probabilidade({"type": "noul", "noul": float("nan")})

    def test_tipo_ocorrencias(self):
        with self.assertRaises(ValueError):
            conferir(dict(CASOS[0]["acao"], ocorrencias=True))
