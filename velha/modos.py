"""Modos de jogo: Humano x Computador e Computador x Computador."""
from .algoritmos import melhor_jogada
from .tabuleiro import jogadas, mostrar, novo_tabuleiro, outro, resultado


def _ler_opcao(msg, validas):
    while True:
        r = input(msg).strip()
        if r in validas:
            return r
        print("Opção inválida.")


def _ler_algoritmo(rotulo="Computador"):
    r = _ler_opcao(f"Algoritmo do {rotulo} (1 = Minimax, 2 = Alfa-Beta): ", ("1", "2"))
    return "minimax" if r == "1" else "alfabeta"


def _fim(t, humano=None):
    r = resultado(t)
    if r == "empate":
        print("Empate!")
    elif humano is None:
        print(f"Vitória de {r}.")
    else:
        print("Você venceu!" if r == humano else "O computador venceu.")


def humano_x_computador():
    quem = _ler_opcao("Quem começa? (1 = Humano, 2 = Computador): ", ("1", "2"))
    alg = _ler_algoritmo()
    humano = "X" if quem == "1" else "O"
    comp = outro(humano)
    t, vez = novo_tabuleiro(), "X"  # X sempre começa
    print(f"\nVocê é '{humano}', o computador é '{comp}'. X começa.")
    mostrar(t)
    while resultado(t) is None:
        if vez == humano:
            while True:
                try:
                    m = int(input("Sua jogada (1-9): ")) - 1
                    if m in jogadas(t):
                        break
                except ValueError:
                    pass
                print("Jogada inválida.")
        else:
            m, v, nos, tempo = melhor_jogada(t, comp, alg)
            print(f"Computador ({alg}) joga {m+1} | valor={v:+d} | "
                  f"nós={nos} | tempo={tempo*1000:.3f} ms")
        t[m] = vez
        mostrar(t)
        vez = outro(vez)
    _fim(t, humano)


def computador_x_computador():
    quem = _ler_opcao("Quem começa? (1 = Computador 1 [X], 2 = Computador 2 [O]): ",
                      ("1", "2"))
    alg = {"X": _ler_algoritmo("Computador 1 (X)"),
           "O": _ler_algoritmo("Computador 2 (O)")}
    t, vez = novo_tabuleiro(), ("X" if quem == "1" else "O")
    mostrar(t)
    while resultado(t) is None:
        m, v, nos, tempo = melhor_jogada(t, vez, alg[vez])
        print(f"{vez} ({alg[vez]}) joga {m+1} | valor={v:+d} | "
              f"nós={nos} | tempo={tempo*1000:.3f} ms")
        t[m] = vez
        mostrar(t)
        vez = outro(vez)
    _fim(t)