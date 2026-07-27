# Filtrar Palabra
palabras = [
    "Python",
    "Java",
    "HTML",
    "Programacion",
    "SQL",
    "Flask",
    "Backend"
]

# mostrar unicamente las palabras que tengas mas de 5 letras
maximo_letra = filter(lambda max_letr:len(max_letr) > 5, palabras)
print(f"su maximo de palabras es: {list(maximo_letra)}")