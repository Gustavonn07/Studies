# Questão 5 — Ranking de jogadores
# Um jogo armazena o desempenho dos jogadores em jogadores.json.
# [
#  {"nome": "Lucas", "partidas": [100, 250, 180]},
#  {"nome": "Ana", "partidas": [300, 150, 200]},
#  {"nome": "Pedro", "partidas": [120, 110, 90]},
#  {"nome": "Julia", "partidas": [250, 280, 300]}
# ]
# 1. Calcular a pontuação total de cada jogador.
# 2. Calcular a média de pontos por partida.
# 3. Identificar o jogador com a maior pontuação total.
# 4. Ordenar os jogadores da maior para a menor pontuação, sem utilizar sort() ou sorted().
# 5. Gerar um arquivo ranking.json contendo a classificação, o nome, a pontuação total e a média de cada
# jogador.

import json
from utils import bubble_sort

with open('jogadores.json', 'r', encoding='utf-8') as archive:
    data = json.load(archive)

ranking = []

for item in data:
    total = 0

    for points in item["partidas"]:
        total += points

    average = total / len(item["partidas"])

    ranking.append({
        "nome": item["nome"],
        "pontuacao_total": total,
        "media": round(average, 2)
    })

new_ranking = bubble_sort(ranking, "pontuacao_total")

print("Ranking de jogadores:")
print("-" * 40)

for i in range(len(new_ranking)):
    print(f"{i + 1}º - {new_ranking[i]['nome']}")
    print(f"Pontuação: {new_ranking[i]['pontuacao_total']}")
    print(f"Média: {new_ranking[i]['media']}")
    print("-" * 40)

print(f"Maior pontuação: {new_ranking[0]['nome']}")

with open('ranking.json', 'w', encoding='utf-8') as archive:
    json.dump(new_ranking, archive, indent=4, ensure_ascii=False)
