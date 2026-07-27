# 8. Contar cuántos elementos tiene una lista usando for.
elemento = ["hola", "espero", "bien", "acurre"]
# para poder contrar elemento
contador = 0
for contador , ele in enumerate(elemento):
    contador +=1
    print(f"elemento: {ele}, su valor: {contador}")