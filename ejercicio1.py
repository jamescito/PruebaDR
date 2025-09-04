import pandas as pd

df = pd.read_csv('/vehicles/vehicles.csv') 

print(" \nInformacion de las primera fila") 
print(df.head()) 
print("\nInformacion de las ultimas filas") 
print(df.tail()) 

print("\nInformacion sobre las columnas")
print(df.info()) 

print("\nEstadísticas generanles")
print(df.describe()) 