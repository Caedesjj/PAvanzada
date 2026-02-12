class Empleado():
    def __init__(self,nombre, horas):
        self.nombre = nombre
        self.horas = horas
        self.salario = 0

    def calcular_pago(self, salario):
        self.salario = 8000

    def mostrar_pago(self):
        print(f"A {self.nombre} se le ha pagado: ${self.salario}")

class EmpleadoTC(Empleado):
   def __init__(self, nombre, horas):
       super().__init__(nombre, horas)



class EmpleadoXH(Empleado):

   def __init__(self, nombre, horas):
       super().__init__(nombre, horas)

   def calcular_pago(self, horas):
       self.salario = 200 * self.horas



etc = EmpleadoTC("carlos", 12)
etc.calcular_pago(etc.salario)
etc.mostrar_pago()

exh = EmpleadoXH("raul", 12)
exh.calcular_pago(exh.salario)
exh.mostrar_pago()