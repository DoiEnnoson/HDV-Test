# HDV-Ölverdrängung: Umsetzungsplan für das Test-Repository

Stand 24.12.2026 (Prüfwerte aktualisiert auf Modelloutput). Grundlage: Konzept v6 und „261224_HDV-Entscheidungen.md”. Repository: github.com/DoiEnnoson/HDV-Test

## 1. Ziel

Das Test-Repository soll drei Dinge leisten: die Lkw-Verdrängung je Quartal rechnen, sie mit der Pkw-Schicht zu einer Gesamtzahl in Kraftstoffbarrel zusammenführen und beide Grafiken als Testseite zeigen. Erst wenn die Prüfwerte in Abschnitt 6 stimmen, wird es in das CEM-Repository übernommen. Am CEM-Repository und an der Website wird bis dahin nichts geändert.

## 2. Drei Rechenregeln für das Lkw-Skript (entschieden 24.12.2026)

Das Konzept lässt drei Rechenregeln offen. Sie betreffen nur das neue Lkw-Skript. Das Pkw-Skript (`compute_fuel_savings.py`) bleibt unverändert und läuft weiter unabhängig. Wo das Lkw-Skript einer Regel des Pkw-Skripts folgt, wird diese Regel nur nachgebildet, damit beide Schichten in der Gesamtgrafik nach derselben Logik gerechnet sind.

**F1: Im laufenden Quartal verkaufte Lkw zählen voll.**
Regel: Alle E-Lkw, die in einem Quartal verkauft werden, zählen in diesem Quartal bereits mit ihrer vollen Fahrleistung zum Bestand. Der Bestand eines Quartals ist damit der Bestand am Quartalsende.
Beispiel: Die 96.157 schweren E-Lkw aus Q2 2026 zählen für das ganze zweite Quartal, obwohl ein Teil erst im Juni zugelassen wurde. Bestand schwere E-Lkw Q2 2026: rund 518.000.
Begründung: Das Pkw-Skript rechnet monatlich nach derselben Regel. Gleiche Regel heißt, dass Pkw- und Lkw-Schicht vergleichbar sind.
Bekannte Wirkung: Die Regel zählt die Kilometer der neu verkauften Fahrzeuge etwas zu früh. Mit halber Zählung der Quartalsverkäufe läge die Schwerlkw-Schicht in Q2 2026 bei rund 151.000 statt 166.000 b/d, also rund 9 Prozent niedriger. Bei weiter stark wachsenden Verkäufen ist diese Überzeichnung jedes Quartal ähnlich groß.
Methodentext: „Der Fahrzeugbestand entspricht dem Bestand am Ende des jeweiligen Quartals. Im Quartal verkaufte Fahrzeuge werden voll angerechnet, wie im Pkw-Modell.“

**F2: Kein Verfügbarkeitsfaktor bei Lkw.**
Regel: Das Lkw-Skript rechnet ohne Verfügbarkeitsfaktor. Das Pkw-Skript verwendet ETA = 0,95, das Lkw-Skript nicht.
Begründung: Die Fahrleistungen der Lkw (CATARC 65.000 km, ID-637 42.000 km) sind bereits Durchschnittswerte tatsächlich gefahrener Kilometer. Ein zusätzlicher Abschlag würde doppelt kürzen.

**F3: Energiebilanz wie im Pkw-Skript, ohne gesonderte Ladeverluste.**
Regel: Eingesparte Primärenergie = eingesparter Diesel in Litern × 9,80 kWh/l × WTT 1,26. Zusätzliche Primärenergie = Stromverbrauch × Netzfaktor GF des jeweiligen Jahres (Tabelle aus dem Pkw-Skript: 2,10 im Jahr 2020, 1,80 im Jahr 2025, linear dazwischen). Ladeverluste werden nicht gesondert angesetzt, weil das Pkw-Skript das auch nicht tut.
Begründung: Nur so sind Pkw- und Lkw-Energiebilanz addierbar.
Methodentext: „Ladeverluste sind in beiden Schichten nicht gesondert angesetzt.“

## 3. Struktur des Repositorys

```
HDV-Test/
├── data/
│   ├── raw/          ICCT-CSV unverändert, Dateiname mit Abrufdatum
│   │                 Pkw-Datei fuel_savings.csv als Kopie aus dem CEM-Repository
│   ├── clean/        geprüfte, einheitlich formatierte Eingangsdaten
│   └── output/       Ergebnisse der Skripte
├── config/
│   └── parameters.yaml   alle Parameter mit Wert, Einheit, Quelle, Entscheidung
├── scripts/
│   ├── 01_load_icct.py
│   ├── 02_hdv_fleet.py
│   ├── 03_hdv_displacement.py
│   ├── 04_combine.py
│   └── 05_checks.py
├── docs/
│   ├── konzept_v6.md
│   ├── entscheidungen.md
│   └── methodik.md
└── web/
    └── test.html     die beiden Grafiken als Testseite
```

