frutas = ["banana", "manzana", "pera", "pistola", "naranja", "durazno"]
texto = "hola carlos"
# cuando queremos saltar un elemento que no queremos -> CONTINUE
for fruta in frutas:
    if fruta == 'pistola':
        continue
    print(f"me voy a comer una fruta: {fruta}")

# evitar que el bucle siga ejecutandose:
# para terminar bucle BREAK cuando no encuentra se ejecuta todo
# cuando ejecuta el BREAK cierra el programa
for fruta in frutas:
    # colocar asi se termina comer todo 
    # if fruta == 'fruta':
    #     break
    print(f"me voy a comer una: {fruta}")

    # se colo asi evita seguir comiendo
    if fruta == 'fruta':
        break
    
print("bucle termina")


# recorrer cadena de texto, se recorre por caracter
for nombre in texto:
    print(nombre)


numero = [23,1,4,5]
# para poder duplicar numeros
# numero_duplicados = list()
# for numer in numero:
#     numero_duplicados.append(numero*2)
# print(numero_duplicados)


# para hacerlo en una linea de codigo 
# for en una sola linea de codigo
numero_duplicado = [x*2 for x in numero]
print(numero_duplicado)