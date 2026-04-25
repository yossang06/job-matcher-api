import sqlite3

def iniciar_bd():
    conexion = sqlite3.connect("datos.db")
    cursor = conexion.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS resultados (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        puntaje REAL
    )
    """)

    conexion.commit()
    conexion.close()

def guardar_resultado(puntaje):
    conexion = sqlite3.connect("datos.db")
    cursor = conexion.cursor()

    cursor.execute("INSERT INTO resultados (puntaje) VALUES (?)", (puntaje,))
    
    conexion.commit()
    conexion.close()