# Informatik-Python-Projekt

## Struktugramme
---------------------------
Hier sind alle für das Programm verwendeten Programme zu sehen
### Haubtprogramm:
![alt text](hauptprogramm_struktog.png)
[Als datei hier klicken](hauptprogramm_struktog.json)

---------------------------
### Funktionsblock: 
#### Frage nach dem Fett:
![alt text](frage_fett_struktog.png)
[Als datei hier klicken](frage_fett_struktog.json)

---------------------------
#### Berechnen der Bewertung
![alt text](berechne_score_struktog.png)
[Als datei hier klicken](berechne_score_struktog.json)

---------------------------
#### Ausgabe der Empfehlung
![alt text](gib_empfehlung_struktog.png)
[Als datei hier klicken](gib_empfehlung_struktog.json)

---------------------------

# 📘 Programm-Protokoll: Nachhaltigkeitsbewertung von Speisefetten und -ölen

> **Ziel des Programms:** Mehrere Speisefette oder Speiseöle werden nach Umweltkriterien bewertet. Das Ergebnis mit der höchsten Punktzahl gilt als nachhaltigste Empfehlung.

## 🧭 Schnelle Übersicht

```mermaid
flowchart TD
    A["🔤 Name eingeben"] --> B["📊 Vier Kriterien bewerten"]
    B --> C["🏷️ Siegel prüfen"]
    C --> D{"➕ Weiteres Öl?"}
    D -->|Ja| A
    D -->|Nein| E["🧮 Gesamtpunktzahl berechnen"]
    E --> F["📈 Ergebnisse absteigend sortieren"]
    F --> G["🏆 Sieger und Alternativen ausgeben"]
```

| Symbol | Bedeutung |
|:---:|---|
| 🔤 | Textdaten werden eingegeben |
| 📊 | Umweltkriterien erhalten eine Note |
| 🏷️ | Informationen zum Nachhaltigkeitssiegel werden erfasst |
| 🧮 | Alle Noten werden zusammengezählt |
| 🏆 | Das beste Produkt wird empfohlen |

---

## 1️⃣ Allgemeine Einstellungen

Am Anfang werden zwei feste Vorgaben festgelegt:

```python
KRITERIEN = ["CO2-Ausstoß", "Wasserverbrausch", "Flächenbedarf", "Transportweg"]
ABZUG = 5
```

### Bewertungskriterien

| Nummer | Kriterium | Bedeutung |
|---:|---|---|
| 1 | CO2-Ausstoß | Wie viel klimaschädliches CO₂ entsteht? |
| 2 | Wasserverbrauch | Wie viel Wasser wird benötigt? |
| 3 | Flächenbedarf | Wie viel Landfläche wird benötigt? |
| 4 | Transportweg | Wie weit muss das Produkt transportiert werden? |

> ⚠️ Im Programm steht die Schreibweise `Wasserverbrausch`.

Jedes Kriterium wird mit einer Note von **0 bis 10** bewertet:

```text
0  = sehr schlecht     5  = mittelmäßig     10 = sehr gut
```

`ABZUG = 5` bedeutet: Ohne Nachhaltigkeitssiegel werden fünf Punkte abgezogen.

---

## 2️⃣ Daten zu einem Produkt erfassen: `frage_fett()`

Die Funktion [fragt die Benutzerdaten ab](speisefette_öle_bewertung.py) und gibt sie als Dictionary zurück.

```mermaid
flowchart LR
    A["📥 Funktion aufrufen"] --> B["🔤 Name eingeben"]
    B --> C["📊 Kriterium 1 fragen"]
    C --> D["🔁 Weiter mit Kriterium 2–4"]
    D --> E["🏷️ Siegel abfragen"]
    E --> F["📦 Dictionary zurückgeben"]
```

### 🔤 Name eingeben

```python
name = input("\nName des Fettes/Öls: ")
fett = {"name": name}
```

Ein **Dictionary** ist eine Sammlung von Schlüssel-Wert-Paaren:

| Schlüssel | Beispielwert |
|---|---|
| `name` | `Olivenöl` |
| `CO2-Ausstoß` | `8.0` |
| `Wasserverbrausch` | `7.0` |
| `Flächenbedarf` | `9.0` |
| `Transportweg` | `6.0` |
| `siegel` | `True` |

