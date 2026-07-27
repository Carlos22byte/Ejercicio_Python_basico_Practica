# filtrar producto 
# Una tienda tiene registrados los siguientes precios:

precios = [
    15.50,
    120.00,
    45.25,
    300.99,
    89.99,
    12.75,
    250
]

# Mostrar únicamente los productos cuyo precio sea mayor a 100 dólares.
precio_mayor = filter(lambda precio:precio > 100, precios)
print(f"los precios mayores son los siguiente: {list(precio_mayor)}")