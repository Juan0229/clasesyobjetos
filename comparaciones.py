class Coche:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def __gt__(self, objeto):
        if int(self.modelo) > int(objeto.modelo):
            return True
        return False

    def __lt__(self, objeto):
        if int(self.modelo) < int(objeto.modelo):
            return True
        return False

    def __eq__(self, objeto):
        return int(self.modelo) == int(objeto.modelo)

    def __ne__(self, objeto):
        return int(self.modelo) != int(objeto.modelo)

    def __le__(self, objeto):
        return int(self.modelo) <= int(objeto.modelo)

    def __ge__(self, objeto):
        return int(self.modelo) >= int(objeto.modelo)


if __name__ == "__main__":
    modelo_911 = Coche("Porsche", 911)
    modelo_924 = Coche("Porsche", 924)

    if modelo_924 > modelo_911:
        print("El {0} es un modelo superior".format(modelo_924.modelo))

    print("911 > 924:", modelo_911 > modelo_924)
    print("911 < 924:", modelo_911 < modelo_924)
    print("911 == 911:", Coche("Porsche", 911) == Coche("Porsche", 911))
    print("911 != 924:", Coche("Porsche", 911) != Coche("Porsche", 924))
    print("911 <= 924:", modelo_911 <= modelo_924)
    print("924 >= 911:", modelo_924 >= modelo_911)
