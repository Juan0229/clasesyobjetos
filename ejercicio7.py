class ListaSimple:
    def __init__(self, capacidad=10):
        self.elementos = []
        self.capacidad = capacidad

    def esta_vacia(self):
        return len(self.elementos) == 0

    def esta_llena(self):
        return len(self.elementos) >= self.capacidad

    def añadir(self, elemento):
        if self.esta_llena():
            print("La lista está llena. No se puede añadir:", elemento)
            return False
        self.elementos.append(elemento)
        return True

    def acceder(self, indice):
        if 0 <= indice < len(self.elementos):
            return self.elementos[indice]
        return None

    def recorrer(self):
        if self.esta_vacia():
            print("La lista está vacía.")
            return
        for i, elemento in enumerate(self.elementos):
            print("Posición {0}: {1}".format(i, elemento))

    def visualizar(self):
        print("Capacidad:", self.capacidad)
        print("Elementos actuales:", len(self.elementos))
        self.recorrer()


if __name__ == "__main__":
    lista = ListaSimple(capacidad=5)
    lista.visualizar()
    lista.añadir("A")
    lista.añadir("B")
    lista.añadir("C")
    lista.visualizar()
    print("Acceder a posición 1:", lista.acceder(1))
