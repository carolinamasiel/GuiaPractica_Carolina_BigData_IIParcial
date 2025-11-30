import pandas as pd

ventas = pd.read_csv("ventas.csv")

min_total = float(input("Ingresa el Total mínimo: "))
max_total = float(input("Ingresa el Total máximo: "))
producto_especifico = input("Ingresa el nombre EXACTO del producto: ")
texto_clientes = input("Ingresa los nombres de clientes separados por coma: ")

lista_clientes = [c.strip() for c in texto_clientes.split(",")]

mascara_total = (ventas["Total"] >= min_total) & (ventas["Total"] <= max_total)
mascara_producto = ventas["Producto"] == producto_especifico
mascara_clientes = ventas["Cliente"].isin(lista_clientes)

filtrado = ventas[mascara_total & mascara_producto & mascara_clientes]

print("\nRegistros filtrados:")
print(filtrado.head())

print("\nCantidad de registros filtrados:", len(filtrado))
