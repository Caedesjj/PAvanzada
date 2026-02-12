class CuentaBancaria:
    def __init__(self, saldo_inicial):
        self.saldo_inicial = saldo_inicial

    def depositar(self, cantidad):
        if cantidad <= 0:
            print("La cantidad no es valida")
            return
        self.saldo_inicial += cantidad

    def retirar(self, cantidad):
        if cantidad <= 0:
            print("La cantidad no es valida")
            return
        if cantidad > self.saldo_inicial:
            print("Fondos insuficientes")
            return
        self.saldo_inicial -= cantidad

    def consultar_saldo(self):
        print(f"Saldo: {self.saldo_inicial}")

c = CuentaBancaria(1000)
c.consultar_saldo()
c.depositar(100)
c.consultar_saldo()
c.retirar(3000)
c.retirar(500)
c.consultar_saldo()
