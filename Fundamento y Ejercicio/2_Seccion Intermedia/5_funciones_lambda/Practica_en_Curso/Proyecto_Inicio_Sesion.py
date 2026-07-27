# Sistema de inicio de sesion
# Enunciado 
# una empresa desea crear un pequeño sistema de inicio de sesion
# 1. crear un usuario y una contraseña predefinidoss

# usuario = "carlos"
# contraseña = "Python123"
# contador = 0

# while True:
#     usuario1 = input("Ingrese su usuario: ")
#     contraseña1 = input("Ingrese su contraseña: ")
#     # contador = 0

#     if usuario1 == usuario and contraseña1 == contraseña:
#         print("la datos son correcto")
#         contador  += 1
#         break

#     if usuario1 == usuario and contraseña1 == contraseña:
#         print("puede ser correcto")
#         contador +=2
    
#     if usuario1 == usuario and contraseña1 == contraseña:
#         print("ingresador al correctamente")
#         contador +=3
#     else:
#         print("bloque de sistema")
#         break
    

# print("Bienvenido al Sistema")


# como lo muestra en la IA
usuario = "carlos"
contraseña = "Python123"
contador = 0

# Mientras los intentos sean menores que 3, seguira preguntando
while contador < 3:
    usuario1 = input("Ingrese su usuario: ")
    contraseña1 = input("Ingrese su contraseña: ")

    # si el usuario y la contraseña con correctos / da bievenido al sistema
    # y sale del ciclo FOR

    if usuario1 == usuario and contraseña1 == contraseña:
        print("Bienvenido al sistema")
        break

    #  y si los datos son incorrecto entra al elses 
    else: 
        # aumenta el contador
        contador += 1
        print("Usuario o contrañse incorrecta")

    # si todavia quedan intentos, muestra cuantos quedans
    if contador < 3 :
        print("Intentos restantes:", 3 -contador)
        
# si el contador llega a 3 / mostrara Acceso Bloqueado
if contador == 3:
    print("Acceso Bloqueado")
