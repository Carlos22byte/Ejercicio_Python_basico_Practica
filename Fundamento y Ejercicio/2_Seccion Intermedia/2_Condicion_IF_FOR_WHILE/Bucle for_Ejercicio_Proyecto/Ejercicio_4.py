# 4. Mostrar únicamente los números impares del 1 al 20.
impares = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21]
for impare in impares:
    if impare == 3:
        continue
    print("mostrando la mitad de numeros impares: ", impare)

    if impare %2 !=0:
        print(f"los numeros son impares: {impare}")
    
