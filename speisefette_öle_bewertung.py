# Konstanten
KRITERIEN = ["CO2-Ausstoß", "Wasserverbrausch", "Flächenbedarf", "Transportweg"]
ABZUG = 5 # Punktabzug, wenn ein Öl kein Nachhaltigkeitssiegel hat

def frage_fett():
    # Fragt alle Daten zu einem Öl ab und gibt sie als Dictionary zurück.
    name = input("\nName des Fettes/Öls: ")
    fett = {"name": name} # speichert Paare aus Schlüssel und Wert
    
    for i in range(len(KRITERIEN)): # In einer Schleife wie for i in range(5): steht i für den aktuellen Durchlauf (beginnend bei 0, also 0, 1, 2, 3, 4)
        kriterium = KRITERIEN[i] # Eine Liste
        wert = float(input(f"  {kriterium} (0 bis 10): ")) # In der "{}" wird durch den Wert der Variable ersetzt 
        while wert < 0 or wert > 10:
            print("  Fehler: die Note muss zwischen 0 und 10 liegen.")
            wert = float(input(f"  {kriterium} (0 bis 10): ")) 
        fett[kriterium] = wert # hinzufügen von neuen Paaren

    siegel = input("  Nachhaltigkeitssiegel vorhanden? (ja/nein): ")
    fett["siegel"] = (siegel == "ja")
    return fett

def berechne_score(fett): # Hier wird aus den einzelnen Bewertungen eine Gesamtnote errechnet (Funktion)
    # Summe aller Noten, bei fehlendem Siegel wird ABZUG abgezogen.
    score = 0
    for i in range(len(KRITERIEN)):
        score = score + fett[KRITERIEN[i]]
    if fett["siegel"] == False:
        score = score - ABZUG
    return score

def gib_empfehlung(ergebnisse):
    # Gibt dem Sieger, eine Begründung und bis zu zwei Alternativen aus.
    sieger, sieger_score = ergebnisse[0]
    schlechteste = KRITERIEN[0]
    beste = KRITERIEN[0]
    for i in range(1, len(KRITERIEN)):
        kriterium = KRITERIEN[i]
        if sieger[kriterium] > sieger[beste]:
            beste = kriterium
        if sieger[kriterium] < sieger[schlechteste]:
            schlechteste = kriterium

    print("\n===== Empfehlung =====")
    print(f"Am nachhaltigsten: {sieger['name']} ({sieger_score} Punkte)")
    print("Begründung:")
    print(f"  - Stärkstes Kriterium: {beste} (Note {sieger[beste]})")
    print(f"  - Schwächstes Kriterium: {schlechteste} (Note {sieger[schlechteste]})")
    if sieger["siegel"]:
        print("  - Es hat ein Nachhaltigkeitssiegel.")
    else:
        print(f"  - Es hat kein Siegel (Abzug von {ABZUG} Punkten).")
 
    # Alternativen: Platz 2 und 3 (soweit vorhanden)
    letzter = min(3, len(ergebnisse))
    if letzter > 1:
        print("Alternativen:")
    for i in range(1, letzter):
        fett, score = ergebnisse[i]
        print(f"  - {fett['name']} ({score} Punkte)")

 # ---------------- Hauptprogramm ----------------
 
# Phase 1: Daten abfragen (fußgesteuerte Schleife: läuft mindestens einmal)
daten = []
while True:
    fett = frage_fett()
    daten.append(fett)
    weiter = input("\nWeiteres Öl eingeben? (ja/nein): ")
    if weiter != "ja":
        break
 
# Phase 2: Auswerten
ergebnisse = []
for i in range(len(daten)):
    fett = daten[i]
    score = berechne_score(fett)
    ergebnisse.append((fett, score))
ergebnisse.sort(key=lambda paar: paar[1], reverse=True)  # beste zuerst
 
# Phase 3: Ausgeben
gib_empfehlung(ergebnisse)
 
        