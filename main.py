import pandas as pd
import json
import os
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
from clases import Medicina, Paciente


med1 = Medicina("levotiroxina", 0.05, "mg")
med2 = Medicina("ibuprofeno", 400, "mg")
med3 = Medicina("omeprazol", 20, "mg")

med1.tomar()

medicinas = [
    {"nombre": med1.nombre, "valor": med1.valor, "unidad": med1.unidad, "tomada": med1.tomada},
    {"nombre": med2.nombre, "valor": med2.valor, "unidad": med2.unidad, "tomada": med2.tomada},
    {"nombre": med3.nombre, "valor": med3.valor, "unidad": med3.unidad, "tomada": med3.tomada}
]

with open("medicinas.json", "w") as json_file:
    json.dump(medicinas, json_file)

with open("medicinas.json", "r") as json_file:
    data = json.load(json_file)

lista_medicinas = []

for medicina in data:
    med = Medicina(medicina["nombre"], medicina["valor"], medicina["unidad"])

    if medicina["tomada"]:
        med.tomar()

    lista_medicinas.append(med)

columns = ["fecha", "hora_programada", "hora_tomada", "medicamento", "dosis"]
datos = [# entre semana
    {"fecha": "2025-12-01", "hora_programada": "07:30", "hora_tomada": "07:30", "medicamento": "omeprazol", "dosis": "20 mg"},
    {"fecha": "2025-12-01", "hora_programada": "08:00", "hora_tomada": "08:05", "medicamento": "levotiroxina", "dosis": "0.05 mg"},
    {"fecha": "2025-12-01", "hora_programada": "21:00", "hora_tomada": "21:00", "medicamento": "ibuprofeno", "dosis": "400 mg"},

    {"fecha": "2025-12-02", "hora_programada": "07:30", "hora_tomada": "07:30", "medicamento": "omeprazol", "dosis": "20 mg"},
    {"fecha": "2025-12-02", "hora_programada": "08:00", "hora_tomada": "08:00", "medicamento": "levotiroxina", "dosis": "0.05 mg"},

    {"fecha": "2025-12-03", "hora_programada": "07:30", "hora_tomada": "07:35", "medicamento": "omeprazol", "dosis": "20 mg"},
    {"fecha": "2025-12-03", "hora_programada": "08:00", "hora_tomada": "08:10", "medicamento": "levotiroxina", "dosis": "0.05 mg"},

    {"fecha": "2025-12-04", "hora_programada": "07:30", "hora_tomada": "", "medicamento": "omeprazol", "dosis": "20 mg"},
    {"fecha": "2025-12-04", "hora_programada": "08:00", "hora_tomada": "08:20", "medicamento": "levotiroxina", "dosis": "0.05 mg"},
    {"fecha": "2025-12-04", "hora_programada": "22:00", "hora_tomada": "22:00", "medicamento": "ibuprofeno", "dosis": "400 mg"},

    {"fecha": "2025-12-05", "hora_programada": "07:30", "hora_tomada": "07:30", "medicamento": "omeprazol", "dosis": "20 mg"},
    {"fecha": "2025-12-05", "hora_programada": "08:00", "hora_tomada": "08:00", "medicamento": "levotiroxina", "dosis": "0.05 mg"},
# fin de semana
    {"fecha": "2025-12-06", "hora_programada": "07:30", "hora_tomada": "", "medicamento":  "omeprazol", "dosis": "20 mg"},
    {"fecha": "2025-12-06", "hora_programada": "08:00", "hora_tomada": "", "medicamento": "levotiroxina", "dosis": "0.05 mg"},

    {"fecha": "2025-12-07", "hora_programada": "07:30", "hora_tomada": "08:15", "medicamento": "omeprazol", "dosis": "20 mg"},
    {"fecha": "2025-12-07", "hora_programada": "08:00", "hora_tomada": "09:00", "medicamento": "levotiroxina", "dosis": "0.05 mg"},
#entre semana
    {"fecha": "2025-12-08", "hora_programada": "07:30", "hora_tomada": "07:30", "medicamento": "omeprazol", "dosis": "20 mg"},
    {"fecha": "2025-12-08", "hora_programada": "08:00", "hora_tomada": "08:00", "medicamento": "levotiroxina", "dosis": "0.05 mg"},

    {"fecha": "2025-12-09", "hora_programada": "07:30", "hora_tomada": "07:30", "medicamento": "omeprazol", "dosis": "20 mg"},
    {"fecha": "2025-12-09", "hora_programada": "08:00", "hora_tomada": "08:00", "medicamento": "levotiroxina", "dosis": "0.05 mg"},

    {"fecha": "2025-12-10", "hora_programada": "07:30", "hora_tomada": "07:30", "medicamento": "omeprazol", "dosis": "20 mg"},
    {"fecha": "2025-12-10", "hora_programada": "08:00", "hora_tomada": "08:00", "medicamento": "levotiroxina", "dosis": "0.05 mg"},
    {"fecha": "2025-12-10", "hora_programada": "21:30", "hora_tomada": "21:40", "medicamento": "ibuprofeno", "dosis": "400 mg"},

    {"fecha": "2025-12-11", "hora_programada": "07:30", "hora_tomada": "07:30", "medicamento": "omeprazol", "dosis": "20 mg"},
    {"fecha": "2025-12-11", "hora_programada": "08:00", "hora_tomada": "08:05", "medicamento": "levotiroxina", "dosis": "0.05 mg"},

    {"fecha": "2025-12-12", "hora_programada": "07:30", "hora_tomada": "07:30", "medicamento": "omeprazol", "dosis": "20 mg"},
    {"fecha": "2025-12-12", "hora_programada": "08:00", "hora_tomada": "08:00", "medicamento": "levotiroxina", "dosis": "0.05 mg"},
# fin de semana
    {"fecha": "2025-12-13", "hora_programada": "07:30", "hora_tomada": "", "medicamento": "omeprazol", "dosis": "20 mg"},
    {"fecha": "2025-12-13", "hora_programada": "08:00", "hora_tomada": "", "medicamento": "levotiroxina", "dosis": "0.05 mg"},

    {"fecha": "2025-12-14", "hora_programada": "07:30", "hora_tomada": "08:00", "medicamento": "omeprazol", "dosis": "20 mg"},
    {"fecha": "2025-12-14", "hora_programada": "08:00", "hora_tomada": "09:00", "medicamento": "levotiroxina", "dosis": "0.05 mg"},
    {"fecha": "2025-12-14", "hora_programada": "22:00", "hora_tomada": "22:00", "medicamento": "ibuprofeno", "dosis": "400 mg"},
# entre semana
    {"fecha": "2025-12-15", "hora_programada": "07:30", "hora_tomada": "07:30", "medicamento": "omeprazol", "dosis": "20 mg"},
    {"fecha": "2025-12-15", "hora_programada": "08:00", "hora_tomada": "08:00", "medicamento": "levotiroxina", "dosis": "0.05 mg"},

    {"fecha": "2025-12-24", "hora_programada": "07:30", "hora_tomada": "", "medicamento": "omeprazol","dosis": "20 mg"},
    {"fecha": "2025-12-24", "hora_programada": "08:00", "hora_tomada": "", "medicamento":"levotiroxina","dosis":"0.05 mg"},

    {"fecha": "2025-12-25", "hora_programada": "07:30", "hora_tomada": "09:00", "medicamento": "omeprazol", "dosis": "20 mg"},
    {"fecha": "2025-12-25", "hora_programada": "08:00", "hora_tomada": "09:30", "medicamento": "levotiroxina", "dosis": "0.05 mg"},

    {"fecha": "2025-12-31", "hora_programada": "07:30", "hora_tomada": "10:00", "medicamento": "omeprazol", "dosis": "20 mg"},
    {"fecha": "2025-12-31", "hora_programada": "08:00", "hora_tomada": "10:15", "medicamento": "levotiroxina", "dosis": "0.05 mg"}
]

