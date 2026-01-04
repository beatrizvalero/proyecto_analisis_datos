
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


class Paciente:
    def __init__(self, nombre):
        self.nombre = nombre
        self.medicinas = []
        self.historial = None

    def añadir_medicina(self, medicina):
        self.medicinas.append(medicina)

    def mostrar_medicinas(self):
        print(f"Medicinas de {self.nombre}: ")
        for i in range(len(self.medicinas)):
            print("-", self.medicinas[i].nombre, self.medicinas[i].valor, self.medicinas[i].unidad)

    def asignar_historial(self, df):
        self.historial = df.copy()

    def analizar_estado(self):
        self.historial["fecha"] = pd.to_datetime(self.historial["fecha"])
        self.historial["es_finde"] = self.historial["fecha"].dt.dayofweek >= 5

    def olvidos_finde_o_semana(self):
        finde = 0
        semana = 0
        for i in range(len(self.historial)):
            if self.historial["estado"][i] == "olvidada":
                if self.historial["es_finde"][i]:
                    finde += 1
                else:
                    semana += 1
        print("Olvidos fin de semana:", finde)
        print("Olvidos entre semana:", semana)


    def resumen(self):
        print("\nResumen del paciente", self.nombre)
        self.mostrar_medicinas()
        self.olvidos_finde_o_semana()