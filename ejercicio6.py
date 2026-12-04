class Hora:
    def __init__(self, horas=0, minutos=0, segundos=0):
        self.horas = horas
        self.minutos = minutos
        self.segundos = segundos

    def set_horas(self, horas):
        self.horas = horas

    def get_horas(self):
        return self.horas

    def set_minutos(self, minutos):
        self.minutos = minutos

    def get_minutos(self):
        return self.minutos

    def set_segundos(self, segundos):
        self.segundos = segundos

    def get_segundos(self):
        return self.segundos

    def avanzar(self):
        self.segundos += 1
        if self.segundos >= 60:
            self.segundos = 0
            self.minutos += 1
            if self.minutos >= 60:
                self.minutos = 0
                self.horas += 1
                if self.horas >= 24:
                    self.horas = 0

    def poner_a_cero(self):
        self.horas = 0
        self.minutos = 0
        self.segundos = 0

    def visualizar(self):
        print("Hora: {0:02d}:{1:02d}:{2:02d}".format(self.horas, self.minutos, self.segundos))


if __name__ == "__main__":
    h = Hora(23, 59, 58)
    h.visualizar()
    h.avanzar()
    h.visualizar()
    h.avanzar()
    h.visualizar()
    h.poner_a_cero()
    h.visualizar()
