import pandas as pd

ventas = pd.read_csv("ventas.csv")

valor_min = float(input("Ingresa el valor mínimo de Total para filtrar: "))

filtrado = ventas[ventas["Total"] >= valor_min]

# Ordenar de mayor a menor por Total
filtrado_ordenado = filtrado.sort_values(by="Total", ascending=False)

print("\nRegistros filtrados y ordenados:")
print(filtrado_ordenado.head())

print("\nCantidad de registros que cumplen el filtro:", len(filtrado_ordenado))
