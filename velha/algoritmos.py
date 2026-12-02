"""Minimax e Poda Alfa-Beta.

Avaliação de nó terminal, do ponto de vista do jogador 'eu' (o computador):
    +1 vitória, -1 derrota, 0 empate.
"""
import time

from .tabuleiro import VAZIO, jogadas, outro, vencedor


def minimax(t, vez, eu, cont):
    """Valor do tabuleiro para 'eu'. cont[0] acumula os nós visitados."""
    cont[0] += 1
    w = vencedor(t)
    if w == eu:
        return 1
    if w is not None:
        return -1
    livres = jogadas(t)
    if not livres:
        return 0
    if vez == eu:  # MAX
        melhor = -2
        for m in livres:
            t[m] = vez
            melhor = max(melhor, minimax(t, outro(vez), eu, cont))
            t[m] = VAZIO
        return melhor
    melhor = 2  # MIN
    for m in livres:
        t[m] = vez
        melhor = min(melhor, minimax(t, outro(vez), eu, cont))
        t[m] = VAZIO
    return melhor


def alfabeta(t, vez, eu, alfa, beta, cont):
    """Igual ao Minimax, com poda alfa-beta."""
    cont[0] += 1
    w = vencedor(t)
    if w == eu:
        return 1
    if w is not None:
        return -1
    livres = jogadas(t)
    if not livres:
        return 0
    if vez == eu:  # MAX
        v = -2
        for m in livres:
            t[m] = vez
            v = max(v, alfabeta(t, outro(vez), eu, alfa, beta, cont))
            t[m] = VAZIO
            alfa = max(alfa, v)
            if alfa >= beta:  # poda
                break
        return v
    v = 2  # MIN
    for m in livres:
        t[m] = vez
        v = min(v, alfabeta(t, outro(vez), eu, alfa, beta, cont))
        t[m] = VAZIO
        beta = min(beta, v)
        if alfa >= beta:  # poda
            break
    return v


def melhor_jogada(t, eu, algoritmo):
    """Escolhe a jogada de 'eu'.

    algoritmo: 'minimax' ou 'alfabeta'.
    Retorna (jogada, valor, nós_visitados, tempo_em_segundos).
    Desempate: a primeira jogada com o melhor valor.
    """
    cont = [0]
    t = list(t)
    melhor_m, melhor_v = None, -2
    alfa, beta = -2, 2
    ini = time.perf_counter()
    for m in jogadas(t):
        t[m] = eu
        if algoritmo == "minimax":
            v = minimax(t, outro(eu), eu, cont)
        else:
            v = alfabeta(t, outro(eu), eu, alfa, beta, cont)
            alfa = max(alfa, v)
        t[m] = VAZIO
        if v > melhor_v:
            melhor_v, melhor_m = v, m
    return melhor_m, melhor_v, cont[0], time.perf_counter() - ini