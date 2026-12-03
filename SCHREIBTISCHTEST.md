# Schreibtischtest: Grenzwerte

Die zulässigen Noten liegen zwischen **0 und 10**. Ungültige Werte werden abgewiesen und erneut abgefragt.

| Testfall | Eingaben (CO₂, Wasser, Fläche, Transport; Siegel) | Ausgabe des Programms |
|---|---|---|
| Unterhalb des Minimums | `-0.1`, danach `0, 0, 0, 0`; `nein` | Bei `-0.1`: „Fehler: die Note muss zwischen 0 und 10 liegen.“ Nach gültiger Eingabe: **-5.0 Punkte** |
| Untere Grenze | `0, 0, 0, 0`; `nein` | Alle Noten werden akzeptiert; **-5.0 Punkte** (Siegelabzug) |
| Obere Grenze | `10, 10, 10, 10`; `nein` | Alle Noten werden akzeptiert; **35.0 Punkte** |
| Oberhalb des Maximums | `10.1`, danach `10, 10, 10, 10`; `nein` | Bei `10.1`: „Fehler: die Note muss zwischen 0 und 10 liegen.“ Nach gültiger Eingabe: **35.0 Punkte** |
| Höchstmögliche Bewertung | `10, 10, 10, 10`; `ja` | Alle Noten werden akzeptiert; **40.0 Punkte** und Empfehlung als Sieger |

Die Grenzwerte `0` und `10` sind gültig; nur Werte kleiner als `0` oder größer als `10` lösen die Fehlermeldung aus.
