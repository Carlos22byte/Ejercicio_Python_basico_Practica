# Pide una contraseña.
# Mientras no sea:
# python123
# Debe volver a pedirla.
# contra_ingr = ""


# while contra_ingr != "python123":
#     contra_ingr= input("Ingrese la clave: ")

# print("contraseña correcta")


# compara contraseña con intentos
contrase_correcta = "Python123"

intentos = 3
while intentos > 0:
    contra = input("Ingrese la contraseña: ")

    if contrase_correcta == contra:
        print("acceso correcto")
        break

    intentos -= 1
    print("Contraseña incorrecta")

if intentos == 0:
    print("se acabaron los intentos")