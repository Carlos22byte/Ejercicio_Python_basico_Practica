# Ejercicio 3

# Verificar si tienen elementos en común.
# permite cuando tiene un elemento repetido tirar falso pero cuando no tiene tira true
# ver que si esta separados
conjunto1 = {"hola", 34,12, "bien", "mal"}
conjunto2 = {43, 13}

resultado = conjunto2.isdisjoint(conjunto1)
print(resultado)