Wichtigster Grundsatz: **Kein Parameter steht im Code.** Alle Werte stehen in `parameters.yaml`, jeweils mit Quelle und Buchstaben der Entscheidung. Das macht jede spätere Änderung (etwa nach dem Abgleich zu Entscheidung A) zu einer Änderung an einer einzigen Stelle und hält die Methodik nachprüfbar.

## 4. Reihenfolge

### Schritt 0: Grundlagen anlegen

- Ordnerstruktur wie oben.
- Konzept v5 und Entscheidungsnotiz nach `docs/` legen.
- `parameters.yaml` aus den Entscheidungen füllen:

| Parameter | Schwerlkw | Mittellkw | Quelle |
|---|---|---|---|
| Diesel l/100 km | 36,6 | 11,0 | ID-637 Tab. A1 (E, F) |
| Sensitivität Diesel | 40,6 | | ID-637 Tab. A1 (E) |
| km/Jahr | 65.000 | 42.000 | CATARC via ID-455; ID-637 Tab. C1 |
| δ | 0,78 | 1,0 | Entscheidung C |
| Strom kWh/100 km | 145 | 28,7 | ID-637 Tab. B2 (H) |
| Weibull k | 2,5 | 2,5 | Analogie Pkw-Modell |
| Weibull λ | 9,8 | 11,0 | Peng u. a. 2024 |

Dazu die gemeinsamen Werte: Liter je Barrel 158,99, Heizwert Diesel 9,80 kWh/l, WTT Diesel 1,26, Benzin-Yield 0,43 (nur zum Rückrechnen der Pkw-Schicht), GF-Tabelle wie im Pkw-Skript.

### Schritt 1: ICCT-Daten laden (`01_load_icct.py`)

- **Eingang:** ICCT-CSV mit den Absolutverkäufen (Year, Quarter, Buses, Medium trucks, Heavy trucks) in `data/raw/`. Die Powertrain-CSV wird nicht gebraucht. Die Verkaufszahlen, die ich früher aus der ICCT-Grafik abgelesen habe, nicht verwenden; nur die offizielle CSV.
- **Was das Skript tut:** Spalten prüfen, Quartale auf Lücken prüfen (Q1 2020 bis letztes Quartal durchgehend), Zahlen auf positive Werte prüfen, Busse verwerfen, einheitlichen Quartalsschlüssel bilden (etwa `2026-Q2`).
- **Ausgang:** `data/clean/icct_sales_quarterly.csv` mit den Spalten quarter, heavy, medium.
- **Prüfung:** Q2 2026 schwer 96.157, mittel 61.817.

### Schritt 2: Fahrzeugbestand (`02_hdv_fleet.py`)

- **Eingang:** bereinigte Verkäufe, Weibull-Parameter.
- **Was das Skript tut:** Für jedes Quartal alle Verkaufsjahrgänge seit Q1 2020 aufsummieren, jeweils mit ihrer Überlebenswahrscheinlichkeit. Alter in Jahren = Quartale Abstand / 4. Die Verkäufe des laufenden Quartals gemäß F1.
- **Ausgang:** `data/output/hdv_fleet_quarterly.csv` mit quarter, fleet_heavy, fleet_medium.
- **Prüfung:** Q2 2026 schwer rund 518.000, mittel rund 488.000 (bei voller Zählung nach F1).

### Schritt 3: Verdrängung und Energie (`03_hdv_displacement.py`)

- **Eingang:** Bestand, Parameter.
- **Was das Skript tut:**
  - Diesel in Litern je Quartal = Bestand × km/Jahr / 365 × Tage im Quartal × l/100 km / 100 × δ.
  - Daraus Barrel pro Tag = Liter / 158,99 / Tage im Quartal.
  - Zusätzlich zwei Kontrollvarianten für schwere Lkw: δ = 1 (Gegenprobe Kpler) und 40,6 l (Sensitivität E).
  - Energie wie im Pkw-Skript (F3): eingesparte Primärenergie = Diesel-Liter × 9,80 × 1,26; zusätzliche Primärenergie = Bestand × km × kWh/100 km / 100 × GF des Jahres. Beides in TWh je Quartal. Für den Strom gilt δ nicht, denn jeder E-Lkw verbraucht Strom, auch der, der einen Gas-Lkw ersetzt hat.
- **Ausgang:** `data/output/hdv_fuel_savings.csv` mit quarter, diesel_heavy_b_d, diesel_medium_b_d, diesel_total_b_d, heavy_delta1_b_d, heavy_sens_b_d, pe_saved_twh, pe_added_twh, pe_net_twh.
- **Prüfung:** Q2 2026 schwer rund 166.000 b/d, mittel rund 39.000 b/d, schwer mit δ = 1 rund 212.000 b/d.

### Schritt 4: Zusammenführen mit Pkw (`04_combine.py`)

