# IEA EV-Daten China: Auszug und Einordnung

Stand: 28. Dezember 2026. Bezug: Entscheidungen zu Pkw (261227_PKW), Lkw (261227_HDV), Busse (261228_Busse).

## Inhaltsverzeichnis

- [Fundstelle und Lizenz](#fundstelle-und-lizenz)
- [Definitionen](#definitionen)
- [Datenauszug: Ölverdrängung 2016 bis 2025](#datenauszug-ölverdrängung-2016-bis-2025)
- [Datenauszug: EV-Bestand 2016 bis 2025](#datenauszug-ev-bestand-2016-bis-2025)
- [Datenauszug: Projektion 2035](#datenauszug-projektion-2035)
- [Plausibilitätsprüfung](#plausibilitätsprüfung)
- [Methodik (Annex A)](#methodik-annex-a)
- [WEO 2026 Box 1.3](#weo-2026-box-13)
- [Quellenverzeichnis](#quellenverzeichnis)

---

## Fundstelle und Lizenz

**Quelltitel:** EV_data_by_country_2026.xlsx aus "Global EV Outlook 2026 data"
**Herausgeber:** IEA (International Energy Agency)
**Stand:** 20. Mai 2026
**Produktseite:** https://www.iea.org/data-and-statistics/data-product/global-ev-outlook-2026
**Pflichtangabe laut Produktseite:** IEA, Global EV Outlook 2026, IEA, Paris https://www.iea.org/data-and-statistics/data-product/global-ev-outlook-2026, Licence: Terms of Use for Non-CC Material

**Lizenzlage (Terms of Use for Non-CC Material, geprüft 28.12.2026):**

Die Datei steht unter den "Terms of Use for Non-CC Material", nicht unter CC BY 4.0. Folgende Einschränkungen gelten für öffentliche Nutzung:

Erlaubt (nicht-kommerziell, gelegentlich): Reproduktion von "Insubstantial Amounts", definiert als maximal 5 Datenpunkte aus dem Material. Mehr als 5 numerische Rohdatenpunkte dürfen nicht in einem separat downloadbaren oder bearbeitbaren Format zugänglich gemacht werden, Zitat: "making more than 5 (five) raw data points from the Non-CC Material, whether or not aggregated, accessible for download" ist als nicht erlaubtes Beispiel aufgeführt.

**Folgerung:** Das CSV `data/reference/iea_gevo2026_china.csv` mit 696 Zeilen Rohdaten darf nicht in ein öffentliches Repository. Die Datei ist korrekt in `.gitignore` eingetragen. Der vorliegende Bericht (abgeleitete Tabellen, nicht rückrechenbar auf den vollständigen Rohdatensatz) kann im Repository abgelegt werden.

Pflichtangabe für numerische Daten in abgeleiteter/grafischer Form, Zitat aus Terms of Use:
"Based on IEA data from IEA (year) [Title of IEA database], IEA [/co-author(s) if any] (year), https://www.iea.org/data-and-statistics"

---

## Definitionen

Quelle für alle Definitionen: IEA, Global EV Outlook 2026 (GEO 2026).

**EV (Electric Vehicle)**
"Unless otherwise specified, the term electric vehicle is used to refer to both battery electric and plug-in hybrid electric vehicles (PHEVs) but does not include fuel cell electric vehicles (FCEVs)."

**BEV (Battery Electric Vehicle)**
"BEV = battery electric vehicle"

**PHEV (Plug-in Hybrid Electric Vehicle)**
"PHEV = plug-in hybrid electric vehicle"
Methodisch: "For plug-in hybrid electric vehicles (PHEVs), which use both electricity and oil-based fuels, only the distance driven in electric mode is considered. This is determined using utility factor (UF) curves reported in the literature, which vary depending on battery size and the vehicle's electric driving range."

**Cars / Passenger Light-Duty Vehicles (PLDVs)**
"PLDV = passenger light-duty vehicle."
"New car sales or registrations exclude used cars."

**Vans / Light Commercial Vehicles (LCVs)**
"LCV = light commercial vehicle."
Abgrenzung: "access to more granular data allowed the reclassification of delivery vans and other vehicles with a gross vehicle weight of 3.5 tonnes and above from light commercial vehicles to medium freight trucks, to match IEA definitions." LCVs decken Fahrzeuge unter 3,5 Tonnen GVW.

**Trucks (Medium und Heavy Freight Trucks)**
"MFT = medium freight truck; HFT = heavy freight truck."
"Both medium and heavy freight truck sales are included." Decken Fahrzeuge ab 3,5 Tonnen GVW.

**Buses**
"Refers to buses with ten or more seats, including both urban and intercity buses."

**2- and 3-Wheelers (2/3Ws)**
"2/3Ws = two/three-wheelers."

**Oil displacement, Mbd**
Einheit: "million barrels of oil per day (mb/d)"

**Oil displacement Mlge**
Einheit: "Million litres gasoline equivalent". Abkürzung: "Lge = litres of gasoline equivalent."

---

## Datenauszug: Ölverdrängung 2016 bis 2025

Quelle: GEVO_EV_2026, region_country = China, category = Historical. Powertrain für Ölverdrängung: EV (aggregiert, enthält BEV und PHEV). Zeilennummern im Sheet in Klammern.

### Ölverdrängung in Mbd (Million barrels per day)

| Jahr | 2/3-Räder | Busse | Pkw | Lkw | Vans |
|------|----------:|------:|----:|----:|-----:|
| 2016 | 0,027 | 0,015 | 0,010 | 0,038 | 0,00018 |
| 2017 | 0,032 | 0,034 | 0,024 | 0,039 | 0,00049 |
| 2018 | 0,040 | 0,047 | 0,050 | 0,051 | 0,00041 |
| 2019 | 0,047 | 0,048 | 0,065 | 0,045 | 0,00052 |
| 2020 | 0,060 | 0,048 | 0,079 | 0,041 | 0,00060 |
| 2021 | 0,080 | 0,052 | 0,150 | 0,045 | 0,00120 |
| 2022 | 0,071 | 0,056 | 0,240 | 0,072 | 0,00200 |
| 2023 | 0,089 | 0,053 | 0,370 | 0,073 | 0,00360 |
| 2024 | 0,088 | 0,052 | 0,520 | 0,093 | 0,00600 |
| 2025 | 0,093 | 0,052 | 0,650 | 0,190 | 0,00800 |

Summe 2025: 0,993 Mbd.

Zeilennummern im Sheet (Mbd, 2025): 2/3-Räder Reihe 7704, Busse Reihe 7720, Pkw Reihe 7736, Lkw Reihe 7748 (Reihe aus historischen Truck-Daten), Vans Reihe 7763.

### Ölverdrängung in Mlge (Million litres gasoline equivalent)

| Jahr | 2/3-Räder | Busse | Pkw | Lkw | Vans |
|------|----------:|------:|----:|----:|-----:|
| 2016 | 1.600 | 910 | 600 | 2.300 | 11 |
| 2017 | 1.900 | 2.000 | 1.500 | 2.300 | 29 |
| 2018 | 2.400 | 2.800 | 3.000 | 3.000 | 25 |
| 2019 | 2.800 | 2.900 | 3.900 | 2.700 | 31 |
| 2020 | 3.600 | 2.900 | 4.700 | 2.400 | 36 |
| 2021 | 4.800 | 3.100 | 9.000 | 2.700 | 69 |
| 2022 | 4.300 | 3.300 | 14.000 | 4.300 | 120 |
| 2023 | 5.300 | 3.200 | 22.000 | 4.400 | 220 |
| 2024 | 5.200 | 3.100 | 31.000 | 5.600 | 360 |
| 2025 | 5.600 | 3.100 | 39.000 | 11.000 | 480 |

Einheit: Mio. Lge. Alle Werte gerundet auf 3 signifikante Stellen, so wie im Sheet.

**Hinweis zur Umrechnung:** Annex A nennt keinen expliziten Konversionsfaktor (Lge zu Barrel oder Lge zu Diesel-Liter). Eine Spalte in Diesel-Barrel wird daher nicht ausgewiesen.

---

## Datenauszug: EV-Bestand 2016 bis 2025

Quelle: GEVO_EV_2026, region_country = China, category = Historical, parameter = EV stock. Einheit: Fahrzeuge.

### Busse (Bestand)

| Jahr | BEV | PHEV | FCEV | EV total |
|------|----:|-----:|-----:|---------:|
| 2016 | 190.000 | 29.000 | 1 | 220.000 |
| 2017 | 280.000 | 30.000 | 340 | 310.000 |
| 2018 | 360.000 | 31.000 | 1.200 | 390.000 |
| 2019 | 430.000 | 32.000 | 2.300 | 460.000 |
| 2020 | 480.000 | 34.000 | 3.300 | 520.000 |
| 2021 | 530.000 | 35.000 | 4.200 | 560.000 |
| 2022 | 570.000 | 36.000 | 5.400 | 600.000 |
| 2023 | 590.000 | 37.000 | 6.600 | 630.000 |
| 2024 | 630.000 | 38.000 | 8.000 | 670.000 |
| 2025 | 670.000 | 40.000 | 8.400 | 710.000 |

### Pkw (Bestand)

| Jahr | BEV | PHEV | FCEV | EV total |
|------|----:|-----:|-----:|---------:|
| 2016 | 470.000 | 170.000 | 0 | 630.000 |
| 2017 | 940.000 | 280.000 | 0 | 1.200.000 |
| 2018 | 1.700.000 | 540.000 | 0 | 2.300.000 |
| 2019 | 2.600.000 | 760.000 | 0 | 3.300.000 |
| 2020 | 3.500.000 | 970.000 | 0 | 4.400.000 |
| 2021 | 6.200.000 | 1.500.000 | 19 | 7.700.000 |
| 2022 | 10.000.000 | 3.000.000 | 240 | 13.000.000 |
| 2023 | 16.000.000 | 5.500.000 | 760 | 21.000.000 |
| 2024 | 22.000.000 | 10.000.000 | 820 | 32.000.000 |
| 2025 | 29.000.000 | 15.000.000 | 840 | 44.000.000 |

### Lkw (Bestand)

| Jahr | BEV | PHEV | FCEV | EV total |
|------|----:|-----:|-----:|---------:|
| 2016 | 64.000 | 0 | 0 | 64.000 |
| 2017 | 130.000 | 0 | 1 | 130.000 |
| 2018 | 170.000 | 0 | 400 | 170.000 |
| 2019 | 190.000 | 31 | 1.800 | 190.000 |
| 2020 | 210.000 | 370 | 3.200 | 210.000 |
| 2021 | 240.000 | 1.700 | 4.300 | 240.000 |
| 2022 | 300.000 | 3.100 | 7.000 | 310.000 |
| 2023 | 380.000 | 6.700 | 10.000 | 380.000 |
| 2024 | 550.000 | 16.000 | 15.000 | 570.000 |
| 2025 | 940.000 | 29.000 | 23.000 | 970.000 |

### 2- und 3-Räder (Bestand)

| Jahr | BEV | EV total |
|------|----:|---------:|
| 2016 | 12.000.000 | 12.000.000 |
| 2017 | 15.000.000 | 15.000.000 |
| 2018 | 19.000.000 | 19.000.000 |
| 2019 | 26.000.000 | 26.000.000 |
| 2020 | 33.000.000 | 33.000.000 |
| 2021 | 42.000.000 | 42.000.000 |
| 2022 | 46.000.000 | 46.000.000 |
| 2023 | 60.000.000 | 60.000.000 |
| 2024 | 66.000.000 | 66.000.000 |
| 2025 | 74.000.000 | 74.000.000 |

### Vans / LCVs (Bestand)

| Jahr | BEV | PHEV | FCEV | EV total |
|------|----:|-----:|-----:|---------:|
| 2016 | 53.000 | 17 | 0 | 53.000 |
| 2017 | 120.000 | 17 | 0 | 120.000 |
| 2018 | 200.000 | 17 | 0 | 200.000 |
| 2019 | 250.000 | 44 | 0 | 250.000 |
| 2020 | 270.000 | 77 | 0 | 270.000 |
| 2021 | 330.000 | 230 | 3 | 330.000 |
| 2022 | 470.000 | 1.700 | 810 | 470.000 |
| 2023 | 130.000 | 3.500 | 2.700 | 130.000 |
| 2024 | 230.000 | 9.100 | 5.000 | 240.000 |
| 2025 | 360.000 | 20.000 | 5.000 | 380.000 |

---

## Datenauszug: Projektion 2035

Quelle: GEVO_EV_2026, region_country = China, category = Projection-STEPS und Projection-CPS, Jahr 2035.

### Ölverdrängung 2035 in Mbd

| Fahrzeugart | STEPS 2035 | CPS 2035 |
|-------------|----------:|--------:|
| 2/3-Räder | 0,19 | 0,19 |
| Busse | 0,18 | 0,18 |
| Pkw | 3,4 | 3,5 |
| Lkw | 0,61 | 0,60 |
| Vans | 0,12 | 0,12 |
| **Summe** | **4,50** | **4,59** |

### Ölverdrängung 2035 in Mlge

| Fahrzeugart | STEPS 2035 | CPS 2035 |
|-------------|----------:|--------:|
| 2/3-Räder | 11.000 | 11.000 |
| Busse | 11.000 | 11.000 |
| Pkw | 200.000 | 210.000 |
| Lkw | 37.000 | 36.000 |
| Vans | 7.200 | 7.200 |

Einheit: Mio. Lge.

---

## Plausibilitätsprüfung

Geprüft: Mbd = Mlge / 158,987 / 365. Toleranz: 2 Prozent.

Ergebnis: Von den geprüften 55 Kombinationen aus Fahrzeugart und Jahr weichen 40 um mehr als 2 Prozent ab. Die Abweichungen liegen zwischen 2,1 Prozent und 7,7 Prozent. Sie sind nicht zufällig verteilt und lassen sich nicht allein durch Nachkommastellenrundung erklären.

Rückrechnung des impliziten Konversionsfaktors (Faktor = Mlge / (Mbd x 365)): Für Lkw ergibt sich in manchen Jahren ein Faktor nahe 158,987 L/bbl (Standard-Barrel = 42 US-Gallonen), in anderen Jahren liegt er auch für Lkw bei 160 bis 166. Für Pkw, Busse und 2/3-Räder liegt der Faktor in den meisten Jahren zwischen 162 und 167 L/bbl. Eine stabile, fahrzeugtypspezifische Differenz ist nicht erkennbar, da auch innerhalb derselben Fahrzeugart der Faktor über die Jahre stark schwankt.

Annex A nennt keinen expliziten Konversionsfaktor. Annex E gibt die Einheit mit "1 Lge = 9,302 kWh" an, was 33,49 MJ/L entspricht. Diese Angabe erklärt die Abweichungen nicht, da weder das Verhältnis 33,49 MJ/L zu einer gängigen Ölenergiedichte noch eine direkte Volumenkonversion auf 162 bis 165 L/bbl führt. Ursache der Abweichungen: ungeklärt. Mbd und Mlge scheinen unabhängig voneinander berechnet und gerundet zu sein, möglicherweise unter Verwendung fahrzeugtypspezifischer interner Parameter, die in den veröffentlichten Anhängen nicht offengelegt werden. Für eigene Rechnungen empfiehlt sich die Nutzung der Mlge-Werte und einer explizit deklarierten Konvention (158,987 L/bbl oder einem aus der Quelle abgeleiteten Faktor).

Vollständige Liste der Abweichungen über 2 Prozent (Jahr, Fahrzeugart, Mbd-Sheet, Mbd-berechnet, Abweichung in Prozent, Sheet-Reihe Mbd / Mlge):

| Jahr | Fahrzeugart | Mbd-Sheet | Mbd-berechnet | Abw. % | Reihe Mbd | Reihe Mlge |
|------|-------------|----------:|--------------:|-------:|----------:|-----------:|
| 2016 | 2/3-Räder | 0,02700 | 0,02757 | 2,1 % | 7695 | 7622 |
| 2016 | Busse | 0,01500 | 0,01568 | 4,5 % | 7711 | 7638 |
| 2016 | Pkw | 0,01000 | 0,01034 | 3,4 % | 7727 | 7654 |
| 2016 | Lkw | 0,03800 | 0,03963 | 4,3 % | 7738 | 7665 |
| 2016 | Vans | 0,00018 | 0,00019 | 5,3 % | 7754 | 7681 |
| 2017 | 2/3-Räder | 0,03200 | 0,03274 | 2,3 % | 7696 | 7623 |
| 2017 | Pkw | 0,02400 | 0,02585 | 7,7 % | 7728 | 7655 |
| 2018 | 2/3-Räder | 0,04000 | 0,04136 | 3,4 % | 7697 | 7624 |
| 2018 | Busse | 0,04700 | 0,04825 | 2,7 % | 7713 | 7640 |
| 2018 | Pkw | 0,05000 | 0,05170 | 3,4 % | 7729 | 7656 |
| 2018 | Vans | 0,00041 | 0,00043 | 5,1 % | 7756 | 7683 |
| 2019 | 2/3-Räder | 0,04700 | 0,04825 | 2,7 % | 7698 | 7625 |
| 2019 | Busse | 0,04800 | 0,04997 | 4,1 % | 7714 | 7641 |
| 2019 | Pkw | 0,06500 | 0,06721 | 3,4 % | 7730 | 7657 |
| 2019 | Lkw | 0,04500 | 0,04653 | 3,4 % | 7741 | 7668 |
| 2019 | Vans | 0,00052 | 0,00053 | 2,7 % | 7757 | 7684 |
| 2020 | 2/3-Räder | 0,06000 | 0,06204 | 3,4 % | 7699 | 7626 |
| 2020 | Busse | 0,04800 | 0,04997 | 4,1 % | 7715 | 7642 |
| 2020 | Pkw | 0,07900 | 0,08099 | 2,5 % | 7731 | 7658 |
| 2020 | Vans | 0,00060 | 0,00062 | 3,4 % | 7758 | 7685 |
| 2021 | 2/3-Räder | 0,08000 | 0,08272 | 3,4 % | 7700 | 7627 |
| 2021 | Busse | 0,05200 | 0,05342 | 2,7 % | 7716 | 7643 |
| 2021 | Pkw | 0,15000 | 0,15509 | 3,4 % | 7732 | 7659 |
| 2021 | Lkw | 0,04500 | 0,04653 | 3,4 % | 7743 | 7670 |
| 2022 | 2/3-Räder | 0,07100 | 0,07410 | 4,4 % | 7701 | 7628 |
| 2022 | Lkw | 0,07200 | 0,07410 | 2,9 % | 7744 | 7671 |
| 2022 | Vans | 0,00200 | 0,00207 | 3,4 % | 7760 | 7687 |
| 2023 | 2/3-Räder | 0,08900 | 0,09133 | 2,6 % | 7702 | 7629 |
| 2023 | Busse | 0,05300 | 0,05514 | 4,0 % | 7718 | 7645 |
| 2023 | Pkw | 0,37000 | 0,37911 | 2,5 % | 7734 | 7661 |
| 2023 | Lkw | 0,07300 | 0,07582 | 3,9 % | 7745 | 7672 |
| 2023 | Vans | 0,00360 | 0,00379 | 5,3 % | 7761 | 7688 |
| 2024 | Busse | 0,05200 | 0,05342 | 2,7 % | 7719 | 7646 |
| 2024 | Pkw | 0,52000 | 0,53420 | 2,7 % | 7735 | 7662 |
| 2024 | Lkw | 0,09300 | 0,09650 | 3,8 % | 7746 | 7673 |
| 2024 | Vans | 0,00600 | 0,00620 | 3,4 % | 7762 | 7689 |
| 2025 | 2/3-Räder | 0,09300 | 0,09650 | 3,8 % | 7704 | 7631 |
| 2025 | Busse | 0,05200 | 0,05342 | 2,7 % | 7720 | 7647 |
| 2025 | Pkw | 0,65000 | 0,67206 | 3,4 % | 7736 | 7663 |
| 2025 | Vans | 0,00800 | 0,00827 | 3,4 % | 7763 | 7690 |

Summenprüfung 2025: Alle Fahrzeugarten zusammen (EV, Mbd) = 0,993 Mbd. GEO 2026, Kapitel 11, wörtlich: "In China alone, EVs reduced oil demand by around 1 mb/d in 2025, which represents a reduction of around 15% compared to what road transport oil demand would have been if only ICEVs were on the road." Abweichung: 0,7 Prozent. Plausibel.

---

## Methodik (Annex A)

Quelle: IEA, Global EV Outlook 2026, Annex A "Oil displacement from electric vehicles". Alle folgenden Angaben verbatim aus dem Originaltext, abgefragt via NotebookLM (Notebook b1b01fbb).

**Definition Ölverdrängung:**
"Electric vehicles (EVs) provide mobility services that would otherwise be delivered by conventional vehicles powered by fossil fuels. As a result, their deployment leads to a reduction in oil consumption."

**Berechnungsmethode:**
"Oil displacement is estimated based on the fuel consumption of conventional vehicles, namely internal combustion engine (ICE) vehicles and hybrid electric vehicles (HEVs), required to travel the same distance as the EV fleet."

"Specifically, oil displacement is calculated by assuming that the total distance (in kilometres) travelled annually by EVs, disaggregated by vehicle type, would otherwise have been travelled by ICE vehicles or HEVs. For plug-in hybrid electric vehicles (PHEVs), which use both electricity and oil-based fuels, only the distance driven in electric mode is considered. This is determined using utility factor (UF) curves reported in the literature, which vary depending on battery size and the vehicle's electric driving range."

"This methodology assumes that EVs replace ICE or hybrid vehicles within the same vehicle type, based on historical data and projected technology trends derived from the model. It also assumes that these vehicles exhibit similar driving behaviour."

**Einheit:** Alle Verbrauchswerte in Annex A in Lge/100 km (litres of gasoline equivalent per 100 km). Aggregierte Ölverdrängung im Berichttext in mb/d (million barrels per day). Annex A verwendet nicht Diesel als separate Einheit.

**Konversionsfaktor (Lge zu Barrel):** Annex A nennt keinen expliziten numerischen Konversionsfaktor. Annex E gibt "1 Lge = 9,302 kWh" (entspricht 33,49 MJ/L) an, aber nur als Hilfsgröße für die TCO-Berechnung bei Pkw, nicht als allgemeiner Umrechnungsfaktor für die Ölverdrängung. Die genaue interne Berechnungskette, die zur Mbd-Spalte führt, ist aus den veröffentlichten Anhängen nicht vollständig rekonstruierbar (siehe Plausibilitätsprüfung).

**Verbrauch und Fahrleistung (global, keine China-spezifischen Werte in Annex A):**

Tabelle: Fuel Economy of Sales (Test Cycle), Lge/100 km

| Fahrzeugart | BEV | PHEV | ICE | HEV |
|-------------|----:|-----:|----:|----:|
| Passenger car | 1,8 | 3,3 | 7,8 | 5,5 |
| Light-commercial vehicle | 2,8 | 5,0 | 11,2 | 7,7 |
| Bus | 10,1 | 16,1 | 30,8 | 26,5 |
| Medium freight truck | 8,9 | 9,9 | 23,1 | 20,1 |
| Heavy freight truck | 14,7 | 26,8 | 40,9 | 35,3 |
| Two- or three-wheeler | 0,4 | n.a. | 1,7 | n.a. |

Tabelle: Annual Mileage, tausend km pro Jahr

| Fahrzeugart | BEV | PHEV | ICE | HEV |
|-------------|----:|-----:|----:|----:|
| Passenger cars | 12,5 | 12,1 | 12,0 | 12,8 |
| Light-commercial vehicles | 24,4 | 23,3 | 16,2 | 23,8 |
| Buses | 27,6 | 12,8 | 19,9 | 36,4 |
| Medium freight trucks | 45,5 | 26,9 | 22,7 | 41,9 |
| Heavy freight trucks | 45,4 | 30,1 | 37,2 | 28,2 |
| Two- and three-wheelers | 5,6 | n.a. | 6,1 | n.a. |

**Erdgasfahrzeuge (NGV):** Annex A berücksichtigt keinen separaten Basiszähler für Fahrzeuge mit Erdgas. Die Tabellen nennen ausschließlich "Internal combustion engine" und "Hybrid vehicle" als konventionelle Vergleichsfahrzeuge (jeweils in Lge/100 km, also flüssige Kraftstoffe). Erdgasbusse und Erdgas-Lkw werden im Haupttext des GEO 2026 als eigenständige Kategorie erwähnt, fließen aber nicht als separate Baseline in die Ölverdrängungsrechnung ein.

**Kapitel 11 (Implications of the EV outlook), Kernsätze zur Ölverdrängung:**
"...the global fleet of EVs was responsible for displacing around 1.7 million barrels of oil per day (mb/d) in 2025, equivalent to Indonesia's total oil demand in 2025."
"In China alone, EVs reduced oil demand by around 1 mb/d in 2025, which represents a reduction of around 15% compared to what road transport oil demand would have been if only ICEVs were on the road."
"Electric passenger cars and LDVs account for about 80% of total oil displacement."
"Still, electric trucks and buses together displace around 1.3 mb/d in the CPS in 2035; in the STEPS, this is around 1.5 mb/d, and in the NZE Scenario, nearly 3.5 mb/d."

---

## Methodik (Annex E): China-spezifische Pkw-Werte

Quelle: IEA, Global EV Outlook 2026, Annex E "Costs and financial assumptions for home charging and gasoline refuelling". Abgefragt via NotebookLM (Notebook b1b01fbb).

Annex E enthält eine Tabelle (Table 5) mit regionalen Werten für Pkw. Verbatim aus der Fußnote:
"Notes: Lge = litre of gasoline equivalent. 1 Lge = 9.302 kWh. Fuel economy values are based on weighted average for the specific regions for passenger cars."

Chinesische Werte aus Table 5 (Pkw, verbatim):

| Region | kWh/km (BEV) | Lge/100 km (ICEV) | km/Jahr |
|--------|:------------:|:-----------------:|--------:|
| China | 0,16 | 5,3 | 8.000 |

Zum Vergleich: globaler Annex-A-Wert für ICE-Pkw 7,8 Lge/100 km; für BEV-Pkw 1,8 Lge/100 km (kein China-spezifischer Wert in Annex A).

**Busse und Lkw:** Annex E enthält keine China-spezifischen Werte für Busse oder Lkw. Für diese Fahrzeugarten gelten ausschließlich die globalen Werte aus Annex A: Bus ICE 30,8 Lge/100 km, BEV 10,1 Lge/100 km; Heavy Truck ICE 40,9 Lge/100 km, BEV 14,7 Lge/100 km. Die jährliche Fahrleistung in Annex A ist ebenfalls ein globaler Wert ohne China-Aufgliederung.

**Hinweis:** Der Wert 10,1 Lge/100 km für BEV-Busse in Annex A ist der Stromverbrauch des Elektrobusses in Benzinäquivalent, nicht der Verbrauch des ersetzten Dieselbusses. Für die Berechnung der Ölverdrängung zählt der Verbrauch des ersetzten Verbrennungsmotors (30,8 Lge/100 km).

---

## WEO 2026 Box 1.3

Quelle: IEA, World Energy Outlook 2026, Box 1.3 "Structural changes or short-term shifts? How oil demand is being avoided in the transport sector". Abgefragt via NotebookLM (Notebook b1b01fbb, Quelle 6c2b103b). Seitenangabe nicht aus dem Text extrahierbar.

**Globale Ölverdrängung 2026, verbatim:**
"Global oil savings from EVs reached 1.8 mb/d in 2025 and are expected to rise to around 2.3 mb/d in 2026."

**China 2026, Wert und Kraftstoffaufteilung, verbatim:**
"Together, these shifts are expected to generate oil savings from EVs of around 1.5 mb/d in 2026, with 75% coming from reduced use of gasoline and 25% from diesel (Figure 1.11)."

Einheit: mb/d (million barrels per day). Benzinanteil: 75 Prozent (rund 1,125 mb/d). Dieselanteil: 25 Prozent (rund 0,375 mb/d).

Figure 1.11 Titel verbatim: "Gasoline car sales, electric share of heavy truck sales and oil savings from EVs by oil product in China, 2015-2026e"

Figurentext verbatim: "Gasoline car sales in China have fallen to a third of their peak, while electric heavy trucks are set to exceed 35% market share, cutting diesel demand by around 250 kb/d"

---

## Quellenverzeichnis

1. IEA, Global EV Outlook 2026, IEA, Paris, 20. Mai 2026, https://www.iea.org/data-and-statistics/data-product/global-ev-outlook-2026, Licence: Terms of Use for Non-CC Material. Datenabruf über Google Sheets, Stand 28.12.2026.
2. IEA, Terms of Use for Non-CC Material, https://www.iea.org/terms/terms-of-use-for-non-cc-material, abgerufen 28.12.2026.
3. IEA, Global EV Outlook 2026, Annex A und Annex E (via NotebookLM, Notebook b1b01fbb).
4. IEA, World Energy Outlook 2026, Box 1.3, veröffentlicht 19. November 2026, https://www.iea.org/reports/world-energy-outlook-2026 (via NotebookLM, Notebook b1b01fbb).
