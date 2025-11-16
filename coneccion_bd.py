import mysql.connector
from mysql.connector import Error

def obtener_conexion():
    try:
        conexion = mysql.connector.connect(
            host="Localhost",
            database="portafolio",
            user="root",
            password="658123oh"
        )
        if conexion.is_connected():
            print("Conexión extitosa con la base de datos")
            return conexion
        else:
            print("No se pudo establecer conexión")
            return None
    except Error as e:
        print(f"Error al conectar a la base de datos: {e}")
        return None