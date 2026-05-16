# Clase padre
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def mostrar_info(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)


# Clase hija que hereda de Persona
class Estudiante(Persona):
    def __init__(self, nombre, edad, carrera):
        # Se usa el constructor de la clase padre
        super().__init__(nombre, edad)

        # Encapsulamiento
        self.__carrera = carrera
        self.__notas = []

    # Getter
    def get_carrera(self):
        return self.__carrera

    # Setter
    def set_carrera(self, carrera):
        self.__carrera = carrera

    # Método para agregar notas
    def agregar_nota(self, nota):
        if nota < 0 or nota > 5:
            raise ValueError("La nota debe estar entre 0 y 5")
        self.__notas.append(nota)

    # Método para calcular promedio
    def calcular_promedio(self):
        if len(self.__notas) == 0:
            return 0
        return sum(self.__notas) / len(self.__notas)

    # Polimorfismo: se sobreescribe el método
    def mostrar_info(self):
        super().mostrar_info()
        print("Carrera:", self.__carrera)
        print("Notas:", self.__notas)
        print("Promedio:", round(self.calcular_promedio(), 2))


# Programa principal
estudiantes = []

while True:
    print("\nSISTEMA DE GESTIÓN DE ESTUDIANTES")
    print("1. Registrar estudiante")
    print("2. Ver estudiantes")
    print("3. Modificar carrera")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        try:
            nombre = input("Ingrese nombre: ")
            edad = int(input("Ingrese edad: "))
            carrera = input("Ingrese carrera: ")

            estudiante = Estudiante(nombre, edad, carrera)

            cantidad = int(input("¿Cuántas notas desea ingresar?: "))

            for i in range(cantidad):
                nota = float(input(f"Ingrese nota {i + 1}: "))
                estudiante.agregar_nota(nota)

            estudiantes.append(estudiante)
            print("Estudiante registrado correctamente")

        except ValueError as error:
            print("Error:", error)

    elif opcion == "2":
        if len(estudiantes) == 0:
            print("No hay estudiantes registrados")
        else:
            for i, estudiante in enumerate(estudiantes, start=1):
                print("\nEstudiante", i)
                estudiante.mostrar_info()

    elif opcion == "3":
        if len(estudiantes) == 0:
            print("No hay estudiantes registrados")
        else:
            nombre_buscar = input("Ingrese el nombre del estudiante: ")

            encontrado = False
            for estudiante in estudiantes:
                if estudiante.nombre.lower() == nombre_buscar.lower():
                    nueva_carrera = input("Ingrese la nueva carrera: ")
                    estudiante.set_carrera(nueva_carrera)
                    print("Carrera actualizada")
                    encontrado = True
                    break

            if not encontrado:
                print("Estudiante no encontrado")

    elif opcion == "4":
        print("Programa finalizado")
        break

    else:
        print("Opción no válida")