print ("Wilkommen bei BrainBuster")
Player_1 = input("Name vom Spieler_1:")
Player_2 = input("Name von Spieler_2:")
print ("Wilkommen" ,Player_1, "und" ,Player_2) # das und als string damit und da steht
print ("Spiel Startet in: ")

import time  # Modul für Zeitfunktionen
countdown_start = 3  # zeit Startet bei 3 

for sekunde in range(countdown_start, 0, -1): #for=startet Schleife|Sekunde= Variable die jedem den durchlauf einen neuen wert bekommt|Range = erstellt Zahlen Reihenfolge|countdown_start | 0 = endgrenze| -1= Zählt runter|
    print(sekunde)       # Aktuelle Sekunde ausgeben
    time.sleep(1)        # 1 Sekunde warten

print("Es geht los!")    #er sagt es geht los

print ("Frage an",Player_1,"Was ist die Hauptstadt von Spanien") 
Player_1 = input ("Antwort")
print ("Frage an", Player_2,"Was ist 1x1")
Player_2 = input ("Antwort")

import shelve #Shelve Speichert daten
def update_score(new_score): # Erstellt eine Funktion mit namen update_score | new_score ist die neu erreicht punktzahl
    with shelve.open("score_db") as db: #Öffnet die Datenbank score_db|db ist der Zugriff auf die Datenbank|with sorgt dafür das sie danach automatisch geschlossen wird.
        scores = db.get("scores", [])# Holt die gespeicherten Highscores| Falls keine Existeiren wird eine Leere Liste anhand von [] erstellt
        scores.append(new_score) #Fügt neuen Highscore hinzu
        scores.sort(reverse=True) # Sortiert die Punkte nach Hoch-> Niedrig
        db["scores"] = scores #Speichert aktuelle Liste dauerhaft auf Datenbank
punkte=0

for runde in range(1,6):
    if runde <=0:
        punkte = punkte +2
        print (f"Nach Runde {runde}: {punkte} Punkte")