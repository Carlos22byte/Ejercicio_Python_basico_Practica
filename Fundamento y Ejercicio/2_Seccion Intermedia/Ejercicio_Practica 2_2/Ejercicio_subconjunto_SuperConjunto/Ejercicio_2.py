# Ejercicio 2

# Verificar si un conjunto es superconjunto.
# permite verificar si los elemento q esta en el conjunto 1 esta en el conjunto 2
# porque true porque 2,3 se encuentra en el conjunto 2

conjunto1 = {2,4,5,1,3}
conjunto2 = {6,3}

resultado = conjunto1.issuperset(conjunto2)
print(resultado)