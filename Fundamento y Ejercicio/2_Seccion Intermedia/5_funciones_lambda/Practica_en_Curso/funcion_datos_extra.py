# esto indica crear una funcion llamado FRASE que necesita 3 datos o parametros
# def frase(nombre,apellido,adjetivo):

#     # aquila funcion construye un texto utilizadno los parametros
#     # que reciba /RETURN
    # return f"Hola {nombre} {apellido}, sos muy {adjetivo}"
# print(frase)
# # aqui se enviar los datos los valores enviados se llaman argumentos
# # esta forma permite agregar valores
# # utilizando keyword arguments

# frase_resultado = frase(adjetivo="hola", nombre="bien", apellido="espero")
# # parametros  -> argumento
# # nombre      -> "hola"
# # apellido    -> "bien"
# # adjetivo    -> "espero"

# print(frase_resultado)

# esta cerca pero seria mas correcto decir:
# los parametros son las variable que la funcion necesita para trabajar.
# cuando llamamos la funcion, debemos enviar un valor para cada parametro
# en el mismo orden que usemos argumentos por nombre.


# creando la misma funcion con un parametro opcional y un valor por defecto
def frase(nombre, apellido,adjetivo = "bueno"):
    return f"hola{nombre} {apellido}, eres muy {adjetivo}"

frase_resultante = frase("carlos", "luis", "inteligente")
print(frase_resultante)