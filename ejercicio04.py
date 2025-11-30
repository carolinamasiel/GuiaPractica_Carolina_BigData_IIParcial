import pandas as pd

ventas = pd.read_csv("ventas.csv")

columnas_numericas = ["Cantidad", "PrecioUnitario", "Total"]

print("Tipos de datos ANTES:")
print(ventas.dtypes)

for col in columnas_numericas:
    # Intentar convertir a número, lo que no se pueda se vuelve NaN
    ventas[col] = pd.to_numeric(ventas[col], errors="coerce")
    
    # Calcular el promedio
    promedio = ventas[col].mean()
    
    # Reemplazar NaN por el promedio
    ventas[col] = ventas[col].fillna(promedio)

print("\nTipos de datos DESPUÉS:")
print(ventas.dtypes)

print("\nPrimeras filas de las columnas numéricas ya corregidas:")
print(ventas[columnas_numericas].head())
