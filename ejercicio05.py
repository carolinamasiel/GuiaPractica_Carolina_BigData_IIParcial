import pandas as pd

ventas = pd.read_csv("ventas.csv")

# Impuesto del 15% sobre el Total
ventas["Impuesto"] = ventas["Total"] * 0.15

# Total final = Total + Impuesto
ventas["Total_Final"] = ventas["Total"] + ventas["Impuesto"]

def clasificar_rango(valor):
    if valor < 100:
        return "Bajo"
    elif valor < 500:
        return "Medio"
    else:
        return "Alto"

ventas["Rango_Total"] = ventas["Total_Final"].apply(clasificar_rango)

print("Primeras filas con impuesto y rango:")
print(ventas[["Cliente", "Producto", "Total", "Impuesto", "Total_Final", "Rango_Total"]].head())
