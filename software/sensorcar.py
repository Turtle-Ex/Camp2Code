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
from basecar import basecar
from soniccar import SonicCar
from basisklassen import Ultrasonic, Infrared

class SensorCar(basecar):
    def __init__(self):
        super().__init__()
        self._sonic_car = SonicCar()        # Initialize the ultrasonic sensor
        self._infrared_sensor = Infrared()  # Initialize the infrared sensor

car = Infrared()
# car.test()

for i in range(1000):
    data = car.read_analog()
    print('{} : {}'.format(i, data))
    time.sleep(.5)