df = pd.DataFrame(
    datos,
    columns=["fecha", "hora_programada", "hora_tomada", "medicamento", "dosis"]
)

estado = []

for i in range(len(df)):
    if df["hora_tomada"][i] == "" or pd.isnull(df["hora_tomada"][i]):
        estado.append("olvidada")
    elif df["hora_tomada"][i] == df["hora_programada"][i]:
        estado.append("correcta")
    else:
        estado.append("incorrecta")

df["estado"] = estado

# print(df)

df["fecha"] = pd.to_datetime(df["fecha"])
df["es_finde"] = df["fecha"].dt.dayofweek >= 5

paco = Paciente("paco")
# paco.añadir_medicina(med1)
# paco.añadir_medicina(med2)
# paco.añadir_medicina(med3)
# paco.asignar_historial(df)
# paco.resumen()

# grafica 1

cont = df["estado"].value_counts()

labels = cont.index
sizes = cont.values

plt.pie(
    sizes,
    labels = labels,
    autopct = '%1.1f%%',
    startangle = 140
)

plt.axis('equal')
plt.title("Estado de las tomas del paciente Paco")
plt.show()

# grafica 2

olvidadas = df[df["estado"] == "olvidada"]
olvidos_finde = olvidadas[olvidadas["es_finde"]].shape[0]
olvidos_semana = olvidadas[~olvidadas["es_finde"]].shape[0]

labels = ["Entre semana", "Fin de semana"]
sizes = [olvidos_semana, olvidos_finde]
explode = (0, 0.1)

plt.pie(
    sizes,
    labels = labels,
    autopct = '%1.1f%%',
    startangle = 140,
    explode = explode,
    shadow = True
)

plt.axis('equal')
plt.title("Olvidos de medicación: entre semana y fin de semana")
plt.show()

total_tomas = len(df)
total_olvidos = (df["estado"] == "olvidada").sum()

porcentaje_correctas = (df["estado"] == "correcta").sum() / total_tomas * 100

olvidos_finde = ((df["estado"] == "olvidada") & (df["es_finde"])).sum()
olvidos_semana = ((df["estado"] == "olvidada") & (~df["es_finde"])).sum()

print("=== Resumen final de Paco ===")
print("Total tomas:", total_tomas)
print("Total olvidos:", total_olvidos)
print(f"Porcentaje correctas: {porcentaje_correctas:.1f}%")
print("Olvidos entre semana:", olvidos_semana)
print("Olvidos fin de semana:", olvidos_finde)