from pathlib import Path

import ollama
from ollama import chat
import json

""""
informatii preluate:
https://www.kdnuggets.com/ollama-tutorial-running-llms-locally-made-super-simple
codul de mai jos a fost preluat de la aceasta sursa: 
https://github.com/ollama/ollama (1)
"""


def ollama_functioneaza():
   """
   functie care verifica daca ollama functioneaza sau nu
   :return:
   """

   try:
      ollama.list()
      return True
   except:
      return False

if ollama_functioneaza():
   print('Ollama functioneaza')
else:
   print('Ollama nu functioneaza')


folder_imagini= Path(r"C:\Users\User\OneDrive\Desktop\proiect lp3")  #folderul unde se gasesc pozele,inspirat/copiat din (1)

i=0 # adaugam incrementare pentru a stii ordinea pozele, folosit mai mult pentru afisare


try:

   """
   generarea efectiva a recenziilor daca nu exista exceptii
   """

   print('Incepe procesul\n')    # pentru a sti in ce stadiu ne aflam
   with open('Raspunsuri.json', 'w') as f:
      f.write(json.dumps({'Am creat noul fisier':''}))   # pentru a crea noile raspunsuri +  aestetic

   # (1) inceput

   for poza in folder_imagini.glob('*.jpg'):    # parcurgem toate pozele din fisier
      i+=1  #incrementare,folosit doar pentru a sti numarul pozei la care ne aflam
      """
      sursa: 
      https://docs.ollama.com/capabilities/vision
      https://github.com/ollama/ollama-python
      """
      response = chat(
         model='moondream:latest',
         messages=[
            {
               'role': 'user',
               'content': 'You are a pirate. Respond only in pirate speak. What is in this image and  Give me feedback and some blody suggestions.',
               'images': [poza.absolute()],
            }
         ],
      )

      # (1) final
      with open('Raspunsuri.json', 'a') as f:
         """
         Am ales 'a' deoarece pentru fiecare poza dorim sa adaugam raspunsul urmator. Avem la inceputul codului un 'w' 
         ca sa afisam la fiecare rulare raspunsul curent de la rulare, fara istoricul precedent
         
         sursa: 
         https://medium.com/virtual-campus/operatii-cu-fisiere-in-limbajul-python-4a8dee52cbcb
         https://www.w3schools.com/python/python_json.asp
         """
         f.write(json.dumps({f'Numele pozei {i}':f"{poza.name}",'Raspuns LLM':response.message.content})+'\n')

except Exception as e:
   print(f'Avem urmatoarea eroare: {e}')

else: print('Procesul a fost finalizat cu succes')