Das gleiche Produkt wird intern so gespeichert:

```python
{
    "name": "Olivenöl",
    "CO2-Ausstoß": 8.0,
    "Wasserverbrausch": 7.0,
    "Flächenbedarf": 9.0,
    "Transportweg": 6.0,
    "siegel": True
}
```

### 📊 Schleife für die vier Noten

```python
for i in range(len(KRITERIEN)):
```

Diese Schleife läuft genau viermal:

```text
Durchlauf 1 → CO2-Ausstoß
Durchlauf 2 → Wasserverbrausch
Durchlauf 3 → Flächenbedarf
Durchlauf 4 → Transportweg
```

Mit `KRITERIEN[i]` wird jeweils das aktuelle Kriterium ausgewählt:

| `i` | `KRITERIEN[i]` |
|---:|---|
| 0 | CO2-Ausstoß |
| 1 | Wasserverbrausch |
| 2 | Flächenbedarf |
| 3 | Transportweg |

### ✅ Eingabe kontrollieren

```python
wert = float(input(f"  {kriterium} (0 bis 10): "))

while wert < 0 or wert > 10:
    print("  Fehler: die Note muss zwischen 0 und 10 liegen.")
    wert = float(input(f"  {kriterium} (0 bis 10): "))
```

Die Wertangabe wird mit `float()` in eine Dezimalzahl umgewandelt. Danach prüft das Programm:

- Ist die Note **kleiner als 0**? → Wiederholung
- Ist die Note **größer als 10**? → Wiederholung
- Liegt die Note zwischen 0 und 10? → Eingabe wird akzeptiert

```mermaid
flowchart TD
    A["Note eingeben"] --> B{"Zwischen 0 und 10?"}
    B -->|Ja| C["Note speichern"]
    B -->|Nein| D["❌ Fehlermeldung"]
    D --> A
```

Die gültige Note wird in das Dictionary geschrieben:

```python
fett[kriterium] = wert
```

### 🏷️ Nachhaltigkeitssiegel prüfen

```python
siegel = input("  Nachhaltigkeitssiegel vorhanden? (ja/nein): ")
fett["siegel"] = (siegel == "ja")
```

Der Vergleich `siegel == "ja"` ergibt einen Wahrheitswert:

- `True` = es wurde `ja` eingegeben
- `False` = es wurde etwas anderes eingegeben

Am Ende gibt die Funktion das vollständige Produkt-Dictionary mit `return fett` zurück.

---

## 3️⃣ Gesamtpunktzahl berechnen: `berechne_score()`

Diese Funktion [berechnet die Gesamtbewertung](speisefette_öle_bewertung.py).

```mermaid
flowchart TD
    A["📦 Produkt-Dictionary"] --> B["0 als Startpunktzahl"]
    B --> C["Alle vier Kriterien addieren"]
    C --> D{"Gibt es ein Siegel?"}
    D -->|Ja| E["Punktzahl bleibt gleich"]
    D -->|Nein| F["5 Punkte abziehen"]
    E --> G["Gesamtpunktzahl zurückgeben"]
    F --> G
```

```python
score = 0
for i in range(len(KRITERIEN)):
    score = score + fett[KRITERIEN[i]]
```

Die vier Werte werden nacheinander addiert:

| Schritt | Rechenoperation | Zwischenergebnis |
|---:|---|---:|
| Start | `0` | 0 |
| 1 | `+ CO2-Ausstoß` | 8 |
| 2 | `+ Wasserverbrausch` | 15 |
| 3 | `+ Flächenbedarf` | 24 |
| 4 | `+ Transportweg` | 30 |

Danach wird der Siegelabzug geprüft:

```python
if fett["siegel"] == False:
    score = score - ABZUG
```

### 🧮 Punktzahl am Beispiel

```text
CO2-Ausstoß:       8 Punkte
Wasserverbrausch:  7 Punkte
Flächenbedarf:     9 Punkte
Transportweg:      6 Punkte
────────────────────────────
Ohne Siegel:      30 - 5 = 25 Punkte
Mit Siegel:                  30 Punkte
```

> Je höher die Gesamtpunktzahl, desto nachhaltiger wird das Produkt bewertet.

