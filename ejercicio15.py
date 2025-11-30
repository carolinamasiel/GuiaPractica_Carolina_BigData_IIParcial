import pandas as pd

ventas = pd.read_csv("ventas.csv")

# Resumen por producto
resumen_producto = ventas.groupby("Producto")["Total"].sum().reset_index()
resumen_producto.to_csv("resumen_por_producto.csv", index=False)
print("Archivo 'resumen_por_producto.csv' creado.")

# Resumen por cliente
resumen_cliente = ventas.groupby("Cliente")["Total"].sum().reset_index()
resumen_cliente.to_csv("resumen_por_cliente.csv", index=False)
print("Archivo 'resumen_por_cliente.csv' creado.")

# Exportar archivos por cada producto
def limpiar_nombre(nombre):
    no_validos = ['\\', '/', ':', '*', '?', '"', '<', '>', '|']
    nombre_limpio = str(nombre)
    for ch in no_validos:
        nombre_limpio = nombre_limpio.replace(ch, "")
    nombre_limpio = nombre_limpio.replace(" ", "_")
    return nombre_limpio

productos_unicos = ventas["Producto"].unique()

for prod in productos_unicos:
    df_prod = ventas[ventas["Producto"] == prod]
    nombre_archivo = "ventas_producto_" + limpiar_nombre(prod) + ".csv"
    df_prod.to_csv(nombre_archivo, index=False)
    print("Archivo creado para producto:", prod, "->", nombre_archivo)
