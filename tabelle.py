import sqlite3
connection = sqlite3.connect('BrainBusters.db')
cursor = connection.cursor()

command1 = """CREATE TABLE IF NOT EXISTS fragen
(Fragen PRIMARY KEY, antworten_falsch,
antwort_richtig)"""
cursor.execute(command1)

#cursor.execute INSERT INTO fragen VALUES ('Quest')


#cursor.execute("INSERT INTO antworten_falsch('Falsch')")
#cursor.execute("INSERT INTO antworten_richtig('Richtig')")

#cursor.execute("SELECT * FROM fragen")
cursor.execute("pragma table_info(fragen)")
results = cursor.fetchall()
print(results)
