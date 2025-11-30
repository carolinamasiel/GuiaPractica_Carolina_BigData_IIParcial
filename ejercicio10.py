import pandas as pd

tam_chunk = 1000

total_global = 0

for chunk in pd.read_csv("ventas.csv", chunksize=tam_chunk):
    chunk["Subtotal"] = chunk["Cantidad"] * chunk["PrecioUnitario"]
    total_chunk = chunk["Subtotal"].sum()
    total_global += total_chunk

print("Total global (suma de Subtotal en todos los chunks):", total_global)
