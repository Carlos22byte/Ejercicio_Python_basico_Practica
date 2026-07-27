# datos duracion
otros_curso_min = 2.5
otros_curso_max = 7
otros_curso_promedio =  4
dalto_curso = 1.5

# duracion de crudo
crudo_promedio = 5
crudo_dalto = 3.5

# diferencia de duracion
diferencia_con_min = 100 - (dalto_curso / otros_curso_min * 100)
diferencia_con_max = 100 - dalto_curso * 1000 // otros_curso_max / 10 # redondea a numero flotante numero corto
diferencia_con_promedio = 100 - (dalto_curso / otros_curso_promedio * 100)

# calculando el porcentaje de tiempo vacio removido 
tiempo_vacio_promedio = 10 - otros_curso_promedio * 1000 // crudo_promedio / 10
tiempo_vacio_dalto = 100 - dalto_curso * 1000 // crudo_dalto / 10

# mostrando las diferencia de duracion (EJERCICIO A)
print("----------------------")
print(f"un curso{diferencia_con_min}% menos que el mas rapido")
print(f"un curso{diferencia_con_max}% menos que el mas lento")
print(f"un curso{diferencia_con_promedio}% menos que el mas promedio")
print("----------------------")


# mostrando la cantidad de espacio vacion que se remueven (EJERCICIO B)
print(f"un curso promedio elemina un {tiempo_vacio_promedio}% de tiempo vacio")
print(f"un curso promedio elemina el {tiempo_vacio_dalto}% de tiempo vacio")
print("----------------------")
# print(diferencia_con_min)

# mostrando la diferencia si los cursos duraran 10 horas
# para redondear // 1000
print(f"ver 10 horas de este curo equivale a ver {otros_curso_promedio * 1000 // dalto_curso / 10} horas de otroa curso")