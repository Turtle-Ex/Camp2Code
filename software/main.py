'''
Anforderungen:
• Fahrmodus 1 
    ‑ Vorwärts und Rückwärts: Das Auto fährt mit langsamer Geschwindigkeit
    etwa 3 Sekunden geradeaus, stoppt für etwa 1 Sekunde und fährt dann etwa
    3 Sekunden rückwärts.

• Fahrmodus 2 
    ‑ Kreisfahrt mit maximalem Lenkwinkel: Das Auto fährt 1 Sekunde
    geradeaus, dann für 8 Sekunden mit maximalen Lenkwinkel im Uhrzeigersinn und
    stoppt. Dann soll das Auto diesen Fahrplan in umgekehrter Weise abfahren und an
    den Ausgangspunkt zurückkehren. Die Vorgehensweise soll für eine Fahrt im entgegengesetzten
    Uhrzeigersinn wiederholt werden.

• Fahrmodus 3 
    ‑ Vorwärtsfahrt bis Hindernis: Fahren bis ein Hindernis im Weg ist
    und dann stoppen.

• Fahrmodus 4 
    ‑ Erkundungstour: Das Auto soll bei freier Fahrt die Fahrrichtung,
    und optional auch die Geschwindigkeit, variieren. Im Falle eines Hindernisses soll
    das Auto die Fahrrichtung ändern und die Fahrt dann fortsetzen. Zur Änderung der
    Fahrrichtung ist dabei ein maximaler Lenkwinkel einzuschlagen und rückwärts zu
    fahren. Als Ergebnis soll das Auto den hindernsfreien Raum “erkunden”. Die genaue
    Gestaltung obliegt Ihnen.

    Während dieser Fahrten sollen Daten aufgezeichnet werden, sodass diese nach der
    Fahrt von der Instanz abgefragt werden und beispielsweise gespeichert oder anderweitig
    verarbeitet werden können. Diese Daten beschreiben den Status des Autos
    (Geschwindigkeit, Fahrtrichtung, Lenkwinkel) und die Daten des Ultraschallsensors. Die
    Aufzeichnung/Speicherung der Daten soll für jede Steueranwesiung geschehen und
    somit die Fahr bzw. deren Steuerung protokolieren.

• Fahrmodus 5 
    ‑ Linienverfolgung : Folgen einer etwas 1,5 bis 2 cm breiten Linie auf dem
    Boden. Das Auto soll stoppen, sobald das Auto das Ende der Linie erreicht hat. Als Test
    soll eine Linie genutzt werden, die sowohl eine Rechts‑ als auch eine Linkskurve macht.
    Die Kurvenradien sollen deutlich größer sein als der maximale Radius, den das Auto ohne
    ausgleichende Fahrmanöver fahren kann.

• Fahrmodus 6 
    ‑ Erweiterte Linienverfolgung: Folgen einer Linie, die sowohl eine Rechtsals
    auch eine Linkskurve macht mit Kurvenradien kleiner als der maximale Lenkwinkel.
    Diese Linie kann eine eine geschlossen Linie sein, sodass das Auto mehrfache Runden
    abfahren kann.

• Fahrmodus 7 
    ‑ Erweiterte Linienverfolgung mit Hindernisserkennung (Optional):
    Kombination von Linienverfolgung per Infrarot‑Sensor und Hinderniserkennung per
    Ultraschall‑Sensor. Das Auto soll einer Linie folgen bis ein Hindernis erkannt wird und
    dann anhalten.
'''


'''Import der benötigten Bibliotheken'''
import os
import click
import time
import random
import csv
import pandas as pd
import threading



from datetime import datetime
from basecar import basecar
from soniccar import SonicCar
from sensorcar import SensorCar

'''Setzen der Konstanten für die Lenkwinkel und Abstand'''
WINKEL_LEICHT_LINKS = 67.5
WINKEL_MITTEL_LINKS = 56.25
WINKEL_MAX_LINKS = 45
WINKEL_LEICHT_RECHTS = 112.5
WINKEL_MITTEL_RECHTS = 123.75
WINKEL_MAX_RECHTS = 135
WINKEL_GERADEAUS = 90

