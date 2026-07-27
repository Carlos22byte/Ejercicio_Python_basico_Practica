# Sistema de registro de Empleados
# Un empresa necesita registrar a sus empleados

empleados = []
while True:
    print("--------EMPRESA--------")
    print("1. Registrar empleado")
    print("2. Ver Empleado")
    print("3. Buscar Empleado")
    print("4. Salir")

    opciones = input("Elegir una opcion: ")
    
    if opciones  == "1":
        nombre = input("Ingrese el nombre del Empleado: ")
        edad = int(input("Ingrese la edad del Empleado: "))
        Cargo = input("Ingrese el cargo del Empleado: ")
        Salario = int(input("Ingrese el Salario de Empleado: "))

        # aqui vamos a guargar a los empleado en un diccionario
        empleado = {
                "nombre": nombre,
                "edad" : edad,
                "Cargo" : Cargo,
                "Salario" : Salario
            }
        empleados.append(empleado)


        # aqui permite poner todo en un atributo
        # class Empleado:
        #     def __init__(self, nombre, edad,Cargo,Salario):
        #         self.nombre = nombre
        #         self.edad = edad
        #         self.cargo =Cargo
        #         self.salario = Salario
        
    elif opciones == "2":
        for empleado in empleados:
            print("Se muestra todos los empleados", empleado)

    elif opciones == "3":
        print("---BUSCANDO EMPLEADO")
        nombre = input("Ingrese el nombre del Empleado que desea Buscar: ")

        for empleado in empleados:
            if empleado == nombre: # empleado["nombre"] -> permite obtener el nombre de un empleado que esta dentro del diccionario luego if
                                            # compara ese nombre con el que escribio el usuario. 
                print(f"el usuario encontrado con los siguiente datos, {empleado}")

    elif opciones == "4":
        print("Salir del programa")
        break