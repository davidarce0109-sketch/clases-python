# Código para ilustrar la herencia entre clases
class Persona:


    def __init__(self, nombre, email):
        self.nombre = nombre
        self.email = email

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}, Email: {self.email}")


class Profesor(Persona):


    def __init__(self, nombre, email, especialidad ):
        super().__init__(nombre, email)  # Llamada al constructor de la clase base
        self.especialidad = especialidad


    def impartir_clase(self):    
        print(f"El profesor {self.nombre} está impartiendo la clase de {self.especialidad}.")    # Llamada al método de la clase base


class Alumno (Persona):


    def __init__(self, nombre, email, codigo):
        super().__init__(nombre, email)
        self.codigo = codigo

    def estudiar(self):
        print(f"El alumno {self.nombre} está estudiando.")

# Programa principal
profesor = Profesor(
    "Laura Torres",
    "laura.torres@universidad.edu",
    "Programación"
)   
alumno = Alumno(
    "Miguel Sanchez",
    "miguel.sanchez@universidad.edu",
    "2021001"
)
print("Información del profesor:")
profesor.mostrar_informacion()
profesor.impartir_clase()


print("\nInformación del alumno:")
alumno.mostrar_informacion()
alumno.estudiar()