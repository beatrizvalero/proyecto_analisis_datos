
class Medicina:
    def __init__(self, nombre, valor, unidad):
        self.nombre = nombre
        self.valor = valor
        self.unidad = unidad
        self.tomada = False

    def mostrar(self):
        print(f"{self.nombre}: {self.valor} {self.unidad}")

    def tomar(self):
        self.tomada = True

    def estado(self):
        if self.tomada:
            print(f"{self.nombre}: {self.valor} {self.unidad} ya se ha tomado")

        else:
            print(f"{self.nombre}: {self.valor} {self.unidad} no se ha tomado")

    def cambiar_dosis(self, valor, unidad):
        self.valor = valor
        self.unidad = unidad