# WINKEL_MAX_LINKS = 45
# WINKEL_MITTEL_LINKS = 60
# WINKEL_LEICHT_LINKS = 75
# WINKEL_GERADEAUS = 90
# WINKEL_LEICHT_RECHTS = 105
# WINKEL_MITTEL_RECHTS = 120
# WINKEL_MAX_RECHTS = 135

distance = 0
stop_event = threading.Event()

# stop = False

# def input_listener():
#     global stop
#     input("Drücke ENTER, um das Auto anzuhalten!\n")
#     stop = True


'''Definition der Datei für die Messdaten'''

DATEINAME = "messdaten.csv"
SPALTEN = ["Zeit", "Geschwindigkeit", "Fahrtrichtung", "Lenkwinkel", "Abstand"]

# if not os.path.exists(DATEINAME):
#     with open(DATEINAME, mode="w", newline="", encoding="utf-8") as datei:
#         writer = csv.writer(datei, delimiter=",")
#         writer.writerow(SPALTEN)

'''Definition der Methode zur Speicherung der Daten für die Dash-App und Berechnung der KPIs'''

def save_data(speed, direction, steering_angle, distance):
    '''
    Args:
        speed (int): The speed of the car
        direction (int): The direction of the car
        steering_angle (int): The steering angle of the car
        distance (int): The distance to the obstacle


    Funktion zum Speichern der Messdaten in einer CSV-Datei.
    Die Funktion nimmt die aktuellen Werte für Geschwindigkeit, Fahrtrichtung, Lenkwinkel und Abstand als Parameter entgegen und speichert diese in einer CSV-Datei namens "messdaten.csv".
    Die CSV-Datei wird im Anhangsmodus geöffnet, sodass neue Daten an das Ende der Datei angehängt werden.
    Die Spaltenüberschriften werden nur einmalig beim ersten Aufruf der Funktion geschrieben.
    Die Funktion gibt ein Dictionary mit den gespeicherten Werten zurück.  
    '''
    
    zeit = datetime.now()
    with open(DATEINAME, mode="a", newline="", encoding="utf-8") as datei:
        writer = csv.writer(datei, delimiter=",")
        writer.writerow([zeit, speed, direction, steering_angle, distance])



    # with open("messdaten.csv", "a", newline="") as file:    
    #     fieldnames = ["Geschwindigkeit", "Fahrtrichtung", "Lenkwinkel", "Abstand"]
    #     writer = csv.DictWriter(file, fieldnames=fieldnames)
    #     writer.writerow({"Geschwindigkeit": speed, "Fahrtrichtung": direction, "Lenkwinkel": steering_angle, "Abstand": distance})
    
def calculate_data(start_time, end_time):
    '''
    Args:
        start_time: Startzeitpunkt von der Fahrt
        end_time: Endzeitpunkt von der Fahrt
        
    Funktion berechnet die gesamte Fahrtzeit von einem Durchgang und die gesamte Fahrtstrecke
    '''    
    
    driving_time = end_time - start_time

    df = pd.read_csv("messdaten.csv")
    mean_speed = abs(df["Geschwindigkeit"]).mean()
    min_speed = abs(df["Geschwindigkeit"]).min()
    max_speed = abs(df["Geschwindigkeit"]).max()
    print(mean_speed)

    

    total_distance = driving_time * mean_speed
    driving_distance = total_distance.item()
    print(driving_time)

    with open("fahrdaten.csv", mode="w", newline="", encoding="utf-8") as datei:
        writer = csv.writer(datei, delimiter=",")
        writer.writerow(["max_speed", "min_speed", "mean_speed", "driving_distance", "driving_time"])
        writer.writerow([max_speed, min_speed, mean_speed, driving_distance, driving_time])

    return driving_time, driving_distance


    

