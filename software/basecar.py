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
        gesetzt wird, soll der Stetter den maximalen Wert für die jeweilige Richtung verwenden.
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

from basisklassen import FrontWheels, BackWheels

class basecar(FrontWheels, BackWheels):
    def __init__(self, steering_angle, speed):
        self.steering_angle = steering_angle
        self._speed = speed


    # @property steering_angle

    # @property speed

    # @property direction

    # def drive()

    # def stop()

car = basecar(0, 0)

