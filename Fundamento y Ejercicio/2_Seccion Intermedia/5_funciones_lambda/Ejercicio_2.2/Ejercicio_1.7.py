# filtrar Multiplos
# dad la siguiente lista
numeros = [
    5,
    10,
    14,
    20,
    33,
    40,
    55,
    61,
    70
]

# Mostrar únicamente los números múltiplos de 5.

multiplo = filter(lambda x:x % 5, numeros)
print(f"multiplicado por 5: {list(multiplo)}")