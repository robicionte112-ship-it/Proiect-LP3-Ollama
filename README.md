Pentru ca programul sa functioneze, prima data trebuie sa instalati: 
  1. Ollama ('requirements.txt)
  2. Model care sa citeasca pozele din folderul respectiv, adica moondream.

Acesta se instaleaza folosind comanda: 'ollama run moondream:latest'

In fisierul 'folder_poze' se gasesc pozele care sunt oferite modelului pentru a primi un feedback. Puteti schimba cu pozele la care doriti feedback

Feedback-ul generat se gasescte in fisierul 'Raspuns.json' unde raspunsurile sunt salvate in fisierul json,fiecare poza avand prorpiul feedback si numele acesteia
