import requests # importiert Requests zum Kommunizieren mit API etc zeile 18-20
import html # Wandelt HTML-Sonderzeichen in normalen Text um
import time  # Modul für Zeitfunktionen
 
print ("Wilkommen bei BrainBuster")
Player_1 = input("Name vom Spieler 1:")
Player_2 = input("Name von Spieler 2:")
print ("Wilkommen" ,Player_1, "und" ,Player_2) 
print ("Spiel Startet in: ")

countdown_start = 3  # zeit Startet bei 3
for sekunde in range(countdown_start, 0, -1): #Sekunde= Variable die sich ändert|Range = Zahlen Reihenfolge| 0 =ende| -1= Zählt runter|
    print(sekunde)       # Aktuelle Sekunde ausgeben
    time.sleep(1)        # 1 Sekunde warten

url = "https://opentdb.com/api.php?amount=3&type=boolean" #API Zugang
response = requests.get (url) #anfrage auf API
daten = response.json() # aus json daten Python Daten machen

punkte_Player_1 = 0   # Anfangs Punkte 2 des Spieler 1
punkte_Player_2 = 0   # Anfangs punkte des spieler 2

if daten["response_code"] == 0: #Überprüft, ob die API erfolgreich geantwortet hat.
    quiz = daten["results"] # quiz ergebniss

    for frage in quiz: # gehe jede frage im quiz durch 
        kategorie = html.unescape(frage["category"]) # zieht die Kategorie aus der API ( frage nur Variable)
        text = html.unescape(frage["question"]) #zieht den Text der Frage 
        richtig = html.unescape(frage["correct_answer"]) # Zieht die Korrekte antwort
        falsch = [html.unescape(antwort) for antwort in frage ["incorrect_answers"]] # Holt alle falschen Antworten, wandelt HTML-Codes um und speichert als Liste.
        antworten = falsch + [richtig] # Fügt richtige antwort zu den Falschen hinzu
        
        print(kategorie) # Spruckt die Kategorie aus
        print(text) #gibt den text der frage aus
        for nr, option in enumerate(antworten, start=1):# Nummeriert die Antworten und gibt sie einzeln aus.|nr Nummeriert die antwort| enumerate numeriert die fragen|
            print(nr, option) # gibt die nummern und option( text der frage) aus|
        antwort_Player_1 = input(Player_1 + ", Deine Antwort?: ") # macht das man was eingeben soll ins feld Deine antwort
        antwort_Player_2 = input(Player_2 + ", Deine Antwort?: ") # macht das man was eingeben soll ins feld Deine antwort
        if antwort_Player_1.lower() == richtig.lower(): # lower für egal ob man True/true/false/False Schreibt
            punkte_Player_1 += 1 # wenn richtig +1 Punkt

        if antwort_Player_2.lower() == richtig.lower(): # lower macht das er die antowrt automatisch klein schreibt
            punkte_Player_2 += 1
        
        print("Punktestand nach dieser Frage:") # spuckt den text aus 
        print(Player_1, ":", punkte_Player_1, "Punkte") # Spuckt die Punkte aus von spielr 1
        print(Player_2, ":", punkte_Player_2, "Punkte") # Spuckt die Punkte aus von spieler 2
        print("-------------------------") # macht Striche um Fragen von einander zu Trennen
        # Alles inderhalb der for schleife so das es nach jedem Durchlauf angezeigt wird

else: # sonst schleife
    print(response.text) # Für Fehler meldungen falls was falsch läuft bei API


print ("SPIEL ENDE ") # wenn alle Fragen durch sind sagt der Spiel ende
print ("Punkte von", Player_1 , ":", punkte_Player_1) # Endstand von Spieler 1
print ("Punkte von", Player_2 , ":", punkte_Player_2) # Endstand von Spieler 1

