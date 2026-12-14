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

import time
import json
import os
import numpy as np
from basecar import basecar
from soniccar import SonicCar
from basisklassen import Ultrasonic, Infrared

pwd = os.path.join(os.path.dirname(__file__), "config.json")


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

class SensorCar(basecar):
    def __init__(self):
        super().__init__()
        self._sonic_car = SonicCar()        # Initialize the ultrasonic sensor
        self._infrared_sensor = Infrared()  # Initialize the infrared sensor

car = Infrared()
# car.test()


referenz = car.cali_references()

print("Rückgabewert:", referenz)
print("Gespeicherte Referenzen:", car._references)


# print(get_refvalues())
# car.set_references(referenz)

for i in range(1000):
    data = car._references
    data2 = car.read_digital()
    # werte = data.tolist()
    # print(data)
    print('{} : {}'.format(i, data))
    print('{} : {}'.format(i, data2))
    time.sleep(.5)
    
    
# referenz =car.cali_references()
# car.set_references(referenz)
