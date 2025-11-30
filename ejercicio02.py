import pandas as pd

ventas = pd.read_csv("ventas.csv")

print("Clientes ANTES:")
print(ventas["Cliente"].head())

print("\nProductos ANTES:")
print(ventas["Producto"].head())

# Pasar a mayúsculas
ventas["Cliente_MAYUS"] = ventas["Cliente"].astype(str).str.upper()
ventas["Producto_MAYUS"] = ventas["Producto"].astype(str).str.upper()

# Formato título
ventas["Cliente_TITULO"] = ventas["Cliente"].astype(str).str.title()
ventas["Producto_TITULO"] = ventas["Producto"].astype(str).str.title()

print("\nClientes DESPUÉS (mayúsculas):")
print(ventas["Cliente_MAYUS"].head())

print("\nProductos DESPUÉS (título):")
print(ventas["Producto_TITULO"].head())
