# Questão 2 — Controle de estoque
# Uma loja mantém os produtos cadastrados em um arquivo estoque.json.
# [
#  {"produto": "Mouse", "preco": 50.0, "quantidade": 10},
#  {"produto": "Teclado", "preco": 120.0, "quantidade": 3},
#  {"produto": "Monitor", "preco": 900.0, "quantidade": 2}
# ]
# 1. Calcular o valor total do estoque.
# 2. Identificar os produtos com menos de 5 unidades.
# 3. Permitir ao usuário pesquisar um produto pelo nome.
# 4. Permitir registrar uma venda, atualizando a quantidade disponível.
# 5. Salvar o estoque atualizado em JSON, impedindo vendas com quantidade insuficiente.

import json

with open('estoque.json', 'r', encoding='utf-8') as archive:
    data = json.load(archive)

total_value = 0
productsAlmostOutOfStock = []

for item in data:
    if item["quantidade"] < 5:
        productsAlmostOutOfStock.append(item)

    total_value += item["preco"] * item["quantidade"]

print(f"Valor total do estoque: R$ {total_value:.2f}")
print("")
print("Produtos com menos de 5 unidades:")

for item in productsAlmostOutOfStock:
    print(item["produto"])

print("-" * 40)

product_name = input("Pesquisar produto: ")

for item in data:
    if item["produto"].lower() == product_name.lower():
        print(f"Produto: {item['produto']}")
        print(f"Preço: R$ {item['preco']:.2f}")
        print(f"Quantidade: {item['quantidade']}")
        break
else:
    print("Produto não encontrado.")

print("-" * 40)

isSelling = input("Deseja cadastrar uma venda? (sim / nao) ")

if isSelling == "sim":
  product_name = input("Produto para venda: ")
  quantity = int(input("Quantidade vendida: "))

  for item in data:
      if item["produto"].lower() == product_name.lower():
          if item["quantidade"] >= quantity and quantity > 0:
              item["quantidade"] -= quantity
              print("Venda realizada com sucesso!")
          else:
              print("Quantidade insuficiente ou inválida.")
          break
  else:
      print("Produto não encontrado.")

  with open('estoque.json', 'w', encoding='utf-8') as archive:
      json.dump(data, archive, indent=4, ensure_ascii=False)

else:
  print("Volte sempre!")