Ohne Siegel sind daher maximal **35 Punkte** möglich, da in diesem Beispiel der mögliche Gesamtwert für das Siegel um 5 Punkte niedriger wird. Allgemein liegt das Maximum für alle vier Kriterien bei **40 Punkten**, bei einem Produkt ohne Siegel können maximal **35 Punkte** erreicht werden.

---

## 4️⃣ Hauptprogramm: alle Produkte erfassen

Der Hauptablauf beginnt mit einer leeren Liste:

```python
daten = []
```

Die Liste wird in einer **fußgesteuerten Schleife** mindestens einmal durchlaufen:

```python
while True:
    fett = frage_fett()
    daten.append(fett)

    weiter = input("\nWeiteres Öl eingeben? (ja/nein): ")
    if weiter != "ja":
        break
```

### Ablauf der Eingabe

```mermaid
flowchart TD
    A["Liste daten = leer"] --> B["frage_fett aufrufen"]
    B --> C["Produkt in daten speichern"]
    C --> D{"Weiteres Öl eingeben?"}
    D -->|Ja| B
    D -->|Nein| E["Datenerfassung beenden"]
```

- `daten.append(fett)` fügt das neue Produkt der Liste hinzu.
- Bei `ja` beginnt die Schleife erneut.
- Bei jeder anderen Eingabe endet die Schleife mit `break`.

Beispiel für die gespeicherte Datenliste:

```text
[
  Olivenöl-Dictionary,
  Sonnenblumenöl-Dictionary,
  Kokosöl-Dictionary
]
```

---

## 5️⃣ Ergebnisse berechnen und sortieren

Für jedes gespeicherte Produkt wird nun die Punktzahl berechnet:

```python
ergebnisse = []

for i in range(len(daten)):
    fett = daten[i]
    score = berechne_score(fett)
    ergebnisse.append((fett, score))
```

Jeder Listeninhalt besteht aus einem Paar:

```python
(fett_dictionary, punktzahl)
```

### 📦 Beispielhafte Ergebnisliste

| Platz vor der Sortierung | Produkt | Punktzahl |
|---:|---|---:|
| 1 | Olivenöl | 30 |
| 2 | Sonnenblumenöl | 27 |
| 3 | Kokosöl | 35 |

### 📈 Sortieren

```python
ergebnisse.sort(key=lambda paar: paar[1], reverse=True)
```

Das Programm sortiert die Liste mit einer Lambda-Funktion:

- `paar[1]` bezeichnet die Punktzahl innerhalb eines Tupels.
- `reverse=True` sortiert vom höchsten zum niedrigsten Wert.

Nach der Sortierung:

```text
1. Kokosöl       35 Punkte
2. Olivenöl      30 Punkte
3. Sonnenblumenöl 27 Punkte
```

---

## 6️⃣ Empfehlung und Begründung: `gib_empfehlung()`

Die Funktion [gibt die Empfehlung aus](speisefette_öle_bewertung.py).

```python
sieger, sieger_score = ergebnisse[0]
```

Da die Liste absteigend sortiert wurde, befindet sich der Sieger an Position `0`.

### Stärkstes und schwächstes Kriterium bestimmen

```python
schlechteste = KRITERIEN[0]
beste = KRITERIEN[0]

for i in range(1, len(KRITERIEN)):
    kriterium = KRITERIEN[i]

    if sieger[kriterium] > sieger[beste]:
        beste = kriterium

    if sieger[kriterium] < sieger[schlechteste]:
        schlechteste = kriterium
```

Der Ablauf ist in zwei Entscheidungen unterteilt:

```mermaid
flowchart TD
    A["Erstes Kriterium als Startwert"] --> B["Nächstes Kriterium prüfen"]
    B --> C{"Note höher als bisheriges Maximum?"}
    C -->|Ja| D["Neue stärkste Kategorie speichern"]
    C -->|Nein| E["Bisheriges Maximum behalten"]
    B --> F{"Note niedriger als bisheriges Minimum?"}
    F -->|Ja| G["Neue schwächste Kategorie speichern"]
    F -->|Nein| H["Bisheriges Minimum behalten"]
```

Bei gleichen Noten behält das Programm das Kriterium, das zuerst in `KRITERIEN` steht.

### Was wird ausgegeben?

Die Ausgabe enthält:

