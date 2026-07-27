# Sistema Inventario
# Una tienda vende Producto
# crear un menu
# ========== TIENDA =========

# 1. Agregar producto
# 2. Mostrar productos
# 3. Buscar producto
# 4. Eliminar producto
# 5. Salir
# Cada producto tendrá:

# Nombre
# Precio
# Cantidad

# Guardar los productos así:
# [
#     {
#         "nombre":"Mouse",
#         "precio":25,
#         "cantidad":10
#     }
# ]
# Buscar
# El usuario escribe el nombre.
# Si existe

# Mostrar
# Nombre:
# Precio:
# Cantidad:
# Eliminar

# Si existe
# Eliminarlo.

# Si no
# Mostrar
# Producto no encontrado.


# crear una lista donde se guarda los datos ingresados a sistema
productos = []

while True:
    print(f"\n----------TIENDA--------")
    print("1. Agregar producto ")
    print("2. Mostrar producto ")
    print("3. Buscar producto ")
    print("4. Eliminar producto")
    print("5. Salir")

    opciones = input("Ingrese una opcion: ")

    if opciones == "1":
        print("------Agregar producto-----")
        nombre = input("Agrega un producto: ")
        precio = float(input("Ingresa el precio del producto: "))
        cantidad = int(input("Ingrese la cantidad del producto: "))

        # crear una lista para poder agrupar en un diccionario
        producto = {
            "nombre": nombre,
            "precio": precio,
            "cantidad":cantidad
        }
        

        # con append permite para agregar en nuestra listas
        productos.append(producto)

    elif opciones == "2":
        # mostrar empleado
        for i in productos:
            print(f"Aqui se muestra el producto: {i['nombre']} precio, {i['precio']} y su cantidad: {i['cantidad']} realizado: ")

    elif opciones == "3":
        print("------ BUSCANDO PRODUCTO -----")
        bus_producto = input("Ingrese el nombre del producto: ")
        
        for producto in productos:   
            # python toma el valor ["nombre"] que es su clave
            if producto ["nombre"]== bus_producto :
                print(f"Producto Encontrado: ",producto)
    
    elif opciones == "4":
        print(f"------ Eliminar Producto -------")
        nombre_clea = input("Ingrese el producto a Eliminar: ")
        encontrado = True
        for producto in productos: #recorre toda la lista
            if producto["nombre"] == nombre_clea: # permite comprar el nombre
                productos.remove(producto)
                print("Producto Eliminado: ",producto)
                
                if encontrado == False:
                    print("No encontrado")
                break
        

    elif opciones == "5":
        print("Saliendo del programa")
        break


# cuando no tiene un valor clave en la cual queremos compara
# Va a dar False porque estoy comparando un diccionario completo con un texto (string).
#  X -> (if producto== bus_producto:) CORRECTO -> (if producto["nombre" == bus_producto])
# Para comparar correctamente, primero debo obtener el valor de una clave del diccionario.