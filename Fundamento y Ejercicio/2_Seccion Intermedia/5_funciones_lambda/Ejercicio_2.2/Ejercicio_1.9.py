# Se pide:

# Mostrar únicamente los salarios mayores a 900.
# Utilizar exclusivamente filter().
# Utilizar una función lambda.
# Convertir el resultado usando list().

# salarios = [
#     500,
#     800,
#     1200,
#     350,
#     950,
#     1500,
#     400,
#     2000
# ]

# salario_mayores = filter(lambda mayor:mayor > 900, salarios)
# print("salarios mayores: ",list(salario_mayores))


# def salarios_mayores():
#     salarios = [
        
#     ]
#     contador = 0
#     for salario in salarios:
#         if salario > 900:
#             contador +=1
#             print("cantidad mayor de salario", contador)

# salarios_mayores()


def salarios_mayores():
    salarios = [
        500,
        800,
        1200,
        350,
        950,
        1500,
        400,
        2000
    ]

    # en esta parte nunca mira los demas elemento solo mira el primer elemento
    # pero con FOR puede revisar los demas elemneto y ver cual son mayor a 900 / hace varias vueltas
    # y asi puede mostrar los salarios mayores
    if salarios[0] > 900:
        print("es mayor: ")
    else:
        print("es menor")
salarios_mayores()