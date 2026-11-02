# Questão 3 — Sistema de votação
# Uma votação foi realizada para escolher a melhor linguagem de programação. Os votos estão armazenados
# em votos.json.
# [
#  {"eleitor": "João", "voto": "Python"},
#  {"eleitor": "Maria", "voto": "Java"},
#  {"eleitor": "Pedro", "voto": "Python"},
#  {"eleitor": "Ana", "voto": "JavaScript"},
#  {"eleitor": "Lucas", "voto": "Python"}
# ]
# 1. Contar quantos votos cada linguagem recebeu.
# 2. Calcular o percentual de votos de cada linguagem.
# 3. Identificar a linguagem vencedora ou informar se houve empate.
# 4. Verificar se existem eleitores duplicados e considerar somente o primeiro voto de cada eleitor.
# 5. Gerar um arquivo apuracao.json com os resultados.

import json

with open('votos.json', 'r', encoding='utf-8') as archive:
    data = json.load(archive)

votes = {}
voters = []
valid_votes = []

for item in data:
    if item["eleitor"] not in voters:
        voters.append(item["eleitor"])
        valid_votes.append(item)

for item in valid_votes:
    language = item["voto"]

    if language not in votes:
        votes[language] = 0

    votes[language] += 1

total_votes = len(valid_votes)

print("Resultado da votação:")
print("-" * 40)

for language, quantity in votes.items():
    percentage = (quantity / total_votes) * 100
    print(f"{language}: {quantity} votos ({percentage:.2f}%)")

print("-" * 40)

highest_votes = max(votes.values())
winners = []

for language, quantity in votes.items():
    if quantity == highest_votes:
        winners.append(language)

if len(winners) == 1:
    print(f"Linguagem vencedora: {winners[0]}")
else:
    print(f"Empate entre: {', '.join(winners)}")

if len(data) != len(valid_votes):
    print(f"Votos duplicados ignorados: {len(data) - len(valid_votes)}")

results = {
    "total_votos": total_votes,
    "votos_por_linguagem": votes,
    "percentuais": {},
    "vencedores": winners,
    "votos_duplicados": len(data) - len(valid_votes)
}

for language, quantity in votes.items():
    results["percentuais"][language] = round((quantity / total_votes) * 100, 2)

with open('apuracao.json', 'w', encoding='utf-8') as archive:
    json.dump(results, archive, indent=4, ensure_ascii=False)
