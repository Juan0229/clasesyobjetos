class Persona:
    def __init__(self, nombre="", fecha_nacimiento="", profesion=""):
        self.nombre = nombre
        self.fecha_nacimiento = fecha_nacimiento
        self.profesion = profesion

    def set_nombre(self, nombre):
        self.nombre = nombre

    def get_nombre(self):
        return self.nombre

    def set_fecha_nacimiento(self, fecha_nacimiento):
        self.fecha_nacimiento = fecha_nacimiento

    def get_fecha_nacimiento(self):
        return self.fecha_nacimiento

    def set_profesion(self, profesion):
        self.profesion = profesion

    def get_profesion(self):
        return self.profesion

    def visualizar(self):
        print("Nombre:", self.nombre)
        print("Fecha de nacimiento:", self.fecha_nacimiento)
        print("Profesión:", self.profesion)


if __name__ == "__main__":
    p = Persona()
    p.set_nombre("Juan Pérez")
    p.set_fecha_nacimiento("15/05/1990")
    p.set_profesion("Ingeniero")
    p.visualizar()
