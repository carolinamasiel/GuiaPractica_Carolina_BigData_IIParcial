import pandas as pd

# Cargar el archivo de ventas
ventas = pd.read_csv("ventas.csv")

print("Registros originales:", len(ventas))
print("\nValores nulos por columna:")
print(ventas.isnull().sum())

# Eliminar filas con cualquier valor nulo
ventas_sin_nulos = ventas.dropna()

# Eliminar filas duplicadas
ventas_limpias = ventas_sin_nulos.drop_duplicates()

print("\nRegistros después de limpiar nulos y duplicados:", len(ventas_limpias))

print("\nPrimeras filas después de la limpieza:")
print(ventas_limpias.head())
