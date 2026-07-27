# Usa varios métodos juntos:

# Sistema de Registro de Usuario

# Pide:

# Nombre completo
# Correo electrónico

# Debe:

# Convertir el nombre a formato correcto (capitalize).
# Convertir el correo a minúsculas (lower).
# Verificar si el correo contiene @ (find).
# Verificar si termina en .com (endswith).
# Mostrar la cantidad de caracteres del nombre (len).
# Separar nombre y apellido (split).

nombre_completo = "carlos luis coronel arias"
correo_electr = "CARLOSCORONEL@GMAIL.COM"

prim_mayus = nombre_completo.capitalize() #permite poner la primera letra en mayuscula
correo = correo_electr.lower() #permite poner la letra en minisculas
correo1= correo_electr.find("@") # permite en que posicion se encuentra el @
com = correo_electr.endswith(".com") #indica si .com se encuentra al final pero tira false
carac = nombre_completo.__len__() # muestra contar cuantos caracteres tiene
separa = nombre_completo.split() # permite seperar los texto en coma y lo transforma en lista

print(prim_mayus)
print(correo)
print(correo1)
print(com)
print(carac)
print(separa)

