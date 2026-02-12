class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def mostrar_informacion(self):
        print(f"Hay {self.stock} de {self.nombre}.")
        print(f"su precio es : ${self.precio}\n")

    def reponer(self, unidades):
        self.stock += unidades

    def vender(self, unidades):
        if self.stock < unidades:
            print("No se tiene esa cantidad del producto\n")
            return
        self.stock -= unidades
        print(f"se ha vendido {unidades} de {self.nombre}.\n")


s = Producto("salchicha", 200, 2)
s.mostrar_informacion()
s.vender(2)
s.mostrar_informacion()
s.vender(3)
s.mostrar_informacion()
s.reponer(2)
s.mostrar_informacion()

