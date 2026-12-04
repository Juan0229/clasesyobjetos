class Circulo:
    PI = 3.1416

    def __init__(self, radio=0):
        self.radio = radio

    def set_radio(self, radio):
        self.radio = radio

    def get_radio(self):
        return self.radio

    def area(self):
        return Circulo.PI * self.radio * self.radio

    def visualizar(self):
        print("Radio:", self.radio)
        print("Área del círculo:", self.area())


if __name__ == "__main__":
    c = Circulo()
    c.set_radio(5)
    c.visualizar()
