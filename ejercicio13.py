import pandas as pd

ventas = pd.read_csv("ventas.csv")

agrupado = ventas.groupby(["Cliente", "Producto"])["Total"].sum().reset_index()

print("Primeros registros agrupados por Cliente y Producto:")
print(agrupado.head())
