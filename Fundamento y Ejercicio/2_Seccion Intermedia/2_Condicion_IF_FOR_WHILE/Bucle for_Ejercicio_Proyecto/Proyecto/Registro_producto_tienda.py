# pedir cuantos producto se van registrar

numero_producto = int(input("Ingrese cuantos producto va ingresar: "))
productos = []
total_general = 0
for i in range(numero_producto):
    nombre = input(f"Ingrese el nombre del producto: {i+1}")
    precio_unitario = int(input("Ingrese el precio unitario: "))
    cantidad = int(input("Ingrese la cantidad del producto: "))
    
    total = precio_unitario * cantidad
    total_general += total
    


    # guardar o agragar valores
    producto = {
        "nombre":nombre, 
        "precio_unitario" : precio_unitario,
        "cantidad" : cantidad,
        "total": total
    }

    # agregar 
    productos.append(producto)

    

# mostrar
print(producto)
print(total)