- 🏆 Namen und Gesamtpunktzahl des Siegers
- ✅ stärkstes Kriterium
- ⚠️ schwächstes Kriterium
- 🏷️ Hinweis zum Nachhaltigkeitssiegel
- 🔄 bis zu zwei Alternativen

Die maximal zwei Alternativen werden mit dieser Logik ermittelt:

```python
letzter = min(3, len(ergebnisse))

for i in range(1, letzter):
    fett, score = ergebnisse[i]
    print(f"  - {fett['name']} ({score} Punkte)")
```

| Anzahl der eingegebenen Öle | Angezeigte Alternativen |
|---:|---|
| 1 | keine |
| 2 | Platz 2 |
| 3 oder mehr | Platz 2 und Platz 3 |

## 7️⃣ Beispiel für eine komplette Ausgabe

```text
Name des Fettes/Öls: Olivenöl
  CO2-Ausstoß (0 bis 10): 8
  Wasserverbrausch (0 bis 10): 7
  Flächenbedarf (0 bis 10): 9
  Transportweg (0 bis 10): 6
  Nachhaltigkeitssiegel vorhanden? (ja/nein): ja

Weiteres Öl eingeben? (ja/nein): nein

===== Empfehlung =====
Am nachhaltigsten: Olivenöl (30 Punkte)
Begründung:
  - Stärkstes Kriterium: Flächenbedarf (Note 9)
  - Schwächstes Kriterium: Transportweg (Note 6)
  - Es hat ein Nachhaltigkeitssiegel.
```

---

## 8️⃣ Gesamtprotokoll des Programmlaufs

```mermaid
sequenceDiagram
    actor Benutzer
    participant Hauptprogramm
    participant frage_fett
    participant berechne_score
    participant gib_empfehlung

    loop Für jedes eingegebene Produkt
        Benutzer->>Hauptprogramm: Name und "ja" für weiteres Öl
        Hauptprogramm->>frage_fett: Produktdaten abfragen
        frage_fett->>Benutzer: Name, vier Noten und Siegel abfragen
        Benutzer->>frage_fett: Eingaben senden
        frage_fett-->>Hauptprogramm: Produkt-Dictionary
    end

    loop Für jedes Produkt
        Hauptprogramm->>berechne_score: Punktzahl berechnen
        berechne_score-->>Hauptprogramm: Punktzahl
    end

    Hauptprogramm->>Hauptprogramm: Ergebnisse absteigend sortieren
    Hauptprogramm->>gib_empfehlung: Sortierte Ergebnisse übergeben
    gib_empfehlung->>Benutzer: Sieger, Begründung und Alternativen anzeigen
```

### Phase 1: Eingabe

Ein Programmablauf beginnt mit der Frage nach den Produktdaten. `frage_fett()` prüft die Noten und gibt ein Dictionary zurück.

### Phase 2: Auswertung

Für jedes Produkt wird `berechne_score()` aufgerufen. Der Punktestand wird gespeichert und die Liste wird absteigend sortiert.

### Phase 3: Ausgabe

`gib_empfehlung()` liest den ersten Eintrag als Sieger aus und bestimmt das stärkste sowie das schwächste Kriterium. Danach werden bis zu zwei Alternativen angezeigt.

---

## 9️⃣ Zentrale Lernbegriffe

| Begriff | Erklärung im Programm |
|---|---|
| Variable | Benannter Speicherplatz, zum Beispiel `score` oder `name` |
| Liste | Geordnete Sammlung mehrerer Werte, zum Beispiel `daten` |
| Dictionary | Speicherung von Schlüssel-Wert-Paaren, zum Beispiel `fett["name"]` |
| Funktion | Wiederverwendbarer Programmteil, zum Beispiel `berechne_score()` |
| Schleife `for` | Wiederholung mit festgelegter Anzahl von Durchläufen |
| Schleife `while` | Wiederholung, solange eine Bedingung erfüllt ist |
| `True` / `False` | Wahrheitswerte für Ja oder Nein |
| `return` | Gibt einen Wert aus einer Funktion an den aufrufenden Code zurück |
| Lambda-Funktion | Kurzform einer Funktion zum Sortieren nach der Punktzahl |
| Tupel | Unveränderliches Paar aus Produkt-Dictionary und Punktzahl |

## Ersteller

- Nevio Suleman
- Rafael Busse