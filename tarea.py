import mysql.connector

# 1. Configurar la conexión
conexion = mysql.connector.connect(
    host="LA_IP_DE_TU_SERVIDOR_HOSTGATOR",
    user="TU_USUARIO_DE_BD",
    password="TU_CONTRASEÑA",
    database="TU_NOMBRE_DE_BD"
)

cursor = conexion.cursor()

# 2. CREATE (Insertar un producto nuevo)
sql_insert = "INSERT INTO productos (nombre, cantidad, precio) VALUES (%s, %s, %s)"
valores = ("Manzanas", 50, 15.50)

cursor.execute(sql_insert, valores)
conexion.commit()

print("¡Producto guardado exitosamente!\n")

# 3. READ (Leer el inventario)
sql_select = "SELECT * FROM productos"
cursor.execute(sql_select)
resultados = cursor.fetchall()

print("--- INVENTARIO ACTUAL ---")
for producto in resultados:
    print(f"ID: {producto[0]} | {producto[1]} | Cantidad: {producto[2]} | Precio: ${producto[3]}")

# 4. Cerrar conexión
cursor.close()
conexion.close()