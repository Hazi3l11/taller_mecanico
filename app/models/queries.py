from app.db.database import get_connection

def insertar_cliente(nombre, telefono, vehiculo):
    conn = get_connection()
    cursor = conn.cursor()

    query = "INSERT INTO clientes (nombre, telefono, vehiculo) VALUES (%s, %s, %s)"
    values = (nombre, telefono, vehiculo)

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()


def obtener_clientes():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM clientes")
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data