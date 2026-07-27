numeros = [1,2,3,4,5,6,7]
# crear una funcion anonima
# es una funcion lambda para multiplicar por dos
multiplicar_dos = lambda x : x*2

# crear una funcion comun que diga si es par o no
# def es_par(num):
#     if(num%2==1): # num%2==1 -> representa impares y num%2==0-> representa pares
#         return True
    
# usando filter con una funcion comun
# numero_pares = filter(es_par,numeros) # funcion , y parametro

# creando lo mismo que antes pero cn lambda: y poder enviar hacer tanto codigo con DEF
numero_pares = filter(lambda numero:numero%2==0, numeros)

print(list(numero_pares))


# ¿que es una funcion lambda? 
# * es una funcion anonima es decir una funcion que no tiene nombre
# * pero tambien ayudar a escribir menos codigo pero no siempre es mejor
# opcion por eso es mejor usar DEF

# sintaxis
# lambda parametros: expresion

# funcion como opera lambda
# lambda
#    │
#    ▼
# lambda x: x * 2
#        ▲     ▲
#        │     │
# #  parámetro  lo que devuelve