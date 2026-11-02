# Questão 4 — Análise de despesas pessoais
# Um usuário registra suas despesas mensais no arquivo despesas.json.
# [
#  {"descricao": "Supermercado", "categoria": "Alimentação", "valor": 350},
#  {"descricao": "Cinema", "categoria": "Lazer", "valor": 80},
#  {"descricao": "Internet", "categoria": "Serviços", "valor": 120},
#  {"descricao": "Restaurante", "categoria": "Alimentação", "valor": 150}
# ]
# 1. Calcular o total gasto no mês.
# 2. Agrupar e somar as despesas por categoria.
# 3. Identificar a categoria com maior gasto.
# 4. Solicitar ao usuário um limite mensal e informar se foi ultrapassado.
# 5. Gerar um arquivo resumo.json contendo o total, os gastos por categoria e a situação em relação ao limite.

import json

with open('despesas.json', 'r', encoding='utf-8') as archive:
    data = json.load(archive)

total_value = 0
categories = {}

for item in data:
    total_value += item["valor"]

    if item["categoria"] not in categories:
        categories[item["categoria"]] = 0

    categories[item["categoria"]] += item["valor"]

print(f"Total gasto no mês: R$ {total_value:.2f}")
print("-" * 40)

print("Gastos por categoria:")

for category, value in categories.items():
    print(f"{category}: R$ {value:.2f}")

highest_value = max(categories.values())
highest_category = []

for category, value in categories.items():
    if value == highest_value:
        highest_category.append(category)

print("-" * 40)

if len(highest_category) == 1:
    print(f"Categoria com maior gasto: {highest_category[0]}")
else:
    print(f"Empate entre categorias: {', '.join(highest_category)}")

monthly_limit = float(input("Informe seu limite mensal: R$ "))

if total_value > monthly_limit:
    situation = "Limite ultrapassado"
else:
    situation = "Dentro do limite"

print(f"Situação: {situation}")

results = {
    "total_gasto": total_value,
    "gastos_por_categoria": categories,
    "categoria_maior_gasto": highest_category,
    "limite_mensal": monthly_limit,
    "situacao": situation
}

with open('resumo.json', 'w', encoding='utf-8') as archive:
    json.dump(results, archive, indent=4, ensure_ascii=False)
