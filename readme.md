# Jogo da Velha: Minimax e Poda Alfa-Beta

Modos: Humano x Computador e Computador x Computador. O programa pergunta
quem começa e qual algoritmo o computador usa.

## Estrutura
```
main.py               ponto de entrada (menu e --benchmark)
velha/tabuleiro.py    regras e utilitários do tabuleiro
velha/algoritmos.py   Minimax e Poda Alfa-Beta (+1 vitória, -1 derrota, 0 empate)
velha/modos.py        modos de jogo interativos
velha/benchmark.py    experimento e gráficos do relatório
resultados/           dados.csv e gráficos gerados
```

## Como executar
```
python -m venv .venv
.venv\Scripts\activate        # Windows  (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt
python main.py
python main.py --benchmark    # leva alguns minutos com 300 partidas
```
Requer Python 3.8+. O matplotlib só é necessário para os gráficos.

No VS Code: abra a pasta, escolha o interpretador (Ctrl+Shift+P > Python:
Select Interpreter) e use F5 com as configurações de `.vscode/launch.json`.