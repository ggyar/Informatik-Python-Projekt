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

## Vergleich verschiedener Öle

Die folgenden Testfälle zeigen, wie das Programm mehrere Öle bewertet und nach der Gesamtpunktzahl sortiert. Die Kriterien stehen in der Reihenfolge **CO₂-Ausstoß, Wasserverbrauch, Flächenbedarf, Transportweg**. Ein fehlendes Siegel führt zu einem Abzug von 5 Punkten.

| Testfall | Eingaben je Öl (CO₂, Wasser, Fläche, Transport; Siegel) | Berechnung und Ausgabe |
|---|---|---|
| Drei Öle vergleichen | Rapsöl: `9, 8, 8, 9`; `ja`<br>Olivenöl: `8, 7, 9, 6`; `ja`<br>Kokosöl: `6, 4, 7, 3`; `nein` | Rapsöl: **34.0 Punkte**; Olivenöl: **30.0 Punkte**; Kokosöl: **15.0 Punkte** (20 − 5). Sieger: **Rapsöl**. Alternativen: Olivenöl und Kokosöl. |
| Siegel beeinflusst die Rangfolge | Rapsöl: `8, 8, 8, 8`; `nein`<br>Sonnenblumenöl: `7, 7, 7, 7`; `ja` | Rapsöl: **27.0 Punkte** (32 − 5); Sonnenblumenöl: **28.0 Punkte**. Sieger: **Sonnenblumenöl**, obwohl die Einzelnoten niedriger sind. |
| Unterschiedliche Noten vergleichen | Leinöl: `9, 6, 8, 7`; `ja`<br>Avocadoöl: `6, 5, 6, 8`; `ja`<br>Walnussöl: `7, 8, 7, 6`; `ja` | Leinöl: **30.0 Punkte**; Walnussöl: **28.0 Punkte**; Avocadoöl: **25.0 Punkte**. Sieger: **Leinöl**. Alternativen: Walnussöl und Avocadoöl. |

Für den ersten Testfall gibt das Programm beispielsweise folgende Empfehlung aus:

```text
===== Empfehlung =====
Am nachhaltigsten: Rapsöl (34.0 Punkte)
Begründung:
  - Stärkstes Kriterium: CO2-Ausstoß (Note 9.0)
  - Schwächstes Kriterium: Wasserverbrauch (Note 8.0)
  - Es hat ein Nachhaltigkeitssiegel.
Alternativen:
  - Olivenöl (30.0 Punkte)
  - Kokosöl (15.0 Punkte)
```
