import pandas as pd

data_frame = pd.read_csv("vendas.csv")

data_frame["Total"] = data_frame["Preço"] * data_frame["Quantidade"]

total_income = data_frame["Total"].sum()

income_by_product = (
  data_frame.groupby("Produto")["Total"]
  .sum()
  .reset_index(name="Valor")
)

data_frame.to_excel("vendas_resultado.xlsx", index=False)

print("VALOR GERAL")
print(f"R$ {total_income:.2f}")

print("\nVALOR POR PRODUTO")
print(income_by_product.to_string(index=False))