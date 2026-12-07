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

""" 
MODULO 1 — Gestione delle Categorie
Obiettivo: Consentire all’utente di definire le categorie di spesa (ad es. Alimentari, Trasporti).

Elaborazione
    - Lettura del nome della categoria
    - Verifica che il nome non sia vuoto
    - Controllo dell’esistenza della categoria (SQL SELECT)
    - Inserimento della categoria se valida (SQL INSERT)
"""

def vecchio_inserisci_categoria():
    # - Lettura del nome della categoria
    nome = input("inserisci il nome della categoria: ")
    
    # if nome == "" or len(nome) == 0 or len(nome.strip()) == 0:
    # - Verifica che il nome non sia vuoto
    if len(nome.strip()) != 0:
        # - Controllo dell’esistenza della categoria (SQL SELECT) [se è presente non è valido]
        
        """SELECT campi \
        FROM tabella \
        WHERE """
        
        ###########################   PRIMO ESEMPIO, PRENDO TUTTI I NOMI   ##############################
        #lista_categorie = "SELECT nome FROM Categoria"
        
        lista_categorie = [{"nome": "Alimentari"}, {"nome": "Trasporti"}]
        
        # DIVERSI MODI PER FARE UN FOR
        """ for categoria in lista_categorie:
            print(f"categoria: {categoria}")
        
        for i in range(len(lista_categorie)):
            categoria = lista_categorie[i]
            print(f"categoria: {categoria}")
        
        for i, categoria in enumerate(lista_categorie):
            print(f"categoria: {categoria}") """
        
        # CONTEGGIO PER VERIFICARE 
        """ conta_ripetizioni = 0
        for categoria in lista_categorie:
            if categoria["nome"] == nome:
                conta_ripetizioni += 1
                print("il nome è ripetuto")
        
        if conta_ripetizioni == 0:
            print("il nome è unico") """
        
        e_duplicato = False
        for categoria in lista_categorie:
            if categoria["nome"] == nome:
                e_duplicato = True
        
        # - Inserimento della categoria se valida (SQL INSERT)
        if not e_duplicato:
            print(f"INSERT INTO Categoria (nome) VALUES ({nome})")
        
        else:
            print("Il nome è già presente")
        
        ###########################   SECONDO ESEMPIO, PRENDO SOLO LE RIGHE CON LO STESSO NOME   ##############################
        """ lista_categorie = f"SELECT nome FROM Categoria WHERE nome = '{nome}'"
        
        if len(lista_categorie) == 0:
            # - Inserimento della categoria se valida (SQL INSERT)
            print(f"INSERT INTO Categoria (nome) VALUES ({nome})")
        else:
            print("Il nome è già presente") """
            
        
    else:
        print("Il nome inserito è vuoto")
 
def controllo_categoria_caso_1(nome):
    #lista_categorie = "SELECT nome FROM Categoria"
    lista_categorie = [{"nome": "Alimentari"}, {"nome": "Trasporti"}]

    e_duplicato = False
    for categoria in lista_categorie:
        if categoria["nome"] == nome:
            e_duplicato = True
    
    return e_duplicato

def controllo_categoria_caso_2(nome):
    #lista_categorie = f"SELECT nome FROM Categoria WHERE nome = '{nome}'"
    lista_categorie = []

    if len(lista_categorie) == 0:
        return False
    else:
        return True
    # OPPURE
    return len(lista_categorie) != 0

def inserisci_categoria():
    # - Lettura del nome della categoria
    nome = input("inserisci il nome della categoria: ")
    
    # if nome == "" or len(nome) == 0 or len(nome.strip()) == 0:
    # - Verifica che il nome non sia vuoto
    if len(nome.strip()) != 0:
        # - Controllo dell’esistenza della categoria (SQL SELECT) [se è presente non è valido]
        
        ###########################   PRIMO ESEMPIO, PRENDO TUTTI I NOMI   ##############################
        e_duplicato = controllo_categoria_caso_1(nome)
        
        ###########################   SECONDO ESEMPIO, PRENDO SOLO LE RIGHE CON LO STESSO NOME   ##############################
        e_duplicato = controllo_categoria_caso_2(nome)
        
        #######
        
        # - Inserimento della categoria se valida (SQL INSERT)
        if not e_duplicato:
            print(f"INSERT INTO Categoria (nome) VALUES ({nome})")
        else:
            print("Il nome è già presente")
            
        
    else:
        print("Il nome inserito è vuoto")
        
    
    

print("Benvenuto al: PROGETTO FINALE DI PROGRAMMAZIONE: SISTEMA DI GESTIONE DELLE SPESE PERSONALI E DEL BUDGET")

in_esecuzione = True

while(in_esecuzione):
    print("-------------------------")
    print("SISTEMA SPESE PERSONALI")
    print("-------------------------")
    print("1. Gestione Categorie")
    print("2. Inserisci Spesa")
    print("3. Definisci Budget Mensile")
    print("4. Visualizza Report")
    print("5. Esci")
    print("-------------")
    scelta = input("Inserisci la tua scelta: ")

    if scelta == "1":
        inserisci_categoria()
    elif scelta == "2":
        print("Inserisci Spesa")
    elif scelta == "3":
        print("Definisci Budget Mensile")
    elif scelta == "4":
        print("Visualizza Report")
    elif scelta == "5":
        in_esecuzione = False
    else:
        print("Scelta non valida. Riprovare.")
    
    print("\n\n")
