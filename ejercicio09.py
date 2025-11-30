import pandas as pd

tam_chunk = 1000  

total_registros = 0

for chunk in pd.read_csv("ventas.csv", chunksize=tam_chunk):
    total_registros += len(chunk)

print("Total de registros procesados por chunks:", total_registros)
