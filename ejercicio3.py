class Calculadora:
    def __init__(self, a=0, b=0):
        self.a = a
        self.b = b

    def set_numeros(self, a, b):
        self.a = a
        self.b = b

    def get_a(self):
        return self.a

    def get_b(self):
        return self.b

    def suma(self):
        return self.a + self.b

    def resta(self):
        return self.a - self.b

    def producto(self):
        return self.a * self.b

    def division(self):
        if self.b == 0:
            return "Error: división entre cero"
        return self.a / self.b

    def visualizar(self):
        print("Número 1:", self.a)
        print("Número 2:", self.b)
        print("Suma:", self.suma())
        print("Resta:", self.resta())
        print("Producto:", self.producto())
        print("División:", self.division())


if __name__ == "__main__":
    calc = Calculadora()
    calc.set_numeros(10, 5)
    calc.visualizar()
