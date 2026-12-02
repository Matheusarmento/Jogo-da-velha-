"""Experimento do relatório: modo Humano x Computador.

O humano é simulado por jogadas aleatórias (semente fixa). A cada jogada do
computador, os dois algoritmos analisam o MESMO tabuleiro; a jogada executada
é a do Minimax (idêntica à do Alfa-Beta, o que é verificado).
"""
import csv
import os
import random
from collections import defaultdict

from .algoritmos import melhor_jogada
from .tabuleiro import jogadas, novo_tabuleiro, outro, resultado

NOMES = {"minimax": "Minimax", "alfabeta": "Poda alfa-beta"}


def _media(lista):
    return sum(lista) / len(lista)


def executar(n_partidas=300, semente=42, saida="resultados"):
    os.makedirs(saida, exist_ok=True)
    rnd = random.Random(semente)
    linhas = []   # (inicio, partida, livres, alg, valor, nos, tempo)
    desfechos = defaultdict(lambda: defaultdict(int))

    for inicio in ("computador", "humano"):
        for p in range(n_partidas):
            comp = "X" if inicio == "computador" else "O"
            t, vez = novo_tabuleiro(), "X"
            while resultado(t) is None:
                if vez == comp:
                    livres = len(jogadas(t))
                    res = {}
                    for alg in ("minimax", "alfabeta"):
                        res[alg] = melhor_jogada(t, comp, alg)
                        linhas.append((inicio, p, livres, alg,
                                       res[alg][1], res[alg][2], res[alg][3]))
                    assert res["minimax"][0] == res["alfabeta"][0]
                    assert res["minimax"][1] == res["alfabeta"][1]
                    m = res["minimax"][0]
                else:
                    m = rnd.choice(jogadas(t))
                t[m] = vez
                vez = outro(vez)
            r = resultado(t)
            desfechos[inicio]["empate" if r == "empate"
                              else ("computador" if r == comp else "humano")] += 1

    with open(f"{saida}/dados.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["inicio", "partida", "casas_livres", "algoritmo",
                    "valor", "nos", "tempo_s"])
        w.writerows(linhas)

    agg = defaultdict(lambda: defaultdict(list))
    tot = defaultdict(lambda: [0, 0.0])
    for ini, _, livres, alg, v, nos, tempo in linhas:
        agg[(alg, livres)]["nos"].append(nos)
        agg[(alg, livres)]["tempo"].append(tempo)
        tot[alg][0] += nos
        tot[alg][1] += tempo
    livres_vals = sorted({k[1] for k in agg}, reverse=True)

    print("\nResumo (média por jogada do computador)")
    print(f"{'livres':>6} | {'nós minimax':>12} | {'nós a-b':>10} | "
          f"{'ms minimax':>10} | {'ms a-b':>8}")
    for L in livres_vals:
        a, b = agg[("minimax", L)], agg[("alfabeta", L)]
        print(f"{L:>6} | {_media(a['nos']):>12.1f} | {_media(b['nos']):>10.1f} | "
              f"{_media(a['tempo'])*1000:>10.3f} | {_media(b['tempo'])*1000:>8.3f}")
    print(f"\nTotal de nós: minimax={tot['minimax'][0]}  alfabeta={tot['alfabeta'][0]}")
    print(f"Tempo total: minimax={tot['minimax'][1]:.3f}s  alfabeta={tot['alfabeta'][1]:.3f}s")
    print("Desfechos:", {k: dict(v) for k, v in desfechos.items()})

    _graficos(agg, tot, livres_vals, saida)


def _graficos(agg, tot, livres_vals, saida):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib não instalado (pip install matplotlib): gráficos não gerados.")
        return
    for chave, titulo, ylabel, esc in (
            ("nos", "Nós visitados por jogada do computador", "nós (escala log)", 1),
            ("tempo", "Tempo por jogada do computador", "milissegundos (escala log)", 1000)):
        plt.figure(figsize=(7, 4))
        for alg in ("minimax", "alfabeta"):
            plt.plot(livres_vals,
                     [_media(agg[(alg, L)][chave]) * esc for L in livres_vals],
                     marker="o", label=NOMES[alg])
        plt.yscale("log")
        plt.gca().invert_xaxis()
        plt.xlabel("Casas livres no tabuleiro (profundidade restante)")
        plt.ylabel(ylabel)
        plt.title(titulo)
        plt.grid(alpha=.3)
        plt.legend()
        plt.tight_layout()
        plt.savefig(f"{saida}/grafico_{chave}.png", dpi=150)
        plt.close()
    fig, ax = plt.subplots(1, 2, figsize=(8, 3.5))
    for i, (idx, tit) in enumerate(((0, "Total de nós visitados"), (1, "Tempo total (s)"))):
        ax[i].bar([NOMES[a] for a in ("minimax", "alfabeta")],
                  [tot[a][idx] for a in ("minimax", "alfabeta")],
                  color=["#d95f02", "#1b9e77"])
        ax[i].set_title(tit)
    plt.tight_layout()
    plt.savefig(f"{saida}/grafico_totais.png", dpi=150)
    plt.close()
    print(f"Arquivos gerados em ./{saida}/")