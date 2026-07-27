# Tema: and

# Guarda:
# Usuario
# Contraseña

# Permitir acceso solamente si:

# Usuario = admin
# Contraseña = 1234

# Caso contrario:
# Acceso denegado

usuario = "carlitosbsc"
usuario_ing = "carlitosbsc"

contraseña_alma = 1234
contraseña_ing = 2345

if contraseña_alma == contraseña_ing and usuario == usuario_ing:
    print("acceso ingresado")
else:
    print("acceso denegado")

    usuario = "carlitosbsc"
usuario_ing = "carlitosbsc"



# FUnciona para login NO -> porque no esta comparando los datos solo verificas si tiene contenido
# en a parte de los usuario o contraseña no los esta comparando
# usuario = "carlitosbsc"
# usuario_ing = "carlitosbsc"

# contraseña_alma = 1234
# contraseña_ing = 2345    / False and True compara contraseña R// False

# if contraseña_alma and contraseña_ing and usuario and usuario_ing:
#     print("acceso ingresado")
# else:
#     print("acceso denegado")