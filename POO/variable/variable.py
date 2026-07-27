# metodo representa  funciones
class Celular:
    # metodo especial instanciamos
    # metodo contructor
    # self-> hacer referencia asi mismo
    def __init__(self, marca, modelo, camara):
        # las propiedades/atributo
        self.marca = marca
        self.modelo = modelo
        self.camara = camara



# crear un objeto
celular1 = Celular("Samsung", "S23", "49mp")
print(celular1.marca)