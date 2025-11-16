from coneccion_bd import obtener_conexion

def insertar(consultar, parametros=None):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute(consultar, parametros or ())
    conexion.commit()
    cursor.close()
    conexion.close()
    return "datos insertados correctamente"

def consulta (consulta, parametros=None):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    cursor.execute(consulta, parametros or ())
    resultados = cursor.fetchall()
    conexion.close()
    return resultados