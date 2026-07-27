# contexto
# la empresa TechSolutions necesita un programa para registrar equipos informaticos que 
# ingresa al departamento de soporte tecnico
# Nombre del responsable
# Departamento
# Nombre del equipo
# Marca
# Precio
# Estado del equipo

# 1. guarda datos usando un diccionario
equipo = {
    "responsable" : " carlos",
    "departamento" : "Piso 1 Coordinacion", 
    "equipo": "sistema",
    "marca": "hp",
    "precio": 4000,
    "estado": "bueno"    
}

# 2, aplicar metodos de cadena
responsable = "carlos"
print(f"muestra el nombre del responsabel es: {responsable.capitalize()}")

departamento = "Piso 1 Coordinacion"
print(f"muestra el departamento: {departamento.upper()}")

marca = "hp"
print(f"muestra la marca: {marca.upper()}")

# 3. validad estado
estado = input("validad los estado: ")

if estado == "nuevo" or estado == "usado" or estado == "reparacion":
    print("estado valido")
else:
    print("estado no valido")

# 4. validad los precio

precio = int(input("Ingrese precio del producto: "))
if precio >= 1000:
    print("Equipo de alta gama")
else:
    print("Equipo estandar")


# 5 crear una lista de accesarios
accesarios = []
accesarios.append("Mouse")
accesarios.append("Teclado")
accesarios.append("Monitor")
accesarios.append("USB")
print(f"Los accesorios ingresados: {accesarios}")

# 6. Eliminar un accesario
accesarios.pop(1)
print(f"El accesario eliminado es: {accesarios}")

# 7. Ordenar accesario
accesarios.sort()
print(f"los accesario ordenados son los siguiente: {accesarios}")

# 8 Mostrar el repote general
print("Responsable", equipo["responsable"])
print("Despartamento", equipo["departamento"])