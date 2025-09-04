
import pandas as pd


df = pd.read_csv('/vehicles/vehicles.csv') 

# A) agregar columna short_description
df['short_description']=df['id'].astype(str) + ' - ' + df['manufacturer'] + ' ' + df['model'] 
print('A) agregamos la columna short_description')
print(df.head())

# B) cambiar filas con valores nulos a "unknown"
df = df.fillna("unknown")
print('B) Cmbiamos los valores nulos a "unknown"')
print(df.head())

# C) eliminar columnas url y region_url
df= df.drop(columns=['url', 'region_url'])
print('C) Eliminamos las columnas url y region_url')
print(df.head())


# D) formatear columna posting_date a formato mm/dd/yyyy, HH:MM:SS
df['posting_date'] = pd.to_datetime(df['posting_date'], errors='coerce').apply(lambda x: x.strftime('%m/%d/%Y, %H:%M:%S') if pd.notnull(x) else 'unknown')
print('D) Formateamos la columna posting_date a formato mm/dd/yyyy, HH:MM:SS')
print(df.tail())

# E) Número mínimo de columnas no nulas requeridas (50%)
umbral = df.shape[1] * 0.5  

# Identificar filas con menos del 50% de datos
filas_incompletas = df[df.notnull().sum(axis=1) < umbral]

# Reportar eliminados (id y name si existe)
if 'name' in df.columns:
    reporte = filas_incompletas[['id', 'name']]
else:
    reporte = filas_incompletas[['id']]

print("Registros eliminados por falta de datos (<50% de campos):")
print(reporte)

# Eliminar del DataFrame
df = df.drop(filas_incompletas.index)
print(df.head())

#Crear nueva columna con el color en hex
#Limpiar nombres de columnas
df.columns = df.columns.str.strip()

# F) Verificar que exista la columna 'colors'
if 'paint_color' in df.columns:
    
    # Limpiar la columna
    df['colors_clean'] = df['paint_color'].astype(str).str.lower().str.strip()

    # Diccionario de colores comunes a hex
    color_map = {
        "black": "#000000",
        "white": "#FFFFFF",
        "red": "#FF0000",
        "blue": "#0000FF",
        "green": "#008000",
        "yellow": "#FFFF00",
        "gray": "#808080",
        "silver": "#C0C0C0",
        "orange": "#FFA500",
        "brown": "#A52A2A",
        "gold": "#FFD700",
        "purple": "#800080",
        "pink": "#FFC0CB",
        "beige": "#F5F5DC",
        "unknown": "#808080"
    }

    def to_hex(color_name):
        color_name = str(color_name).lower().strip()
        if color_name in color_map:
            return color_map[color_name]
        else:
            # Hash consistente + asegurar que nunca sea cero
            h = (abs(hash(color_name)) % 0xFFFFFF) + 1
            return f"#{h:06X}"

    df['hex_color'] = df['colors_clean'].apply(to_hex)

else:
    print("No se encontró la columna 'colors'.")

print(df.hex_color.head())


