# 18. Pedir 5 números y mostrar suma total y promedio.
numero = []
for datos in range(5):
    numeros = int(input(f"Ingrese los {datos+1}numeros: "))
    numero.append(numeros)


suma_total = sum(numero)

# promedio LEN -> permite contar cuantos elemetnos tiene objeto
total_promedio = suma_total/ len(numero)

print(numero)
print(suma_total)
print(total_promedio)