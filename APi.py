import requests
#import random
import html

url = "https://opentdb.com/api.php?amount=10&type=boolean"
response = requests.get (url)
daten = response.json()

if daten["response_code"] == 0:
    quiz = daten["results"]

    for bob in quiz:
        kategorie = html.unescape(bob["category"])
        text = html.unescape(bob["question"])
        #richtig = html.unescape(frage["correct_answer"])
        #falsch = [html.unescape(antwort) for antwort in frage ["incorrect_answers"]]
    
        print(kategorie)
        print(text)    
else:
    print(response.text)



