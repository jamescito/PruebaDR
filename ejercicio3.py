import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
df = pd.read_csv('/vehicles/vehicles.csv')

# a) Tabla resumen de vehículos por año, región y concesionaria
# Convertir a datetime con UTC y forzar errores a NaT
df['posting_date'] = pd.to_datetime(df['posting_date'], errors='coerce', utc=True)

# Crear columna 'year' con el año o 'unknown' si es NaT
df['year'] = df['posting_date'].apply(lambda x: x.year if pd.notnull(x) else 'unknown')


# Agrupar por año, región y concesionaria
tabla_resumen = df.groupby(['year', 'region', 'manufacturer']).size().reset_index(name='vehicle_count')
print(" \nTabla resumen de vehículos por año, región y concesionaria:\n")
print(tabla_resumen.head(20))

##############################################################################
# B) canridad de modelos diferentes
#Contar los modelos diferentes

num_modelos = df['model'].nunique(dropna=True)
print(f"\n Cantidad de modelos de vehículos diferentes:\n {num_modelos}")

##################################################################################

# c) modelo más común
model_counts = df['model'].value_counts()
print("\n Modelos más comunes: \n")
print(model_counts.head())

###############################################################################

# d) Precio promedio por año y modelo
#price sea numérica
df['price'] = pd.to_numeric(df['price'], errors='coerce')

# Agrupar por año y modelo, y calcular el promedio
precio_promedio = df.groupby(['year', 'model'])['price'].mean().reset_index()

print("\nPrecio promedio por año y modelo:\n")
print(precio_promedio)

#########################################################################

# e) Top 10 modelos más caros por concesionaria
df['price'] = pd.to_numeric(df['price'], errors='coerce')

# Agrupar por concesionaria (manufacturer) y modelo, y obtener el precio promedio
precio_por_modelo = df.groupby(['manufacturer', 'model'])['price'].mean().reset_index()

# Ordenar de mayor a menor precio
precio_por_modelo_ordenado = precio_por_modelo.sort_values(by='price', ascending=False)

# Tomar los 10 más caros
top_10_modelos_caros = precio_por_modelo_ordenado.head(10)

# Mostrar en consola
print("\nTop 10 modelos más caros:\n")
print(top_10_modelos_caros)

##############################################################

# f) Top 5 modelos más baratos por región
df['price'] = pd.to_numeric(df['price'], errors='coerce')

# Agrupar por región y modelo, calculando el precio promedio
precio_por_modelo_region = df.groupby(['region', 'model'])['price'].mean().reset_index()

# Función para obtener los 5 modelos más baratos por región
def top_5_baratos_por_region(group):
    return group.nsmallest(5, 'price')

# Aplicar la función a cada región
top_5_baratos = precio_por_modelo_region.groupby('region', group_keys=False).apply(top_5_baratos_por_region)

# Mostrar el resultado
print("\nTop 5 modelos más baratos por región:\n")
print(top_5_baratos)

####################################################################

# g) Boxplot de precio normalizado (1-10) vs condición del vehículo
df['price'] = pd.to_numeric(df['price'], errors='coerce')

# Normalizar price al rango 1-10
min_price = df['price'].min()
max_price = df['price'].max()
df['price_norm'] = ((df['price'] - min_price) / (max_price - min_price)) * 9 + 1

# Boxplot precio normalizado vs condición
plt.figure(figsize=(10,6))
df.boxplot(column='price_norm', by='condition', grid=False, rot=45)
plt.title("Distribución del precio normalizado (1-10) por condición del vehículo")
plt.suptitle("")
plt.xlabel("Condición")
plt.ylabel("Precio Normalizado (1-10)")
plt.show()
