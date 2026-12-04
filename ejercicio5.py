class Persona:
    def __init__(self, nombre="", fecha_nacimiento="", ano_graduacion=0):
        self.nombre = nombre
        self.fecha_nacimiento = fecha_nacimiento
        self.ano_graduacion = ano_graduacion

    def set_nombre(self, nombre):
        self.nombre = nombre

    def get_nombre(self):
        return self.nombre

    def set_fecha_nacimiento(self, fecha_nacimiento):
        self.fecha_nacimiento = fecha_nacimiento

    def get_fecha_nacimiento(self):
        return self.fecha_nacimiento

    def set_ano_graduacion(self, ano_graduacion):
        self.ano_graduacion = ano_graduacion

    def get_ano_graduacion(self):
        return self.ano_graduacion

    def visualizar(self):
        print("Nombre:", self.nombre)
        print("Fecha de nacimiento:", self.fecha_nacimiento)
        print("Año de graduación:", self.ano_graduacion)


if __name__ == "__main__":
    p = Persona()
    p.set_nombre("María Gómez")
    p.set_fecha_nacimiento("10/03/1995")
    p.set_ano_graduacion(2020)
    p.visualizar()
