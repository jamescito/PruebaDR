import sqlite3

conexion = sqlite3.connect('resource/vehicles.db')
cursor = conexion.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS vehicles ( 
id INTEGER PRIMARY KEY,
models TEXT,
year TEXT,
price REAL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS manufacturers (
id INTEGER PRIMARY KEY,
name TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS vehicle_manufacturer (  
vehicle_id INTEGER,
manufacturer_id INTEGER,
FOREIGN KEY (vehicle_id) REFERENCES vehicles(id),
FOREIGN KEY (manufacturer_id) REFERENCES manufacturers(id) 
)
''')
conexion.commit()
conexion.close()
def get_connection():
    return sqlite3.connect('vehicles.db')

print("Database and tables created successfully.")