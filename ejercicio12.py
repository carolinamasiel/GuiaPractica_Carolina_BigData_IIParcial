import pandas as pd

tam_chunk = 1000
lista_chunks = []

for chunk in pd.read_csv("ventas.csv", chunksize=tam_chunk):
    lista_chunks.append(chunk)

if len(lista_chunks) > 0:
    df_unido = pd.concat(lista_chunks, ignore_index=True)
    print("DataFrame unificado:")
    print(df_unido.head())
    print("\nForma del DataFrame:", df_unido.shape)
else:
    print("No se cargaron chunks.")
