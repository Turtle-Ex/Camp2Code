# Klasse ‑ SonicCar: 
# Eine Klasse SonicCar soll die Eigenschaften der Klasse BaseCar erben und zusätzlich den Zugriff auf den Ultraschallsensor ermöglichen.
# Dazu soll in SonicCar eine Methode get_distance implementiert werden, welche den Wert des Ultraschallsensors abfragt und zurückgibt.
# Gestalten Sie die Klasse derart, dass mittels einer Instanz von SonicCar folgende Fahrmodi mittels Methodenaufruf gestartet werden können.
# 
# • Fahrmodus 3 ‑ Vorwärtsfahrt bis Hindernis: Fahren bis ein Hindernis im Weg ist und dann stoppen.
# • Fahrmodus 4 ‑ Erkundungstour: Das Auto soll bei freier Fahrt die Fahrrichtung, und optional auch die Geschwindigkeit, variieren.
# Im Falle eines Hindernisses soll das Auto die Fahrrichtung ändern und die Fahrt dann fortsetzen.
# Zur Änderung der Fahrrichtung ist dabei ein maximaler Lenkwinkel einzuschlagen und rückwärts zu fahren.
# Als Ergebnis soll das Auto den hindernsfreien Raum “erkunden”. Die genaue Gestaltung obliegt Ihnen.

# Während dieser Fahrten sollen Daten aufgezeichnet werden, sodass diese nach der Fahrt von der Instanz abgefragt werden und beispielsweise gespeichert oder
# anderweitig verarbeitet werden können. Diese Daten beschreiben den Status des Autos (Geschwindigkeit, Fahrtrichtung, Lenkwinkel) und die Daten des Ultraschallsensors.
# Die Aufzeichnung/Speicherung der Daten soll für jede Steueranwesiung geschehen und somit die Fahr bzw. deren Steuerung protokolieren.

from basecar import basecar
from basisklassen import Ultrasonic
import time


class SonicCar(basecar):
    def __init__(self):
        super().__init__()
        self._ultrasonic_sensor = Ultrasonic()  # Initialize the ultrasonic sensor

    '''
    SonicCar ist eine Unterklasse von BaseCar und erweitert die Funktionalität um den Zugriff auf den Ultraschallsensor.
    Die Klasse SonicCar erbt die Eigenschaften und Methoden der Klasse BaseCar und fügt die Methode get_distance hinzu, um den Abstand, der durch die Ultraschal zurückgeliefert wird, zurückzugeben.
    Diese Methode kann verwendet werden, um die Entfernung zum nächsten Hindernis zu ermitteln.
    '''
        
    def get_distance(self):
        # Get the distance from the ultrasonic sensor
        distance = self._ultrasonic_sensor.distance()
        return distance
 
# car = SonicCar()
# print (f"Distance: {car.get_distance()} cm")