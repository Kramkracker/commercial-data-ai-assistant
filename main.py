
import pandas as pd

# Carregar dados comerciais
df = pd.read_csv("data/vendas.csv", parse_dates=["data"])

# Verificar a estrutura dos dados
print("PRIMEIRAS LINHAS")
print(df.head())

print("\nTIPOS DE DADOS")
print(df.dtypes)

# Calcular indicadores
total = df["valor"].sum()
media = df["valor"].mean()

print("\nINDICADORES COMERCIAIS")
print(f"Total de vendas: R$ {total:,.2f}")
print(f"Venda média: R$ {media:,.2f}")

# Agrupar vendas por região
vendas_regiao = (
    df.groupby("regiao")["valor"]
    .sum()
    .sort_values(ascending=False)
)

print("\nVENDAS POR REGIÃO")
print(vendas_regiao)
