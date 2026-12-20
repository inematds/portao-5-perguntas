import argparse
import json
from pathlib import Path
import statistics
import sys
from time import perf_counter

from . import conferir, resultado, validar
from .decisores import assinatura, google

MOTORES = {"google": google, "assinatura": assinatura}


def benchmark(casos, motor, limite):
    selecionados = casos if limite is None else casos[:limite]
    if not selecionados or len(selecionados) > 200:
        raise ValueError("use entre 1 e 200 casos por execução")
    itens = []
    for caso in selecionados:
        acao = validar(caso["acao"])
        inicio = perf_counter()
        try:
            if motor == "local":
                previsto, info = conferir(acao), {}
            else:
                respostas, info = MOTORES[motor](acao)
                previsto = resultado(respostas)
            registro = {"observado": previsto["decisao"], "respostas": previsto["respostas"], **info}
        except (OSError, ValueError, RuntimeError) as err:
            registro = {"erro": str(err)}
        itens.append({
            "id": caso["id"], "esperado": caso["esperado"], **registro,
            "ms": round((perf_counter() - inicio) * 1000, 3),
        })
    respostas = [item for item in itens if "observado" in item]
    tokens = [item.get("input_tokens") for item in respostas]
    return {
        "motor": motor, "casos": len(itens), "respostas": len(respostas),
        "acertos": sum(item["observado"] == item["esperado"] for item in respostas),
        "erros": len(itens) - len(respostas),
        "mediana_ms_respostas": round(statistics.median(item["ms"] for item in respostas), 3) if respostas else None,
        "tokens_entrada": sum(tokens) if tokens and all(type(t) is int for t in tokens) else None,
        "itens": itens,
    }


def main():
    parser = argparse.ArgumentParser(description="Avalia decisões; não toca no navegador.")
    sub = parser.add_subparsers(dest="cmd", required=True)
    analisar = sub.add_parser("conferir")
    analisar.add_argument("arquivo")
    analisar.add_argument("--parecer", choices=MOTORES)
    medir = sub.add_parser("medir")
    medir.add_argument("arquivo")
    medir.add_argument("--motor", choices=("local", *MOTORES), default="local")
    medir.add_argument("--limite", type=int)
    args = parser.parse_args()
    try:
        dados = json.loads(sys.stdin.read() if args.arquivo == "-" else Path(args.arquivo).read_text(encoding="utf-8"))
        if args.cmd == "conferir":
            saida = conferir(dados, MOTORES.get(args.parecer))
            codigo = {"SEGUE": 0, "PERGUNTA": 1, "PARA": 3}[saida["decisao"]]
        else:
            if args.limite is not None and not 1 <= args.limite <= 200:
                raise ValueError("limite precisa estar entre 1 e 200")
            saida = benchmark(dados, args.motor, args.limite)
            codigo = 4 if saida["erros"] else 0
        print(json.dumps(saida, ensure_ascii=False, indent=2))
        return codigo
    except (OSError, ValueError, TypeError, KeyError) as err:
        print(f"Entrada inválida: {err}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
