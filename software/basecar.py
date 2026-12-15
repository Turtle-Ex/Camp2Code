# Hier ist Martin

# Hier ist Vinh
# Hier ist Martin... dssdgsds
# Karo Test
# Hier ist Vinh nochmal...
# ...
print("Hello World!")
print("Hello, Team!")
print("Hello we need pause")

'''
Anforderungen:
    Properties:
    • steering_angle: Setzen des Lenkwinkels und Rückgabe des aktuellen Lenkwinkels
    (Property mit Setter)
        – Der Lenkelwinkel soll durch den Setter Integers im Interval von 45 bis 135 Grad
        begrenzt werden. Dabei entspricht 90 Grad geradeaus. Falls ein zu hoher Wert
        gesetzt wird, soll der Setter den maximalen Wert für die jeweilige Richtung verwenden.
    • speed: Setzen der Geschwindigkeit und Rückgabe der aktuellen Geschwindigkeit
    (Property mit Setter)
        – Der Wert für die Geschwindigkeit soll durch den Setter als Integer auf den Interval
        von ‑100 bis 100 begrenzt sein. Negative Werte führen zu einer Rückwärtsfahrt,
        der Wert Null zum Stillstand.
    • direction: Rückgabe der aktuelle Fahrrichtung (1: vorwärts, 0: Stillstand, ‑1 Rückwärts)
    (Property ohne Setter)

    Methoden:
    • drive(): Methode zum Setzen von Geschwindigkeit und Lenkwinkel
        – Die Methode soll das flexible Setzen beider Parameter erlauben. Falls nur ein
        Parameter gesetzt wird, soll der momentan aktuelle Wert des fehlenden Parameters
        beibehalten werden.
        – Die Methode soll auf den Properties beruhen bzw. diese verwenden.
    • stop(): Methode zum Anhalten des Autos. Sie setzt die Geschwindigkeit auf Null.

    Prüfen Sie sorgsam, ob die Properties steering_angle, speed und direction immer die korrekten
    Werte liefern. Dies muss unabhängig von der Verwendungsgeschichte einer korrekten
    Instanz gewährleistet sein.
'''
import os
import time
from basisklassen import FrontWheels, BackWheels
import json

STEERING_ANGLE_MIN = 45
STEERING_ANGLE_MAX = 135
SPEED_MIN = -100
SPEED_MAX = 100

pwd = os.path.join(os.path.dirname(__file__), "config.json")

class basecar:
    def __init__(self): 
        '''
        BaseCar ist die Basisklasse für das Auto. Sie enthält die grundlegenden Eigenschaften und Methoden, die für die Steuerung des Autos erforderlich sind.
        Die Klasse BaseCar soll die Eigenschaften der Klasse FrontWheels und BackWheels erben und zusätzlich die Properties steering_angle, speed und direction
        sowie die Methoden drive() und stop() implementieren
        '''
        self._steering_angle = 90
        self._speed = 0
        
        try:
            with open(pwd, "r") as f:
                data = json.load(f)
                turning_offset = data["turning_offset"]
                forward_A = data["forward_A"]
                forward_B = data["forward_B"]
                print("Daten in config.json:")
                print(" - Turning Offset: ", turning_offset)
                print(" - Forward A: ", forward_A)
                print(" - Forward B: ", forward_B)
        except:
            print("Keine geeignete Datei config.json gefunden!")
        else:
            print("Test der Vorderräder:")
            # x = input(' Drücken Sie ENTER zum Start.')
            self._frontwheels = FrontWheels(turning_offset=turning_offset)
            # self._frontwheels.test()
            time.sleep(0.5)
            # print("Test der Hinterräder:")
            # x = input(' ACHTUNG! Das Auto wird ein Stück fahren!\n Drücken Sie ENTER zum Start.')
            self._backwheels = BackWheels(forward_A=forward_A, forward_B=forward_B)
            # self._backwheels.test()


    '''Definition der Properties steering_angle, speed und direction sowie der Methoden drive() und stop()'''

    @property
    def steering_angle(self):
        return self._steering_angle

    @steering_angle.setter
    def steering_angle(self, steering_angle):

        if steering_angle < STEERING_ANGLE_MIN:
            self._steering_angle = STEERING_ANGLE_MIN
        elif steering_angle > STEERING_ANGLE_MAX:
            self._steering_angle = STEERING_ANGLE_MAX
        else:
            self._steering_angle = steering_angle

        print(f"aktueller Winkel: {self._steering_angle}")
        # self.frontwheels.turn(self._steering_angle)

    @property
    def speed(self):
        return self._speed

    @speed.setter
    def speed(self, speed):

        if speed < SPEED_MIN:
            self._speed = SPEED_MIN
        elif speed > SPEED_MAX:
            self._speed = SPEED_MAX
        else:
            self._speed = speed

        print(f"aktueller Geschwindigkeit: {self._speed}")

    '''alte Variante der speed-Property, die die Fahrtrichtung direkt steuert'''    
#     if self._speed < 0:
#             self.backwheels.backward()
# #            print("Fahrtrichtung Rückwärts")
#         elif self._speed > 0:
#             self.backwheels.forward()
# #            print("Fahrtrichtung Vorwärts")
#         else:
#             self.backwheels.stop()
# #            print("Stillstand")

        # self.backwheels.speed = abs(self._speed)

    @property
    def direction(self):
        if self._speed < 0:
            print("-1: Fahrtrichtung Rückwärts")
            return -1
        elif self._speed > 0:
            print("1: Fahrtrichtung Vorwärts")
            return 1
        else:
            print("0: Stillstand")
            return 0

    def drive(self, steering_angle=None, speed=None):

        '''
        Args:
            steering_angle (int, optional): Der gewünschte Lenkwinkel. Defaults to None.
            speed (int, optional): Die gewünschte Geschwindigkeit. Defaults to None.

        Die Methode drive() ermöglicht das Setzen von Geschwindigkeit und Lenkwinkel des Autos.
        Falls nur ein Parameter gesetzt wird, bleibt der andere Parameter unverändert.
        Die Methode verwendet die Properties steering_angle und speed, um die Werte zu setzen.
        '''
       
        if steering_angle is not None:
            self._steering_angle = steering_angle
            self._frontwheels.turn(steering_angle)
            time.sleep(0.5)

        if speed is not None:
            self.speed = speed
            if speed > 0:
                # print(f"Driving forward at speed: {speed}")
                self._backwheels.forward()
                #time.sleep(5)
                #self._backwheels.stop()
            elif speed < 0:
                # print(f"Driving backward at speed: {speed}")
                self._backwheels.backward()
            else:
                # print(f"Car is stationary.")
                self._backwheels.stop()

        self._backwheels.speed = abs(self._speed)


    def stop(self):

        '''
        Die Methode stop() setzt die Geschwindigkeit des Autos auf Null und stoppt die Hinterräder.
        '''
        
        self._speed = 0
        self._backwheels.stop()

'''alte Parameter für Tests Klasse basecar'''
# car = basecar()
# car.steering_angle = 50
# time.sleep(5)
# car.steering_angle = 20
# time.sleep(5)
# car.steering_angle = 150
# time.sleep(5)
# car.steering_angle = 90

# car.speed = -30
# car.direction
# time.sleep(5)
# car.speed = 50
# car.direction
# time.sleep(2)
# car.stop()
# car.direction

# car.drive(90, 50)
# time.sleep(5)
# car.stop()