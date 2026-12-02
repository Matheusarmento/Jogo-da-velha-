"""Regras do jogo e utilitários do tabuleiro (lista de 9 posições)."""

LINHAS = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
          (0, 3, 6), (1, 4, 7), (2, 5, 8),
          (0, 4, 8), (2, 4, 6)]
VAZIO = " "


def novo_tabuleiro():
    return [VAZIO] * 9


def vencedor(t):
    """Retorna 'X', 'O' ou None."""
    for a, b, c in LINHAS:
        if t[a] != VAZIO and t[a] == t[b] == t[c]:
            return t[a]
    return None


def jogadas(t):
    """Índices (0-8) das casas livres."""
    return [i for i, c in enumerate(t) if c == VAZIO]


def outro(jogador):
    return "O" if jogador == "X" else "X"


def resultado(t):
    """'X', 'O', 'empate' ou None (jogo em andamento)."""
    w = vencedor(t)
    if w:
        return w
    return "empate" if not jogadas(t) else None


def mostrar(t):
    def c(i):
        return t[i] if t[i] != VAZIO else str(i + 1)
    print()
    for r in range(3):
        print(f" {c(3*r)} | {c(3*r+1)} | {c(3*r+2)}")
        if r < 2:
            print("---+---+---")
    print()