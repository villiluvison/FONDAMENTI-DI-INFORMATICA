""" 
Il menu deve essere implementato utilizzando:

cout (output)

cin (input)

switch (selezione)

Un ciclo iterativo per ripetere il menu fino all’uscita

Struttura del Menu Principale

-------------------------
 SISTEMA SPESE PERSONALI
-------------------------
1. Gestione Categorie
2. Inserisci Spesa
3. Definisci Budget Mensile
4. Visualizza Report
5. Esci
-------------------------
Inserisci la tua scelta:

 

5. Logica del Menu (Elaborazione)
Logica di funzionamento

Lettura della scelta dell’utente
Selezione del caso tramite switch
Esecuzione del modulo corrispondente
Ritorno al menu principale, salvo scelta di uscita
Se la scelta non è compresa tra 1 e 5, il programma deve visualizzare: Scelta non valida. Riprovare.
"""

print("-------------------------\n\
 SISTEMA SPESE PERSONALI\n\
-------------------------\n\
1. Gestione Categorie\n\
2. Inserisci Spesa\n\
3. Definisci Budget Mensile\n\
4. Visualizza Report\n\
5. Esci\n\
-------------")
scelta = input("Inserisci la tua scelta: ")

if scelta == "1":
    print("Gestione Categorie")
elif scelta == "2":
    print("Inserisci Spesa")
elif scelta == "3":
    print("Definisci Budget Mensile")
elif scelta == "4":
    print("Visualizza Report")
elif scelta == "5":
    print("Esci")
else:
    print("Scelta non valida. Riprovare.")
