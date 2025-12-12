import pandas as pd

df_excel = pd.read_excel("vendas_ecommerce.xlsx") #pip install openpyxl, para abri o excel

# Total de vendas
print("Valor total de vendas:", df_excel["TotalValue"].sum())

# Média de valor por pedido
print("\nMédia de valor por pedido:", df_excel["TotalValue"].mean())

# Vendas por categoria
print("\nVendas por categoria:")
print(df_excel.groupby("Category")["TotalValue"].sum())

# Vendas por região
print("\nVendas por região:")
print(df_excel.groupby("Region")["TotalValue"].sum())

# Produto mais vendido em quantidade
print("\nProduto mais vendido (quantidade):")
print(df_excel.groupby("Product")["Quantity"].sum().sort_values(ascending=False).head(1))
