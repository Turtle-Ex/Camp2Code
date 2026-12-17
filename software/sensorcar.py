'''
Anforderungen:

Klasse ‑ SensorCar: 
Die Klasse SensorCar soll ebenfalls von BaseCar erben und neben
dem Zugriff auf den Ultraschallsensor zusätzlich den Zugriff auf die Infrarotsensoren erlauben.
Mittels der Infrarotsensoren soll das Auto in die Lage versetzt werden eine Linie
auf dem Boden zu erkennen und dieser zu folgen. Die Daten der Infrarotsensoren sollen
ebenfalls aufgezeichnet werden.

Anmerkung: Die Sensitivität der Infrarotsensoren kann durch das blaue Potentiometer eingestellt
werden. Dies kann zur erheblichen Verbesserung der Ergebnisse führen.
'''

import json
import os
from soniccar import SonicCar
from basisklassen import Infrared

pwd = os.path.join(os.path.dirname(__file__), "config.json")

ir = [-2, -1, 0,  1,  2]

def get_refvalues():
    ref_values = []
    try:
        with open(pwd, "r") as f:
            data = json.load(f)
            ref_values = data["ref_values"]
            print("Daten in config.json:")
            print(" - ref_values: ", ref_values)
            return ref_values
    except:
        print("Keine geeignete Datei config.json gefunden!")

class SensorCar(SonicCar):
    def __init__(self):
        super().__init__()
        self._infrared_sensor = Infrared()  # Initialize the infrared sensor

    @property 
    def get_infrared_values(self):
        self._infrared_values = self._infrared_sensor.read_digital()
        return self._infrared_values

    @property
    def get_refvalues(self):
        self._ref_values = []
        try:
            with open(pwd, "r") as f:
                data = json.load(f)
                self._ref_values = data["ref_values"]
                print("Daten in config.json:")
                print(" - ref_values: ", self._ref_values)
                return self._ref_values
        except:
            print("Keine geeignete Datei config.json gefunden!")
# car.test()
    
    def g_mittelwert(self):
        ############## Originale Codes vom Team ##############
        # g_mittelwert = 100.0
        # sum = 0
        # sum_wert = 0
        # for i in range(len(ir)):
        #     sum += self.get_infrared_values[i]*ir[i]
        #     sum_wert += self.get_infrared_values[i]
        # if sum_wert != 0:
        #     # print(f"Summe: {sum}")
        #     # print(f"Sum-Wert: {sum_wert}")
        #     g_mittelwert = sum / sum_wert
        # else:
        #     # print("Wo bin ich?")
        #     pass
        #     # return None
        # return float(g_mittelwert)

        ################################################################## Originale Codes vom Team ##############

        ############## Verbesserungsvorschlag von CoPilot ##############
        werte = self.get_infrared_values

        summe = 0
        summe_werte = 0

        for i in range(len(ir)):
            summe += werte[i] * ir[i]
            summe_werte += werte[i]

        if summe_werte == 0:
            return None

        return summe / summe_werte
        ################################################################## Verbesserungsvorschlag von CoPilot ##############


    # print(g_mittelwert())
# referenz = car.cali_references()

# print("Rückgabewert:", referenz)
# print("Gespeicherte Referenzen:", car._references)


# print(get_refvalues())
# car.set_references(referenz)



# for i in range(1000):
#     # data = car.read_analog()
#     data = car._references
#     data2 = car.read_digital()
#     # werte = data.tolist()
#     # print(data)
#     print('{} : {}'.format(i, data))
#     print('{} : {}'.format(i, data2))
#     time.sleep(.5)
    
# car = Infrared()
# referenz =car.cali_references()
# car.set_references(referenz)

