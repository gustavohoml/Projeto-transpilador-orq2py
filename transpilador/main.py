import argparse
import sys
from pathlib import Path

from .parser import analisar_codigo, ErroSemantico
from .generator import gerar_programa


def main():
    argumentos = argparse.ArgumentParser()

    argumentos.add_argument("entrada", type=Path)
    argumentos.add_argument("saida", type=Path)

    args = argumentos.parse_args()

    try:
        codigo = args.entrada.read_text(encoding="utf-8")

        ast = analisar_codigo(codigo)

        python_gerado = gerar_programa(ast)

        args.saida.parent.mkdir(parents=True, exist_ok=True)

        args.saida.write_text(
            python_gerado,
            encoding="utf-8"
        )

        print(f"Arquivo gerado: {args.saida}")

    except (SyntaxError, OSError, ErroSemantico) as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())