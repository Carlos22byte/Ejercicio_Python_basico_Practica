# le pedimos al usuario que no diga una frase (o varias)
frase = input("dime una frase y te calculo cuando tardarias: ")

# creamos una lista con todos las palabras de la frase (se separan cada vez que haya un espacio en blanco)
palabra_separadas = frase.split(" ")

# usamos len() para ver la cantidad de elementos que hay en la lista
cantidad_de_palabras = len(palabra_separadas)

# en caso de que tarde mas de un minuto en decirlo, le decimos que para un poco
if cantidad_de_palabras > 120:
    print("no te pedi tanto testamento")


# calculamos cuanto tardaria en decir las palabra y se lo decimos
print(f"Dijiste {cantidad_de_palabras} palabra y tardarias {cantidad_de_palabras/2} segundo en decirlo")
print(f"carlos lo diria en {cantidad_de_palabras * 100 // 2 * 1.3 / 100} segundo")
