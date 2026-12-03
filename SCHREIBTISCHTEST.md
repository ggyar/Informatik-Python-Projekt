# Schreibtischtest: Grenzwerte

Das Programm wurde mit Eingaben an und außerhalb der erlaubten Grenzen `0` bis `10` ausgeführt.

## Testfälle

| Test | Eingaben für vier Kriterien | Siegel | Erwartetes Ergebnis | Ergebnis |
|---|---|---|---|---|
| Untere Grenze | `-0.1` wird abgewiesen, danach `0, 0, 0, 0` | Nein | Fehlermeldung; `0` wird akzeptiert; Punktzahl `-5` | Bestanden |
| Obere Grenze | `10.1` wird abgewiesen, danach `10, 10, 10, 10` | Nein | Fehlermeldung; `10` wird akzeptiert; Punktzahl `35` | Bestanden |
| Maximum mit Siegel | `10, 10, 10, 10` | Ja | Punktzahl `40`; Platz 1 | Bestanden |

## Ablauf am Beispiel der unteren Grenze

| Schritt | Eingabe oder Verarbeitung | Programmreaktion |
|---:|---|---|
| 1 | Name: `Grenze unten` | Name wird gespeichert |
| 2 | CO₂-Note: `-0.1` | Wert liegt unter `0`; Fehlermeldung erscheint |
| 3 | CO₂-Note erneut: `0` | Gültig und gespeichert |
| 4 | Übrige Noten: `0, 0, 0` | Alle Werte werden gespeichert |
| 5 | Siegel: `nein` | `5` Punkte Abzug |
| 6 | Rechnung: `0 + 0 + 0 + 0 - 5` | Gesamtpunktzahl: `-5` |

## Ergebnis des Testlaufs

Beide ungültigen Werte (`-0.1` und `10.1`) lösten die vorgesehene Fehlermeldung aus. Die gültigen Grenzwerte `0` und `10` wurden akzeptiert. Die Siegelabzüge und die Sortierung waren ebenfalls korrekt: **40 Punkte**, **35 Punkte**, **-5 Punkte**.

Die Tests wurden automatisiert über die Programmeingabe ausgeführt. Es handelt sich daher um einen ausgeführten Grenzwerttest mit protokolliertem Ablauf.