- **Eingang:** `hdv_fuel_savings.csv` und die Pkw-Kopie `fuel_savings.csv`.
- **Was das Skript tut:**
  - Pkw: nur Zeilen mit `type = historical`. Die Pkw-Datei enthält auch Projektionen bis 2030, die dürfen nicht in die Gesamtzahl.
  - Benzin = crude_disp_mb_d × 0,43 (das ist exakt die Umkehrung der Rohöl-Rechnung im Pkw-Skript).
  - Monate zu Quartalen zusammenfassen, Barrel pro Tag nach Tagen gewichtet, TWh aufsummiert.
  - Abschneiden beim letzten ICCT-Quartal (Entscheidung G). Ein Quartal wird nur ausgegeben, wenn Pkw und Lkw beide vollständig vorliegen.
  - Pkw-Benzin und Lkw-Diesel addieren, Energiebilanzen addieren.
- **Ausgang:** `data/output/transport_combined_quarterly.csv` mit quarter, pkw_benzin_b_d, heavy_diesel_b_d, medium_diesel_b_d, total_fuel_b_d sowie den Energiespalten.
- **Prüfung:** Q2 2026 Pkw rund 358.000 (Q2-Durchschnitt), Summe rund 563.000 b/d.

### Schritt 5: Prüfungen (`05_checks.py`)

Ein eigenes Skript, das alle Prüfwerte aus Abschnitt 6 automatisch vergleicht und bei Abweichung über eine festgelegte Toleranz (Vorschlag 3 Prozent) eine Warnung ausgibt. Dazu: keine leeren Werte, keine negativen Werte, keine Quartalslücken, Einheiten in den Spaltennamen.

### Schritt 6: Grafiken (`web/test.html`)

- Lkw-Grafik: gestapelt, mittlere und schwere Lkw, Diesel-Barrel pro Tag, Quartale ab 2020.
- Gesamtgrafik: gestapelt, Pkw, mittlere und schwere Lkw, Kraftstoffbarrel pro Tag, mit der Kennzahl des letzten Quartals und der Beschriftung „Pkw und Lkw ab 3,5 t, ohne Busse“.
- Farben und Diagrammbibliothek wie auf der CEM-Website, damit die Übernahme später keinen Umbau verlangt.
- Erst bauen, wenn Schritt 5 ohne Warnung durchläuft.

### Schritt 7: Methodik (`docs/methodik.md`)

Aus den Methodennotizen zu E und F, der Busanmerkung zu D und den Festlegungen F1 bis F3 einen zusammenhängenden Methodentext schreiben. Er wird später auf der Website verwendet.

### Danach: Übernahme ins CEM

Erst nach Freigabe: Skripte 01 bis 04 ins CEM-Repository, die Pkw-Datei dort direkt lesen statt als Kopie, Grafiken in die Website einbauen, Entscheidung B (Kachel) treffen.

## 5. Ablauf bei neuen ICCT-Daten

1. Neue ICCT-CSV mit Abrufdatum nach `data/raw/` legen.
2. Aktuelle Pkw-Datei aus dem CEM-Repository kopieren.
3. Skripte 01 bis 05 in dieser Reihenfolge laufen lassen.
4. Prüfungen ansehen, dann Grafiken neu erzeugen.

Die Gesamtzahl wächst damit immer um das neue ICCT-Quartal, die Pkw-Werte werden bis dorthin nachgezogen (Entscheidung G).

## 6. Prüfwerte für Q2 2026

| Größe | Sollwert | Herkunft |
|---|---|---|
| Verkäufe schwer Q2 2026 | 96.157 | ICCT-CSV |
| Verkäufe mittel Q2 2026 | 61.817 | ICCT-CSV |
| Bestand schwer | rund 518.000 | Konzept, Bestandsabgleich (Weißbuch Q3 2026: 523.000) |
| Bestand mittel | rund 488.000 | Konzept |
| Schwerlkw-Schicht | rund 166.000 b/d | Entscheidungen C und E |
| Schwerlkw mit δ = 1 | rund 212.000 b/d | Gegenprobe, Kpler 230.000 (Jahreswert) |
| Mittellkw-Schicht | rund 39.000 b/d | Entscheidung F |
| Pkw-Schicht | rund 358.000 b/d | Pkw-Modell × 0,43, Q2-Durchschnitt |
| Summe | rund 563.000 b/d | Modelloutput Q2 2026 |

Die Sollwerte stammen aus Überschlagsrechnungen. Kleine Abweichungen durch die genaue Weibull-Rechnung sind normal. Größere Abweichungen sind ein Hinweis auf einen Fehler im Skript oder in den Daten, nicht auf falsche Sollwerte, solange die Ursache nicht geklärt ist.

## 7. Nebenbefund

Die Einzelbarrel-Tabelle im Konzept nennt für Pkw 11.000 km. Das Pkw-Skript rechnet mit 10.000 km für den verdrängten Verbrenner, mal Verfügbarkeitsfaktor 0,95. Für die Umsetzung spielt das keine Rolle, weil die Pkw-Schicht unverändert aus der Pkw-Datei kommt (Entscheidung A). Für den Abgleich nach dem Rechercheauftrag zu A sollte aber der tatsächliche Wert des Skripts zugrunde liegen.
