import pandas as pd

ventas = pd.read_csv("ventas.csv")

# Descuento del 10% sobre el Total
ventas["Descuento"] = ventas["Total"] * 0.10
ventas["Total_con_descuento"] = ventas["Total"] - ventas["Descuento"]

print("Primeras filas con descuento:")
print(ventas[["Cliente", "Producto", "Total", "Descuento", "Total_con_descuento"]].head())
