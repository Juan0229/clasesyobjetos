class Numero:
    def __init__(self, valor=0):
        self.valor = valor

    def set_valor(self, valor):
        self.valor = valor

    def get_valor(self):
        return self.valor

    def cuadrado(self):
        return self.valor ** 2

    def cubo(self):
        return self.valor ** 3

    def visualizar(self):
        print("Número:", self.valor)
        print("Cuadrado:", self.cuadrado())
        print("Cubo:", self.cubo())


if __name__ == "__main__":
    n = Numero()
    n.set_valor(5)
    n.visualizar()
