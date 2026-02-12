class Persona:

    def __init__(self, nombre, codigo, hora):
        self.nombre = nombre
        self.codigo = codigo
        self.hora = hora


    def hora_llegada(self):
        print(f"La hora de llegada de {self.nombre} es {self.hora}")


class Estudiante(Persona):
    def __init__(self, nombre, codigo):
        super().__init__(nombre, codigo, "8:00 am")


class Docente(Persona):
    def __init__(self, nombre, codigo, ):
        super().__init__(nombre, codigo, "7:00 am")


class Coordinador(Persona):
    def __init__(self, nombre, codigo, ):
        super().__init__(nombre, codigo, "9:00 am")

class Rector (Persona):
    def __init__(self, nombre, codigo):
        super().__init__(nombre, codigo, 0)

    def hora_llegada(self):
        print(f"{self.nombre} Hace lo que quiere, no lo que debe")

class Inscritos():
    def __init__(self):
        self.inscritos = []

    def inscribir(self, inscrito):
        self.inscritos.append(inscrito)

    def ver_hora(self):
        for inscrito in self.inscritos:
            inscrito.hora_llegada()

    def ver_lista (self):
        for inscrito in self.inscritos:
            rol = inscrito.__class__.__name__
            print(f"{rol} {inscrito.nombre}: {inscrito.codigo}")



estudiante = Estudiante("Juan", 123)
profesor = Docente("Andres", 34)
coord = Coordinador("Hector", 345)
rector = Rector("El bacano", 00)

registro = Inscritos()
registro.inscribir(estudiante)
registro.inscribir(profesor)
registro.inscribir(coord)
registro.inscribir(rector)
registro.ver_hora()
registro.ver_lista()