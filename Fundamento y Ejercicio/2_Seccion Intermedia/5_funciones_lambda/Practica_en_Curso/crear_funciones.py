# # creando una funcion simple
# def saludar():
#     print("hoal carloss")

# # ejecutar el mismo codigo la variedad de veces
# # ejecuta la funcion simple
# saludar()

# crear una funcion que tenga parametros
def saludar(nombre, sexo):
    sexo = sexo.lower()
    if (sexo == "mujer"):
        adjetivo = "reina"
    elif (sexo == "nombre"):
        adjetivo = "titan"
    else: 
        adjetivo = "amor"
    
    print(f"hola {nombre}, mi {adjetivo} ¿como andas?")

saludar("camila", "mujer")


# crear una funcion para retornar valores
def crear_contraseña_random(num):
    chars =  "jaerqtqabcce" #caracteres aleatorios
    num_entero = str(num)
    num = int(num_entero[0]) # permite obtener el numero de indice
    c1 = num - 2
    c2 = num
    c3 = num - 5
    contraseña = f"{chars[c1]}{chars[c2]}{chars[c3]}{num*2}"
    print(contraseña)
    return contraseña #retornar valores porque permite guardar

# contraseña = crear_contraseña_random(2)
# password = f"tu nueva contraseña: {contraseña}"
# print(password)

# desempaquetando la funcion 
password,primer_numero = crear_contraseña_random(981)

# mostrando los resulados obtenidos y los 
# datos utilizados para obtenerlo
print(f"tu contraseña nueva es: {password}")
print(f"el numero utilizado para crearla fue: {primer_numero}")