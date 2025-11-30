import pandas as pd

ventas = pd.read_csv("ventas.csv")

texto = input("Escribe parte del nombre del cliente: ")

mascara = ventas["Cliente"].astype(str).str.upper().str.contains(texto.upper())

resultado = ventas[mascara]

print("\nResultados encontrados:")
print(resultado.head())

print("\nTotal de coincidencias:", len(resultado))
