# Informatik-Python-Projekt

## 📑 Inhaltsverzeichnis und Aufgabenverteilung

| Abschnitt / Aufgabe | Inhalt | Zuständig |
|---|---|---|
| [Struktogramme](#struktogramme) | Ablaufpläne der Programmteile | Nevio Suleman |
| [Kurzprotokoll](#kurzprotokoll) | Erklärung und Dokumentation des Programms und das EVA Prinzip | Rafael Busse |
| [Grenzwert-Schreibtischtest](SCHREIBTISCHTEST.md) | Eingaben an und außerhalb der zulässigen Grenzen samt Programmausgaben | Nevio Suleman und Rafael Busse |
| [Quellen](#quellen) | Verwendete Lern- und Informationsseiten | Rafael Busse |
| [Verwendung von KI](#verwendung-von-ki) | Transparenz zur Nutzung von KI als Hilfsmittel | Rafael Busse |
| Programmierung | Entwicklung des Bewertungsprogramms | Nevio Suleman und Rafael Busse |
| GitHub | Repository und Projektverwaltung | Nevio Suleman |
| Informationsbeschaffung | Informationen für das Projekt recherchieren | Rafael Busse |

---

## Struktogramme

### Hauptprogramm

![Hauptprogramm](Struktogramme/hauptprogramm_struktog.png)

[Struktogramm als JSON öffnen](Struktogramme/hauptprogramm_struktog.json)

### Frage nach dem Fett

![Frage nach dem Fett](Struktogramme/frage_fett_struktog.png)

[Struktogramm als JSON öffnen](Struktogramme/frage_fett_struktog.json)

### Berechnung der Bewertung

![Berechnung der Bewertung](Struktogramme/berechne_score_struktog.png)

[Struktogramm als JSON öffnen](Struktogramme/berechne_score_struktog.json)

### Ausgabe der Empfehlung

![Ausgabe der Empfehlung](Struktogramme/gib_empfehlung_struktog.png)

[Struktogramm als JSON öffnen](Struktogramme/gib_empfehlung_struktog.json)

---

<details>

<summary id="kurzprotokoll"><strong>📘 Kurzprotokoll öffnen</strong></summary>

[Kurzprotokoll als Word-Datei herunterladen](Kurzprotokoll.docx)

# 📘 Kurzprotokoll

**Ziel:** Das Programm vergleicht mehrere Speisefette oder -öle und empfiehlt das Produkt mit der höchsten Gesamtpunktzahl.

## Ablauf auf einen Blick

```text
Eingabe eines Öls
       ↓
Vier Kriterien bewerten
       ↓
Nachhaltigkeitssiegel prüfen
       ↓
Weiteres Öl eingeben? ──Ja──→ nächstes Öl
       │
      Nein
       ↓
Gesamtpunktzahl berechnen
       ↓
Nach Punktzahl sortieren
       ↓
Sieger und Alternativen ausgeben
```

## Das EVA-Prinzip im Programm

Das EVA-Prinzip steht für **Eingabe, Verarbeitung und Ausgabe**. Es zeigt sich im Programm an diesen Stellen:

| Phase | Wo und was passiert? |
|---|---|
| **Eingabe** | In `frage_fett()` werden der Produktname, die vier Noten und die Antwort zur Siegel-Frage mit `input()` eingelesen. Im Hauptprogramm wird außerdem gefragt, ob ein weiteres Öl erfasst werden soll. |
| **Verarbeitung** | Die Noten werden auf den erlaubten Bereich von 0 bis 10 geprüft und zusammen mit Name und Siegel im Dictionary gespeichert. `berechne_score()` addiert die Noten und zieht bei fehlendem Siegel 5 Punkte ab. Anschließend sortiert das Hauptprogramm die Produkte nach ihrer Punktzahl; `gib_empfehlung()` ermittelt zusätzlich das stärkste und schwächste Kriterium. |
| **Ausgabe** | Fehlermeldungen weisen auf ungültige Noten hin. `gib_empfehlung()` gibt den Sieger, seine Punktzahl und Begründung sowie bis zu zwei Alternativen mit `print()` aus. |

## 1. Dateneingabe

Die Funktion `frage_fett()` fragt zuerst den Namen des Produkts ab:

```python
name = input("Name des Fettes/Öls: ")
fett = {"name": name}
```

Danach werden diese vier Kriterien bewertet:

| Kriterium | Programmschreibweise | Bewertung |
|---|---|---|
| CO₂-Ausstoß | `CO2-Ausstoß` | 0 bis 10 |
| Wasserverbrauch | `Wasserverbrausch` | 0 bis 10 |
| Flächenbedarf | `Flächenbedarf` | 0 bis 10 |
| Transportweg | `Transportweg` | 0 bis 10 |

`0` bedeutet schlecht und `10` bedeutet sehr gut.

Die Schleife läuft für jedes Element der Liste `KRITERIEN`:

```python
for i in range(len(KRITERIEN)):
    kriterium = KRITERIEN[i]
    wert = float(input(f"  {kriterium} (0 bis 10): "))
```

Eine `while`-Schleife prüft, ob die Note im erlaubten Bereich liegt:

```text
Eingabe < 0 oder Eingabe > 10
              ↓
        Fehlermeldung
              ↓
        Eingabe wiederholen
```

```python
while wert < 0 or wert > 10:
    print("Fehler: die Note muss zwischen 0 und 10 liegen.")
    wert = float(input(f"  {kriterium} (0 bis 10): "))
```

Gültige Werte werden als Schlüssel-Wert-Paar im Dictionary gespeichert:

```python
fett[kriterium] = wert
```

Zuletzt wird geprüft, ob ein Siegel vorhanden ist:

```python
siegel = input("Nachhaltigkeitssiegel vorhanden? (ja/nein): ")
fett["siegel"] = (siegel == "ja")
```

Das Ergebnis ist beispielsweise:

```python
{
    "name": "Olivenöl",
    "CO2-Ausstoß": 8,
    "Wasserverbrausch": 7,
    "Flächenbedarf": 9,
    "Transportweg": 6,
    "siegel": True
}
```

## 2. Weitere Öle erfassen

Das Hauptprogramm speichert alle Produkte in einer Liste:

```python
daten = []

while True:
    fett = frage_fett()
    daten.append(fett)

    weiter = input("Weiteres Öl eingeben? (ja/nein): ")
    if weiter != "ja":
        break
```

```text
Produkt 1 ─→ daten
Produkt 2 ─→ daten
Produkt 3 ─→ daten
```

Die Eingabe wiederholt sich bei `ja`. Bei jeder anderen Antwort endet sie mit `break`.

## 3. Gesamtpunktzahl berechnen

Die Funktion `berechne_score()` addiert die vier Kriterien:

```python
score = 0
for i in range(len(KRITERIEN)):
    score = score + fett[KRITERIEN[i]]
```

| Kriterium | Beispiel |
|---|---:|
| CO₂-Ausstoß | 8 |
| Wasserverbrauch | 7 |
| Flächenbedarf | 9 |
| Transportweg | 6 |
| **Summe** | **30** |

Wenn kein Siegel vorhanden ist, werden 5 Punkte abgezogen:

```python
if fett["siegel"] == False:
    score = score - 5
```

```text
Mit Siegel:       30 Punkte
Ohne Siegel:      30 - 5 = 25 Punkte
Maximal möglich:  40 Punkte mit Siegel
                  35 Punkte ohne Siegel
```

## 4. Ergebnisse sortieren

Für jedes Fett wird ein Tupel aus Dictionary und Punktzahl erstellt:

```python
ergebnisse.append((fett, score))
```

Danach werden die Ergebnisse absteigend sortiert:

```python
ergebnisse.sort(key=lambda paar: paar[1], reverse=True)
```

`paar[1]` bezeichnet die Punktzahl. `reverse=True` bedeutet: höchste Punktzahl zuerst.

```text
1. Kokosöl       35 Punkte
2. Olivenöl      30 Punkte
3. Sonnenblumenöl 27 Punkte
```

## 5. Empfehlung ausgeben

Die Funktion `gib_empfehlung()` behandelt den ersten Listeneintrag als Sieger:

```python
sieger, sieger_score = ergebnisse[0]
```

Die Schleife vergleicht danach alle Kriterien des Siegers:

- Wenn eine Note größer als die bisher höchste ist → neues stärkstes Kriterium
- Wenn eine Note kleiner als die bisher niedrigste ist → neues schwächstes Kriterium

| Ausgabe | Bedeutung |
|---|---|
| Am nachhaltigsten | Name und Gesamtpunktzahl des Siegers |
| Stärkstes Kriterium | Höchste Einzelnote |
| Schwächstes Kriterium | Niedrigste Einzelnote |
| Siegelhinweis | Besteht ein Siegel oder gab es einen Abzug? |
| Alternativen | Platz 2 und gegebenenfalls Platz 3 |

## Beispielausgabe

```text
===== Empfehlung =====
Am nachhaltigsten: Olivenöl (30 Punkte)
Begründung:
  - Stärkstes Kriterium: Flächenbedarf (Note 9)
  - Schwächstes Kriterium: Transportweg (Note 6)
  - Es hat ein Nachhaltigkeitssiegel.
Alternativen:
  - Kokosöl (27 Punkte)
```

## Gesamtablauf

```text
[Benutzer]
    │
    ├──→ frage_fett() ─→ Produkt-Dictionary
    │
    ├──→ weitere Produkte erfassen
    │
    ├──→ berechne_score() ─→ Punktzahl
    │
    ├──→ Liste sortieren
    │
    └──→ gib_empfehlung() ─→ Sieger und Alternativen
```

## Wichtige Python-Begriffe

| Begriff | Bedeutung im Programm |
|---|---|
| Liste | Sammlung mehrerer Produkte in `daten` oder `ergebnisse` |
| Dictionary | Speicher für Namen, Noten und Siegel eines Produkts |
| Funktion | Wiederverwendbarer Programmteil |
| `for`-Schleife | Wiederholung mit festgelegter Anzahl |
| `while`-Schleife | Wiederholung solange eine Bedingung wahr ist |
| `float()` | Wandelt eine Eingabe in eine Dezimalzahl um |
| `append()` | Fügt einen Wert am Ende einer Liste hinzu |
| `return` | Gibt einen Wert aus einer Funktion zurück |
| `lambda` | Kurzfunktion zum Festlegen des Sortierkriteriums |

</details>

## Quellen

Die folgenden Seiten des Python-Tutorials von W3Schools behandeln Inhalte, die im Programm verwendet werden. Die Angaben sind im Kurzbeleg-Stil mit Herausgeber, Titel, URL und Abrufdatum formatiert.

- W3Schools (o. J.): *Python Tutorial*. https://www.w3schools.com/python/default.asp (abgerufen am 02.12.2026).
- W3Schools (o. J.): *Python User Input*. https://www.w3schools.com/python/python_user_input.asp (abgerufen am 18.11.2026).
- W3Schools (o. J.): *Python Casting*. https://www.w3schools.com/python/python_casting.asp (abgerufen am 03.12.2026).
- W3Schools (o. J.): *Python If ... Else*. https://www.w3schools.com/python/python_conditions.asp (abgerufen am 03.12.2026).
- W3Schools (o. J.): *Python While Loops*. https://www.w3schools.com/python/python_while_loops.asp (abgerufen am 03.12.2026).
- W3Schools (o. J.): *Python For Loops*. https://www.w3schools.com/python/python_for_loops.asp (abgerufen am 03.12.2026).
- W3Schools (o. J.): *Python Functions*. https://www.w3schools.com/python/python_functions.asp (abgerufen am 03.12.2026).
- W3Schools (o. J.): *Python Lists*. https://www.w3schools.com/python/python_lists.asp (abgerufen am 02.12.2026).
- W3Schools (o. J.): *Python Dictionaries*. https://www.w3schools.com/python/python_dictionaries.asp (abgerufen am 03.12.2026).
- W3Schools (o. J.): *Python Tuples*. https://www.w3schools.com/python/python_tuples.asp (abgerufen am 02.12.2026).
- W3Schools (o. J.): *Python Lambda*. https://www.w3schools.com/python/python_lambda.asp (abgerufen am 02.12.2026).
- W3Schools (o. J.): *Python List Sort*. https://www.w3schools.com/python/python_lists_sort.asp (abgerufen am 02.12.2026).
- OpenAI (2026): *ChatGPT – KI-generierte Tabelle zum Grenzwert-Schreibtischtest*. Erstellt am 03.12.2026. Datei: [SCHREIBTISCHTEST.md](SCHREIBTISCHTEST.md). Prompt siehe [KI-PROMPT.md](KI-PROMPT.md).

## Verwendung von KI

ChatGPT wurde als Hilfsmittel zum Erstellen und verständlichen Formulieren des Kurzprotokolls sowie der Programmerklärung in dieser README verwendet. Das Python-Programm selbst wurde ohne KI entwickelt.

Der verwendete Prompt kann [hier als Datei geöffnet werden](KI-PROMPT.md).

## Ersteller

- Nevio Suleman
- Rafael Busse
