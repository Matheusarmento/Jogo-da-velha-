#!/usr/bin/env python3
"""Jogo da Velha com Minimax e Poda Alfa-Beta.

Uso:
    python main.py                    # menu interativo
    python main.py --benchmark        # experimento do relatório
    python main.py --benchmark --partidas 50
"""
import argparse

from velha.benchmark import executar
from velha.modos import computador_x_computador, humano_x_computador


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--benchmark", action="store_true",
                    help="roda o experimento e gera dados/gráficos em ./resultados")
    ap.add_argument("--partidas", type=int, default=300,
                    help="partidas por cenário no benchmark (padrão: 300)")
    args = ap.parse_args()

    if args.benchmark:
        executar(args.partidas)
        return

    print("=== Jogo da Velha: Minimax e Poda Alfa-Beta ===")
    print("1) Humano x Computador")
    print("2) Computador x Computador")
    print("3) Benchmark (relatório)")
    op = input("Modo: ").strip()
    if op == "1":
        humano_x_computador()
    elif op == "2":
        computador_x_computador()
    elif op == "3":
        executar()
    else:
        print("Opção inválida.")


if __name__ == "__main__":
    main()