#@click.command()
#@click.option('--modus', '--m', type=int, default=None, help="Startet Test für Klasse direkt.")
def starte_fahrmodus(modus, stop_event):
    """Funtkion um den Fahrmodus auszuwählen und die entsprechenden Tests durchzuführen. 
    Die Funktion nimmt einen optionalen Parameter 'modus' entgegen, der den gewünschten Fahrmodus angibt. 
    Wenn kein Modus angegeben wird, wird der Benutzer zur Auswahl eines Modus aufgefordert. 
    Je nach gewähltem Modus werden unterschiedliche Fahrmanöver durchgeführt und die entsprechenden Daten aufgezeichnet. 
    Am Ende der Fahrt werden die gesammelten Daten berechnet und in einer CSV-Datei gespeichert.


    Args:
        modus (int): Der Modus kann vom Benutzer direkt über die Kommandozeile angegeben werden.
    Wenn kein Modus angegeben wird, wird der Benutzer zur Auswahl eines Modus aufgefordert.
    """
    print('-- AUSWAHL FAHRMODUS--------------------')
    modi = {
        0: '',
        1: 'Fahrmodus 1 - Vorwärts und Rückwärts',
        2: 'Fahrmodus 2 - Kreisfahrt mit maximalem Lenkwinkel',
        3: 'Fahrmodus 3 - Vorwärtsfahrt bis Hindernis',
        4: 'Fahrmodus 4 - Erkundungstour',
        5: 'Fahrmodus 5 - Linienverfolgung',
        6: 'Fahrmodus 6 - Erweiterte Linienverfolgung',
        7: 'Fahrmodus 7 - Erweiterte Linienverfolgung mit Hindernisserkennung'
    }

    data = []
    error = 0

    '''Öffnet die Datei "messdaten.csv"'''
    

    
    if not os.path.exists(DATEINAME):
        with open(DATEINAME, mode="w", newline="", encoding="utf-8") as datei:
            writer = csv.writer(datei, delimiter=",")
            writer.writerow(SPALTEN)

    else:
        with open(DATEINAME, mode="a", newline="", encoding="utf-8") as datei:
            writer = csv.writer(datei, delimiter=",")

    # with open("messdaten.csv", "a", newline="") as file:    
    #     fieldnames = ["Geschwindigkeit", "Fahrtrichtung", "Lenkwinkel", "Abstand"]
    #     writer = csv.DictWriter(file, fieldnames=fieldnames)
    #     writer.writeheader()

    '''Auswahlmenü für die Fahrmodus-Wahl'''
    if modus == None:
        print('--' * 20)
        print('Auswahl:')
        for m in modi.keys():
            if m == 0:
                continue
            print('{i} - {name}'.format(i=m, name=modi[m]))
        print('--' * 20)

    while modus == None:
        try:
            modus_list = list(modi.keys())
            modus = int(input('Wähle  (Andere Taste für Abbruch): ? '))
            modus = modus_list[modus]
            break
        except:
            print('Getroffene Auswahl nicht möglich.')
            quit()

    '''Definition von Modus 1: Fahrzeug fährt vorwärts, stoppt und fährt rückwärts'''
    ## Modus 1 ##
    if modus == 1:
        print('Das Fahrzeug fährt für 3sek vorwärts, stoppt dann 1sek und fährt wieder 3sek rückwärts')
        print("Fahrmodus 1 gestartet")

        car = basecar()

        try:
            # 3 Sekunden vorwärts
            car.drive(90, 40)

            if stop_event.wait(3):
                return

            # 1 Sekunde stoppen
            car.stop()

            if stop_event.wait(1):
                return

            # 3 Sekunden rückwärts
            car.drive(90, -40)

            if stop_event.wait(3):
                return

        finally:
            car.stop()
            print("Fahrmodus 1 beendet")

    '''Definition von Modus 2: Kreisfahrt'''
    if modus == 2:
        print('Erste Hälfte.')
        car = basecar()

        try:
            print("Fährt 1 Sekunde geradeaus vorwärts")
            car.drive(90, 40)
            
            if stop_event.wait(1):
                return
            
            car.stop()
    
            print("Fährt vorwärts 8 Sekunden mit maximalem Lenkwinkel im Uhrzeigersinn")
            car.drive(135, 40)
            if stop_event.wait(8):
                return
            car.stop()
            
            print("Fährt rückwärts 8 Sekunden mit maximalem Lenkwinkel im Gegenuhrzeigersinn")
            car.drive(speed=-40)
            if stop_event.wait(8):
                return
            car.stop()
            
            print("Fährt 1 Sekunde geradeaus rückwärts")
            car.drive(90, -40)
            if stop_event.wait(1):
                return
            car.stop()
        
            print('Zweite Hälfte.')

            print("Fährt 1 Sekunde geradeaus vorwärts")
            car.drive(90, 40)
            if stop_event.wait(1):
                return
            car.stop()
            
            print("Fährt vorwärts 8 Sekunden mit maximalem Lenkwinkel im Gegenuhrzeigersinn")
            car.drive(45, 40)
            if stop_event.wait(8):
                return
            car.stop()
            
            print("Fährt rückwärts 8 Sekunden mit maximalem Lenkwinkel im Gegenuhrzeigersinn")
            car.drive(speed=-40)
            if stop_event.wait(8):
                return
            car.stop()

            print("Fährt 1 Sekunde geradeaus rückwärts")
            car.drive(90, -40)
            if stop_event.wait(1):
                return
            car.stop()
        finally:
            car.stop()
            print("Fahrmodus 2 beendet")
        

    '''Definition von Fahrmodus 3: Fahrzeug fährt vorwärts bis Hindernis und stoppt'''
    if modus == 3:
        print('Vorwärtsfahrt bis Hindernis')
        car = SonicCar()
        start_time = time.time()
        print(f"start time: {start_time:.2f} seconds")

        # car.get_distance()
        # print (f"Distance: {car.get_distance()} cm")


        ### Versetz den der while-Schleife in eine Funktion, die aufgerufen wird, um die Vorwärtsfahrt zu starten.
        distance = car.get_distance()
        try:
            while (distance > 20 or distance < 0): # and not stop_event.is_set():
                car.drive(90, 40)
                if stop_event.wait(1):
                    return
                
                if distance < 0:
                    error += 1
                    if error > 3:
                            car.stop()
                            if stop_event.wait(1):
                             return
                    print(f" Error-Count: {error}")
                else:
                    error = 0
                    print (f"Distance: {distance} cm")

                save_data(car.speed, car.direction, car.steering_angle, distance)
                distance = car.get_distance()                           # Update distance
            print(f"Distance: {distance} cm")
            car.stop()

            save_data(car.speed, car.direction, car.steering_angle, distance)
            end_time = time.time()
            print(f"end time: {end_time:.2f} seconds")
            elapsed_time = end_time - start_time

            print(f"Elapsed time: {elapsed_time:.2f} seconds")
            print(calculate_data(start_time, end_time))

        finally:
            car.stop()
            print("Fahrmodus 3 beendet")


    '''Definition von Fahrmodus 4: Erkundungstour - Fahrzeug fährt mit zufälliger Geschwindigkeit und Lenkwinkel 
    und weicht Hindernissen durch Rückwärtfahren aus'''
    if modus == 4:
        print('Erkundungstour:')
        car = SonicCar()
        start_time = time.time()
        print(f"start time: {start_time:.2f} seconds")
        

        # threading.Thread(target=input_listener, daemon=True).start()

        ### Versetz den der while-Schleife in eine Funktion, die aufgerufen wird, um die Erkundungstour zu starten.
        
        try:
            while stop_event.is_set() == False:
                distance = car.get_distance()
                if distance > 20:                         # or car.get_distance() < 0:
                    random_angle = random.randint(45, 135)
                    random_speed = random.randint(20, 40)
                    car.drive(random_angle, random_speed)
                    print (f"Distance: {distance} cm")

                    # time.sleep(0.5)
                    
                    # if car.get_distance() < 0:
                    #     unit = "error"
                    # else:
                    #     unit = "cm"

                    error = 0

                elif distance < 0:
                    error +=1                   
                    if error > 3:
                        car.stop()
                        time.sleep(0.5)
                    print(f" Error-Count: {error}")

                else:
                    print("Hindernis erkannt")
                    car.stop()  
                    car.drive(135, -40)
                    time.sleep(3)

                save_data(car.speed, car.direction, car.steering_angle, distance)
                

        except KeyboardInterrupt:
            print("Programm gestoppt")
            
        finally:
            car.stop()
            car.steering_angle = 90
            end_time = time.time()
            print(f"end time: {end_time:.2f} seconds")
            elapsed_time = end_time - start_time
            print(f"Elapsed time: {elapsed_time:.2f} seconds")

            print(calculate_data(start_time, end_time))
                     
            print("Auto angehalten!")

    '''Definition von Fahrmodus 5: Fahrzeug folgt einer schwarzen Linie mit großem Kurvenradius'''
    if modus == 5:
        
        '''
        Beispiel
        read_digital Werte:         [0,   1, 1 , 0 , 0]
        Anordnung der IR-Sensoren   [-2, -1, 0,  1,  2]

        gewichteter Mittelwert aus ausgelesenen digitalen Werten mit der Anordnung der IR-Sensoren bilden
        Aus dem Beispiel g_mittelwert = [(-2)x0 + -1x1 +0.1 + 1x0 + 2x0)] / (0+1+1+0+0) = -1 / 2 = -0,5

        while read_digital Werte != [0,   1, 1 , 0 , 0]:
            for i to range data2
                lesen der data2[i]
                ermitteln den gewichteten Mittelwert
                if -2 <= g_mittelwert <= -1
                    Lenkwinkel stark nach links (max 45) lenken und fahren
                elif -1 < g_mittelwert < 0
                    Lenkwinkel leicht nach links (ca. 67.5) und fahren
                elif g_mittelwert = 0
                    Lenkwinkel 90 (geradeaus) und fahren
                elif 0 < g_mittelwert <= 1 
                    Leicht nach rechts (ca. 112.5) und fahren
                else 1 < g_mittelwert <= 2
                    Lenkwinkel stark nach rechts (max 135) und fahren
                else
                    Fehler catchen
        
        '''

        print('Linienverfolgung')
        car = SensorCar()
        start_time = time.time()
        print(f"start time: {start_time:.2f} seconds")

        referenz = car.get_refvalues        # Referenz aus config.json für IR-Sensoren
        car._infrared_sensor.set_references(referenz)
        
        print(car.g_mittelwert())
        # Festlegung der Anordnung der IR-Sensoren
        
        # print(data)

        stop = False
        print(stop)

        car.drive(WINKEL_GERADEAUS, 20)  
        counter = 0
        # distance = 1
        distance = car._sonic_car.get_distance()


        try:
                while stop_event.is_set() == False:
                    data = car.get_infrared_values
                    # print(stop)
                    # print(data)
                    # print(f"aktueller Mittelwert {car.g_mittelwert()}")        

                    # if -2 <= car.g_mittelwert() < -1:
                    #     car.drive(steering_angle=WINKEL_MAX_LINKS)
                    # elif -1 <= car.g_mittelwert() < 0:
                    #     car.drive(steering_angle=WINKEL_LEICHT_LINKS)
                    # elif car.g_mittelwert() == 0:
                    #     car.drive(steering_angle=WINKEL_GERADEAUS)
                    # elif 0 < car.g_mittelwert() <= 1 :
                    #     car.drive(steering_angle=WINKEL_LEICHT_RECHTS)
                    # elif 1 < car.g_mittelwert() <= 2:
                    #     car.drive(steering_angle=WINKEL_MAX_RECHTS)
                    # else:
                    #     print("Fehler")

                    mittelwert = car.g_mittelwert()
                    print(f"aktueller Mittelwert {mittelwert}")        

                    if mittelwert == -2:
                        car.drive(steering_angle=WINKEL_MAX_LINKS)
                    elif -2 < mittelwert <=-1:
                        car.drive(steering_angle=WINKEL_MITTEL_LINKS)
                    elif -1 < mittelwert <-0.3:
                        car.drive(steering_angle=WINKEL_LEICHT_LINKS)
                    elif -0.3 <= mittelwert <= 0.3:
                        car.drive(steering_angle=WINKEL_GERADEAUS)
                    elif 0.3 < mittelwert <= 1 :
                        car.drive(steering_angle=WINKEL_LEICHT_RECHTS)
                    elif 1 < mittelwert < 2:
                        car.drive(steering_angle=WINKEL_MITTEL_RECHTS)
                    elif mittelwert == 2:
                        car.drive(steering_angle=WINKEL_MAX_RECHTS)
                    else:
                        print("Fehler")

                    print(car.steering_angle)
                    if stop_event.wait(1):
                        return
                    # Erkennung Ende der Linie
                    if sum(data) == 0: 
                        counter += 1
                        if counter >= 5:
                            stop = True
                            print(stop)
                            car.stop()
                    else:
                        counter = 0
                    distance = car._sonic_car.get_distance()
                    save_data(car.speed, car.direction, car.steering_angle, distance)
        finally:
            car.stop()
            print("Fahrmodus 4 beendet")  
            

        end_time = time.time()
        print(f"end time: {end_time:.2f} seconds")
        elapsed_time = end_time - start_time
        print(f"Elapsed time: {elapsed_time:.2f} seconds")

        print(calculate_data(start_time, end_time))       
    
    '''Definition von Fahrmodus 6: Fahrzeug folgt einer schwarzen Linie mit geringen Kurvenradien und korrigiert Abweichungen von der Linie mit Rückwärtsfahren'''
    if modus == 6:

        '''
        Beispiel
        read_digital Werte:         [0,   1, 1 , 0 , 0]
        Anordnung der IR-Sensoren   [-2, -1, 0,  1,  2]

        gewichteter Mittelwert aus ausgelesenen digitalen Werten mit der Anordnung der IR-Sensoren bilden
        Aus dem Beispiel g_mittelwert = [(-2)x0 + -1x1 +0.1 + 1x0 + 2x0)] / (0+1+1+0+0) = -1 / 2 = -0,5

        while read_digital Werte != [0,   1, 1 , 0 , 0]:
            for i to range data2
                lesen der data2[i]
                ermitteln den gewichteten Mittelwert
                if -2 <= g_mittelwert <= -1
                    Lenkwinkel stark nach links (max 45) lenken und fahren
                elif -1 < g_mittelwert < 0
                    Lenkwinkel leicht nach links (ca. 67.5) und fahren
                elif g_mittelwert = 0
                    Lenkwinkel 90 (geradeaus) und fahren
                elif 0 < g_mittelwert <= 1 
                    Leicht nach rechts (ca. 112.5) und fahren
                else 1 < g_mittelwert <= 2
                    Lenkwinkel stark nach rechts (max 135) und fahren
                else
                    Fehler catchen
        
        '''

        print('Erweiterte Linienverfolgung')
        car = SensorCar()
        start_time = time.time()
        print(f"start time: {start_time:.2f} seconds")

        referenz = car.get_refvalues        # Referenz aus config.json für IR-Sensoren
        car._infrared_sensor.set_references(referenz)
        
        print(car.g_mittelwert())
        # Festlegung der Anordnung der IR-Sensoren
        

        # print(data)

        stop = False
        print(stop)
        SPEED = 25

        car.drive(WINKEL_GERADEAUS, SPEED)  
        counter = 0
        rueckwaerts = False
        # distance = 1
        distance = car._sonic_car.get_distance()
        

        try:
             while stop_event.is_set() == False:
                
                data = car.get_infrared_values
                print(data)
                # print(f"aktueller Mittelwert {car.g_mittelwert()}")        

                # if -2 <= car.g_mittelwert() < -1:
                #     car.drive(steering_angle=WINKEL_MAX_LINKS)
                # elif -1 <= car.g_mittelwert() < 0:
                #     car.drive(steering_angle=WINKEL_LEICHT_LINKS)
                # elif car.g_mittelwert() == 0:
                #     car.drive(steering_angle=WINKEL_GERADEAUS)
                # elif 0 < car.g_mittelwert() <= 1 :
                #     car.drive(steering_angle=WINKEL_LEICHT_RECHTS)
                # elif 1 < car.g_mittelwert() <= 2:
                #     car.drive(steering_angle=WINKEL_MAX_RECHTS)
                # else:
                #     print("Fehler")

                mittelwert = car.g_mittelwert()
                print(f"aktueller Mittelwert {mittelwert}")        

                if mittelwert == -2:
                    car.drive(steering_angle=WINKEL_MAX_LINKS)
                elif -2 < mittelwert <=-1:
                    car.drive(steering_angle=WINKEL_MITTEL_LINKS)
                elif -1 < mittelwert <-0.3:
                    car.drive(steering_angle=WINKEL_LEICHT_LINKS)
                elif -0.3 <= mittelwert <= 0.3:
                    car.drive(steering_angle=WINKEL_GERADEAUS)
                elif 0.3 < mittelwert <= 1 :
                    car.drive(steering_angle=WINKEL_LEICHT_RECHTS)
                elif 1 < mittelwert < 2:
                    car.drive(steering_angle=WINKEL_MITTEL_RECHTS)
                elif mittelwert == 2:
                    car.drive(steering_angle=WINKEL_MAX_RECHTS)
                else:
                    print("Fehler")

                print(car.steering_angle)
                if stop_event.wait(0.1):
                    return
                car.drive(speed=SPEED)
                distance = car._sonic_car.get_distance()
                save_data(car.speed, car.direction, car.steering_angle, distance)

                # Erkennung Ende der Linie
                if sum(data) == 0: 
                    counter += 1
                    print(counter)
                    if counter >= 3:
                        car.stop()
                        if stop_event.wait(0.5):
                            return

                        while abs(car.g_mittelwert()) > 1:
                                                    
                            # if not rueckwaerts:
                            #     if car.steering_angle == WINKEL_MAX_LINKS or car.steering_angle == WINKEL_LEICHT_LINKS:
                            #         car.drive(steering_angle=WINKEL_MAX_RECHTS)
                            #     elif car.steering_angle == WINKEL_MAX_RECHTS or car.steering_angle == WINKEL_LEICHT_RECHTS:
                            #         car.drive(steering_angle=WINKEL_MAX_LINKS)  

                            if not rueckwaerts:
                                if car.steering_angle == WINKEL_MAX_LINKS or car.steering_angle == WINKEL_MITTEL_LINKS or car.steering_angle == WINKEL_LEICHT_LINKS:
                                    car.drive(steering_angle=WINKEL_MAX_RECHTS)
                                elif car.steering_angle == WINKEL_MAX_RECHTS or car.steering_angle == WINKEL_MITTEL_RECHTS or car.steering_angle == WINKEL_LEICHT_RECHTS:
                                    car.drive(steering_angle=WINKEL_MAX_LINKS)  
                                print (f"Winkel rückwärts: {car.steering_angle}")

                            rueckwaerts = True
                            car.drive(speed=-SPEED)
                            if stop_event.wait(0.1):
                                return
                            distance = car._sonic_car.get_distance()
                            save_data(car.speed, car.direction, car.steering_angle, distance)
                        rueckwaerts = False
                        car.stop()
                        if stop_event.wait(0.5):
                            return
                        
                else:
                    counter = 0 
        
        except KeyboardInterrupt:
                print("Programm gestoppt")
                    
        finally:
            car.stop()
            car.steering_angle = 90
            end_time = time.time()
            print(f"end time: {end_time:.2f} seconds")
            elapsed_time = end_time - start_time
            print(f"Elapsed time: {elapsed_time:.2f} seconds")

            print(calculate_data(start_time, end_time))       
    
    
    
            
    '''Definition von Fahrmodus 7: Fahrzeug folgt einer schwarzen Linie mit geringen Kurvenradien und korrigiert Abweichungen von der Linie mit Rückwärtsfahren'''
    if modus == 7:

        '''
        Beispiel
        read_digital Werte:         [0,   1, 1 , 0 , 0]
        Anordnung der IR-Sensoren   [-2, -1, 0,  1,  2]

        gewichteter Mittelwert aus ausgelesenen digitalen Werten mit der Anordnung der IR-Sensoren bilden
        Aus dem Beispiel g_mittelwert = [(-2)x0 + -1x1 +0.1 + 1x0 + 2x0)] / (0+1+1+0+0) = -1 / 2 = -0,5

        while read_digital Werte != [0,   1, 1 , 0 , 0]:
            for i to range data2
                lesen der data2[i]
                ermitteln den gewichteten Mittelwert
                if -2 <= g_mittelwert <= -1
                    Lenkwinkel stark nach links (max 45) lenken und fahren
                elif -1 < g_mittelwert < 0
                    Lenkwinkel leicht nach links (ca. 67.5) und fahren
                elif g_mittelwert = 0
                    Lenkwinkel 90 (geradeaus) und fahren
                elif 0 < g_mittelwert <= 1 
                    Leicht nach rechts (ca. 112.5) und fahren
                else 1 < g_mittelwert <= 2
                    Lenkwinkel stark nach rechts (max 135) und fahren
                else
                    Fehler catchen
        
        '''

        print('Erweiterte Linienverfolgung mit Hindernisserkennung')
        car = SensorCar()
        start_time = time.time()
        print(f"start time: {start_time:.2f} seconds")

        referenz = car.get_refvalues        # Referenz aus config.json für IR-Sensoren
        car._infrared_sensor.set_references(referenz)
        
        print(car.g_mittelwert())

        

        SPEED = 20

        car.drive(WINKEL_GERADEAUS, SPEED)  
        counter = 0
        rueckwaerts = False
        # distance = 1
        distance = car._sonic_car.get_distance()
        print(f"Distance: {distance} cm")

        try:
            while distance > 20 or distance < 0:
                
                data = car.get_infrared_values
                print(data)
                mittelwert = car.g_mittelwert()
                print(f"aktueller Mittelwert {mittelwert}")        

                if mittelwert == -2:
                    car.drive(steering_angle=WINKEL_MAX_LINKS)
                elif -2 < mittelwert <=-1:
                    car.drive(steering_angle=WINKEL_MITTEL_LINKS)
                elif -1 < mittelwert <-0.3:
                    car.drive(steering_angle=WINKEL_LEICHT_LINKS)
                elif -0.3 <= mittelwert <= 0.3:
                    car.drive(steering_angle=WINKEL_GERADEAUS)
                elif 0.3 < mittelwert <= 1 :
                    car.drive(steering_angle=WINKEL_LEICHT_RECHTS)
                elif 1 < mittelwert < 2:
                    car.drive(steering_angle=WINKEL_MITTEL_RECHTS)
                elif mittelwert == 2:
                    car.drive(steering_angle=WINKEL_MAX_RECHTS)
                else:
                    print("Fehler")

                if distance < 0:
                    error += 1
                    if error > 10:
                            car.stop()
                            if stop_event.wait(0.5):
                                return
                    print(f" Error-Count: {error}")
                else:
                    error = 0
                    print (f"Distance: {distance} cm")

                if stop_event.wait(0.01):
                    return
                car.drive(speed=SPEED)
                distance = car._sonic_car.get_distance()
                save_data(car.speed, car.direction, car.steering_angle, distance)

                # Erkennung Ende der Linie
                if sum(data) == 0: 
                    counter += 1
                    print(counter)
                    if counter >= 3:
                        car.stop()
                        if stop_event.wait(0.5):
                             return

                        while abs(mittelwert) > 1:
                                                    
                            if not rueckwaerts:
                                if car.steering_angle == WINKEL_MAX_LINKS or car.steering_angle == WINKEL_MITTEL_LINKS or car.steering_angle == WINKEL_LEICHT_LINKS:
                                    car.drive(steering_angle=WINKEL_MAX_RECHTS)
                                elif car.steering_angle == WINKEL_MAX_RECHTS or car.steering_angle == WINKEL_MITTEL_RECHTS or car.steering_angle == WINKEL_LEICHT_RECHTS:
                                    car.drive(steering_angle=WINKEL_MAX_LINKS)  
                                print (f"Winkel rückwärts: {car.steering_angle}")
                            rueckwaerts = True
                            car.drive(speed=-SPEED)
                            if stop_event.wait(0.1):
                                return
                            distance = car._sonic_car.get_distance()
                            save_data(car.speed, car.direction, car.steering_angle, distance)
                            mittelwert = car.g_mittelwert()
                        rueckwaerts = False
                        car.stop()
                        time.sleep(0.5)
                        
                else:
                    counter = 0 
        
        except KeyboardInterrupt:
                print("Programm gestoppt")
                    
        finally:
            car.stop()
            car.steering_angle = 90
            print (f"Hindernis erkannt. Distance: {distance} cm")
            end_time = time.time()
            print(f"end time: {end_time:.2f} seconds")
            elapsed_time = end_time - start_time
            print(f"Elapsed time: {elapsed_time:.2f} seconds") 
                       
            print(calculate_data(start_time, end_time))  
                 
            
@click.command()
@click.option('--modus', '--m', type=int, default=None)
def main(modus):

    stop_event = threading.Event()

    starte_fahrmodus(modus, stop_event)


if __name__ == '__main__':
    main()