cadena = "hola, soy, carlos, f%&&"
cadena2 = "estoy bien"
# DIR
# resultado = dir(cadena)
# print(resultado)


# frutas = ["manzana", "pera"]
# print(dir(frutas))


# convierte mayscula
mays = cadena.upper()
# print(mays)


# conviert miniscula
mini = cadena.lower()
# print(mini)

# PRIMERA LETRA EN MAYSCULA
primera_may = cadena.capitalize()
# print(primera_may)

# buscamos una cadena en otra cadena FIND, sino hay coincidencia devuelve -1
busque_find = cadena.find("h")
print(busque_find)
# buscamos una cadena en otra INDEX si no hay coincidencias lanza una excepcion
# busca_index = cadena.index("g")

# si es numerico, devolvemos true, sino devolvemos false
es_numero = cadena.isnumeric()


# si es alfanumerico devolvemos true, sino devolvemos false
# los espcio no son alfanumerico
al_alfanumericio = cadena.isalpha()


# buscamos una cadena en otra cadena, devuelve la cantidad de veces que coincida
# loque vamos agregar dentro del count cuantos valores se repiten
count_coincide = cadena.count("o")


# LEN contamos cuantos caracteres tiene una cadena
con_caracteres = len(cadena)

# verificamos si una cadena empieza con otra cadena dada, si es asi devuelve True
empienza_una = cadena.startswith("h")
# print(empienza_una)

## verificamos si una cadena termina con otra cadena dada, si es asi devuelve True
termina_una = cadena.endswith("la")


# si el valor 1, se encuentra en la cadena original, reemplza el valor 1 de la misma por el valor 2
cadena_nueva = cadena.replace("ok", "como esta")

# separa cadenas con las cadenas que le pasamos
cadena_separada = cadena.split(",")
print(cadena_separada[1])

# permite eliminar espacion inicio  final
separado = cadena.strip()
print(separado)
