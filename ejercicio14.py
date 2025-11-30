import pandas as pd
import time

# --- Método normal ---
t1 = time.time()

ventas = pd.read_csv("ventas.csv")
total_normal = (ventas["Cantidad"] * ventas["PrecioUnitario"]).sum()

t2 = time.time()
tiempo_normal = t2 - t1

print("Total con método normal:", total_normal)
print("Tiempo método normal:", tiempo_normal, "segundos")

# --- Método con chunks ---
tam_chunk = 1000
t3 = time.time()

total_chunks = 0

for chunk in pd.read_csv("ventas.csv", chunksize=tam_chunk):
    subtotal = (chunk["Cantidad"] * chunk["PrecioUnitario"]).sum()
    total_chunks += subtotal

t4 = time.time()
tiempo_chunks = t4 - t3

print("\nTotal con método por chunks:", total_chunks)
print("Tiempo método por chunks:", tiempo_chunks, "segundos")
