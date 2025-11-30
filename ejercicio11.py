import pandas as pd

tam_chunk = 1000

lista_resultados = []

for chunk in pd.read_csv("ventas.csv", chunksize=tam_chunk):
    agrupado = chunk.groupby("Producto")["Total"].sum()
    lista_resultados.append(agrupado)

if len(lista_resultados) > 0:
    combinados = pd.concat(lista_resultados)
    resultado_final = combinados.groupby(level=0).sum()
    print("Total por producto (modo distribuido):")
    print(resultado_final.head())
else:
    print("No se encontraron registros.")
