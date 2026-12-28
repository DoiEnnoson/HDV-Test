# Oil Displacement Model: Methodology

Version 1.3, 27 December 2026.

Internal decision rationale: `docs/pkw_entscheidungen.md` and `docs/entscheidungen.md`.

---

## 1. What the section shows

The charts on this page show how much fuel China's growing fleet of electric vehicles is not burning. The model covers passenger cars (BEV, PHEV, EREV) and trucks weighing 3.5 tonnes or more. All displacement figures are in barrels per day of fuel: gasoline for cars, diesel for trucks. No conversion from fuel to crude oil takes place in the main charts; the reason is in section 5.

Five charts are shown: monthly gasoline displacement by passenger cars; monthly primary energy balance for cars; combined quarterly displacement for cars plus trucks; quarterly displacement for trucks only; and the quarterly primary energy balance for cars plus trucks together. The annual tile adds a full-year total in million barrels.

---

## 2. Data

Passenger car sales come from CPCA (China Passenger Car Association), monthly, broken down by BEV, PHEV, and EREV. The series starts in November 2016. CPCA reported EREV separately from January 2025 onwards; before that date, they are included in the PHEV column. Sales before November 2016 exist but make up less than 1 percent of today's on-road fleet.

Truck sales come from the ICCT Global EV Market Monitor, quarterly, broken down by heavy trucks (above 12 t GVW) and medium trucks (3.5 to 12 t GVW). The series starts in Q1 2020. Fuel cell vehicles are counted alongside battery-electric vehicles; they represent a small share of sales and fall within the model's margin of uncertainty.

---

## 3. Passenger cars

### Fleet model

Each monthly cohort of car sales survives according to a Weibull survival function:

```
S(age) = exp(-((age / 14.9) ^ 2.5))
```

The scale parameter 14.9 years corresponds to a median scrapping age of roughly 12.9 years. The shape parameter 2.5 is shared with the truck model. Both are based on Chinese vehicle scrappage data (Zheng et al. 2019; Liu et al. 2025). The surviving fleet in any given month is the sum of all past monthly cohorts, each weighted by their survival probability.

### Plug-in hybrids and range extenders

PHEV and EREV do not eliminate fuel use; they substitute it in electric mode. The fraction of kilometres driven on electricity is called the utility factor (UF). The model uses UF = 0.55 for both PHEV and EREV, based on national telematics data from the Annual Report on the Big Data of New Energy Vehicles in China 2024, as cited by Ember. CPCA does not distinguish PHEV and EREV before January 2025, so a single UF applies to both. Sensitivities: 0.64 (Carbon Brief 2026); 0.88 for EREV in Shanghai (Ge et al. 2026).

### Displacement per vehicle

The model assumes each electric car replaces one conventional car of the same type, travelling the same distance. No additionality discount is applied. Neither the IEA, the Banca d'Italia (QEF 1080, 2026), nor Ember use one for China. A discount of 10 percent, used in earlier versions of this model, would reduce the passenger car estimate by roughly 50,000 barrels per day, but no published dataset for China supports a specific value for the share of EVs purchased as second cars or first-time purchases.

### Annual mileage

Both fuel displacement and electricity consumption use the same annual mileage of 12,300 km per vehicle. The figure comes from Ou et al. (2019), who recorded odometer readings at dealers and divided by the elapsed calendar time since each vehicle was sold. Because the denominator is calendar time rather than driving time, standstill days for repair or seasonal non-use are already included in the figure. The value is also used by Ember for China (Ember EV Sales Methodology). No additional availability factor is applied; doing so would reduce standstill time twice.

More recent evidence suggests electric cars today likely drive more than this average. The upper sensitivity is 14,000 km.

### Fuel consumption

The model assigns 6.2 litres per 100 km to the displaced conventional car. This is an estimate. The IEA's on-road fleet consumption figure for China is 5.3 litres-equivalent per 100 km (GEO 2026, Annex E, for cost comparison purposes). The new-vehicle test cycle figure listed in GEO 2026 Annex A is 7.8 litres per 100 km. A cross-check: at 12,300 km and 6.2 litres per 100 km, the model implies 763 litres per car per year. From observed national gasoline consumption and fleet size, the Banca d'Italia (QEF 1080) derives a figure of at most roughly 725 litres, which also includes motorcycles and light commercial vehicles. The 5 percent difference is within fleet-size uncertainty. Sensitivity range: 5.3 to 7.8 litres per 100 km.

### Displacement formula

```
fuel_bpd = displaced_fleet x (12300 / 365) x (6.2 / 100) / 158.99
```

Here `displaced_fleet = BEV_fleet + (PHEV_fleet + EREV_fleet) x 0.55`, and 158.99 is litres per barrel.

---

## 4. Trucks ≥ 3.5 t

### Two segments

Heavy trucks cover all vehicles above 12 tonnes GVW (the ICCT definition). Medium trucks cover 3.5 to 12 tonnes. Each has its own parameter set.

### Fleet model

The same Weibull structure applies. For heavy trucks, the scale parameter is 9.8 years, corresponding to a median scrapping age of roughly 8.5 years (Peng et al. 2024). For medium trucks, the scale parameter is 11.0 years (median roughly 9.5 years). Both use shape parameter k = 2.5.

Quarterly cohorts replace monthly cohorts. Vehicles sold in a quarter enter the fleet at age zero in that quarter. No availability factor is applied: the mileage figures from the sources are annual averages over a full calendar year.

### Heavy trucks: parameters

| Parameter | Value | Source |
|---|---|---|
| Annual mileage | 95,900 km | ICCT ID-637, Table C1, weighted 73% tractor-trailers (119,000 km) and 27% dump trucks (33,500 km) |
| Sensitivity (lower mileage) | 65,000 km | CATARC (Zhao & Ren 2022), cited in ICCT ID-455 (2025), p. 8 |
| Diesel consumption | 36.6 L/100 km | ICCT ID-637, Table A1, CHTC test cycle, weighted mix |
| Sensitivity (upper) | 40.6 L/100 km | ICCT ID-637, heavier dump truck class |
| Displacement factor delta | 0.78 | Gas truck kilometre share in existing fleet 2024 |
| Electricity consumption | 145.0 kWh/100 km | ICCT ID-637, Table B2, weighted |
| Weibull lambda | 9.8 years | Peng et al. 2024 |

The model uses an annual mileage of 95,900 km for heavy trucks. This is the weighted average of the mileages that ICCT study ID-637 assumes for tractor-trailers (119,000 km) and dump trucks (33,500 km), weighted by their 2026 sales shares (73 and 27 percent respectively). These are modelling assumptions for the first five years of operation, not measured values. Measured mileages for electric trucks in China fall in the same range: around 30,000 km for dump trucks in construction waste transport, and 68,000 to 180,000 km for tractor-trailers in coal haulage (ICCT ID-546). Lower sensitivity: 65,000 km, the average for heavy trucks in long-haul transport according to a CATARC report (cited in ICCT ID-455).

The diesel consumption figure is the weighted average for the 2026 heavy ZEV sales mix: 73 percent tractor-trailers (39.5 L/100 km) and 27 percent dump trucks and concrete mixers, assigned to the lighter class (28.7 L/100 km, ID-637 Table A1). Concrete mixers are assigned to the dump truck class as specified in ID-637 Footnote 2. Using the heavier class for dumpers raises the weighted consumption to 40.6 L/100 km and adds roughly 20,000 barrels per day to the heavy truck estimate.

### Heavy trucks: displacement factor

The displacement factor (delta = 0.78) for heavy trucks is not an additionality discount. It reflects the fuel mix of the existing heavy truck fleet. Heavy trucks in China operate on two fuels: diesel and liquefied natural gas (LNG). An electric truck displaces one truck purchase. If that purchase would have been an LNG truck, the displaced commodity is gas, not oil. The factor 0.78 is the diesel share of heavy truck kilometres in 2024; the remaining 22 percent were LNG trucks. The result: only 78 percent of heavy ZEV displacement is counted as oil displacement.

This is different from the additionality question for passenger cars (would the driver have bought a conventional car at all?). That question has no data basis for China and no discount is applied. The LNG question for heavy trucks has a data basis: fleet kilometre shares.

### Medium trucks: parameters

| Parameter | Value | Source |
|---|---|---|
| Annual mileage | 42,000 km | ICCT ID-637, Table C1, solo trucks 3.5–4.5 t |
| Diesel consumption | 11.0 L/100 km | ICCT ID-637, Table A1, solo trucks 3.5–4.5 t |
| Displacement factor delta | 1.0 | LNG plays no significant role in this segment |
| Electricity consumption | 28.7 kWh/100 km | ICCT ID-637, Table B2, solo trucks 3.5–4.5 t |
| Weibull lambda | 11.0 years | Peng et al. 2024 |

The electric trucks in the ICCT medium category are predominantly urban delivery vehicles. ICCT reports a 25 percent zero-emission share for utility vehicles (mostly delivery vans) in H1 2025, compared to 5 percent for solo trucks and 2–3 percent for medium dump trucks. The 3.5 to 4.5 t class represents the core of the electric medium fleet.

### Time series end date

The combined passenger car plus truck chart ends with the last ICCT quarter for which data are available. When ICCT publishes new data, the passenger car series is extended to match.

---

## 5. Combined figure, full-year estimate, and crude equivalent

### Combined chart

The chart stacks quarterly gasoline (cars) and diesel (trucks) displacement, ending with the last ICCT quarter. The passenger car series is aggregated from monthly to quarterly by taking the arithmetic mean of fuel_bpd across the three months of each quarter.

### Full-year estimate

The annual tile covers all twelve months of the target year. For months after the last historical car sales entry, the model repeats the most recent month's sales at a constant rate. For quarters after the last ICCT entry, it repeats the most recent quarter's sales. Projected periods carry a "projected" flag in the output CSV. The tile note shows the last actual month for cars and the last actual quarter for trucks.

### Crude oil equivalent

One barrel of crude oil enters a refinery and yields multiple products simultaneously: gasoline, diesel, naphtha, residual fuel, and others. The combined displacement, in fuel barrels, is converted to a crude oil equivalent using:

```
crude_equivalent = fuel_displaced x 0.961
```

The factor 0.961 corresponds to a 4.1 percent processing gain at an Asian cracking refinery (IEA Refinery Margin Methodology, June 2026). Range: 0.941 (6.3 percent gain, EIA USA basis) to 0.980 (2 percent gain, conservative).

Converting fuel displacement to crude by dividing by the refinery yield of a single product, such as gasoline, would assign the entire crude barrel to that fraction alone and count the same barrel twice. Earlier versions of this page reported a substantially higher figure using that method. The approach used here avoids this by applying the processing gain directly to the total fuel barrel.

This number is not the actual reduction in Chinese crude oil imports or refinery runs. Chinese refineries respond to lower transport fuel demand partly by increasing petrochemical output rather than reducing crude throughput. The crude equivalent is an order-of-magnitude comparison, not a forecast for imports.

---

## 6. Primary energy balance

The energy balance follows the Physical Energy Content method. It compares the primary energy saved by not burning fuel with the primary energy required to generate and deliver the electricity driving the vehicles.

### Fuel savings

```
PE_saved = fleet x (km_year / 365) x days_in_period x (f_ice / 100) x delta x LHV_fuel x WTT_fuel
```

| Parameter | Petrol | Diesel |
|---|---|---|
| LHV (kWh/litre) | 8.92 | 9.80 |
| WTT factor | 1.24 (JEC WTW v5, pathway COG1) | 1.26 (JEC WTW v5) |

The WTT multiplier covers upstream energy for extraction, refining, and transport of the fuel.

### Electricity cost

```
PE_added = fleet x (km_year / 365) x days_in_period x (kwh_100km / 100) x grid_factor
```

Electricity consumption per vehicle: 16.0 kWh/100 km (cars), 145.0 kWh/100 km (heavy trucks, weighted), 28.7 kWh/100 km (medium trucks). The grid factor converts final electricity consumption to primary energy at the grid level. It declines as China's generation mix shifts away from coal:

| Year | Grid factor |
|---|---|
| 2020 | 2.10 |
| 2025 | 1.80 |
| 2030 | 1.50 |
| 2035 | 1.30 |
| 2040 | 1.15 |
| 2060 | 1.03 |

Intermediate years are linearly interpolated; for 2026 the value is 1.74. No separate charging losses are added: they are implicitly included in the on-vehicle consumption figures.

Net savings: `PE_net = PE_saved - PE_added`

---

## 7. What the model does not include, and why

**Buses.** Buses are not included in the model, the charts or the annual estimate. An estimate based on official data puts diesel displacement by battery-electric city buses at about 22 million barrels in 2025, or roughly 60,000 barrels per day (about 21 million barrels crude equivalent). The calculation uses the average battery-electric city bus fleet in 2025 (about 495,000 vehicles, from 487,500 at end-2024 and about 501,600 at end-2025, MoT Statistical Bulletins 2024 and 2025). Mileage is the average for all city buses of about 51,000 km per year, derived from total operating distance and fleet size in the MoT Statistical Bulletin 2019. 2019 is the last year before the pandemic for which the ministry reported this figure. Values for 2020 and 2021 are depressed by COVID-19 restrictions, and the figure has not been reported since 2022. Fuel use of a conventional diesel city bus is 31.4 L/100 km, based on real-world measurements in Nanjing (Yang et al. 2016). Only 44 percent of the electric buses are counted as replacing diesel, because the remaining fossil city bus fleet runs mostly on natural gas (diesel share of diesel and natural gas buses in the MoT fleet composition for 2025; between 41 and 51 percent from 2017 to 2025). A survey of electric bus operators by ICCT finds a higher mileage of about 62,000 km per year, which would raise the estimate to about 73,000 barrels per day. Carried forward to 2026, buses would raise the annual estimate from 308.6 to about 331 million barrels of fuel, and from 296.6 to about 318 million barrels crude equivalent. Not covered are hybrid, fuel cell and trolley buses as well as intercity coaches (61,300 new-energy coaches at end-2025). For comparison, IEA data put oil displacement by electric buses in China at about 0.05 mb/d in 2025, in gasoline equivalent. This figure includes intercity buses, and the IEA does not publish its parameters for China.

**Two- and three-wheelers.** China operates several hundred million electric two- and three-wheelers. A large part of the substitution took place years before the CPCA series used here begins. Fleet survival curves and consistent baseline fuel figures are not available to this model. The IEA includes this segment, which likely explains part of the difference to IEA totals.

**Light commercial vehicles below 3.5 t.** This category, covering small vans and pickups, is not captured in the CPCA passenger car series. No consistent monthly time series is available.

**LNG trucks.** The model counts electric heavy trucks against the diesel portion of the fleet only (delta = 0.78). LNG trucks displaced by electric trucks are not counted as oil displacement, because they do not consume diesel.

**Construction machinery, ships, rail shift.** These are outside the scope of the road transport model.

---

## 8. Comparison with other estimates

The figures in this section are for context only. They do not appear in the charts or the annual tile.

**IEA (WEO 2026, Box 1.3).** The IEA projects oil savings from EVs in China at 1.5 mb/d for the full year 2026, covering all road vehicle segments, with 75 percent from gasoline and 25 percent from diesel. The gap from this model falls almost entirely on the gasoline side. It has two main sources: the IEA includes electric two-wheelers (a large segment this model does not cover), and the new-vehicle test cycle figure listed in GEO 2026 Annex A is 7.8 L/100 km, compared to the fleet estimate of 6.2 L used here. For the full year 2026, the truck layer of this model displaces roughly 0.31 mb/d of diesel, close to the IEA's diesel figure of about 0.375 mb/d. Buses, which this model does not yet include, would add to that and could bring the model's diesel figure above the IEA's. The IEA does not publish its assumptions for Chinese trucks, so the two figures cannot be reconciled in detail.

**Banca d'Italia (QEF 1080, Bencivelli, L., D'Orazio, A., Emiliozzi, S., Gazzani, A.; November 2026).** The paper estimates passenger car oil displacement for China in 2025 at 0.46 mb/d using a top-down method: observed national gasoline consumption is compared against a counterfactual scenario without EV adoption since 2015. The bank calculates displacement from the gasoline balance, without an assumed mileage figure. When this model is calibrated to comparable assumptions (UF = 1.0 for PHEV, no displacement discount), it produces 0.48 mb/d for 2025, a difference below 5 percent. The two independent methods converge at the same order of magnitude.

**Kpler.** Kpler has published an estimate of around 640,000 to 650,000 barrels per day of gasoline displacement for China in 2026, annual average. The methodology is not public. This model treats it as a rough plausibility check only.

---

## 9. Main uncertainties

**Fuel consumption per car.** The 6.2 L/100 km is an estimate. The sensitivity range 5.3 to 7.8 L/100 km corresponds to −15 to +26 percent, translating to roughly −75,000 to +134,000 b/d in the passenger car estimate.

**Annual mileage.** The source data are from 2018. Electric cars today likely drive more than conventional cars. At 14,000 km instead of 12,300 km, the passenger car estimate rises by roughly 14 percent.

**Utility factor.** The 0.55 figure is a national average from telematics data. Regional and vehicle-class variation is real. The Carbon Brief estimate is 0.64 (Carbon Brief 2026); a Shanghai study found 0.88 for range extenders (Ge et al. 2026).

**Truck mileage.** The heavy truck annual mileage of 95,900 km is a weighted modelling assumption from ICCT ID-637. At the lower sensitivity of 65,000 km, the heavy truck estimate falls by roughly 32 percent, reducing total displacement by approximately 79,000 b/d in Q2 2026 and the annual 2026 estimate by roughly 36 million barrels.

**Truck projection.** For quarters without ICCT data, the model repeats the last actual quarter's sales. If ICCT reports a significantly different value for later quarters, the full-year estimate changes accordingly.

---

## 10. Sources

Bencivelli, L., D'Orazio, A., Emiliozzi, S., Gazzani, A. (2026). Electric vehicle adoption and shrinking China's oil footprint. Banca d'Italia Questioni di Economia e Finanza (QEF) No. 1080, November 2026.

Carbon Brief (2026). Analysis: China's CO2 emissions fall in Q2 2026 due to plummeting oil use. Carbon Brief. https://www.carbonbrief.org/analysis-chinas-co2-emissions-fall-in-q2-2026-due-to-plummeting-oil-use/

Ember (2026). EV Sales Methodology. Ember.

Ge, S., Deng, Y., Ma, M. (2026). Quantifying real-world energy use and CO2 emissions of electric vehicles via a city-scale bottom-up framework. arXiv:2605.29266. https://arxiv.org/abs/2605.29266

IEA (2026). Global EV Outlook 2026. International Energy Agency. Annexes A and E.

IEA (2026). World Energy Outlook 2026, Chapter 1, Box 1.3 and Figure 1.11. International Energy Agency.

IEA (2026). Refinery Margin Methodology, June 2026. International Energy Agency.

ICCT (2026). ID-637: Liu et al., Zero-emission heavy-duty vehicles in China: performance and fuel use, November 2026. International Council on Clean Transportation.

ICCT (2025). ID-455: Pei, Y., Wu, S., Liu, L. Electrifying on-road freight: Straight trucks in long-haul transport in Yangtze River Delta, China. International Council on Clean Transportation. [Jahr laut NLM: Dezember 2025. Pfad auf ICCT-Website laut Hado: 2026/01; manuell zu prüfen.]

ICCT (2026). ID-546: Pei, Y. et al. Electrifying on-road freight in China: A meta-analysis of use cases. International Council on Clean Transportation, August 2026. https://theicct.org/wp-content/uploads/2026/06/ID-546-%E2%80%93-China-meta-analysis_report_final.pdf

ICCT (2024). ID-137: Mao, S., Rodríguez, F. Electrifying public transit: Zero-emission bus operations, charging, and maintenance in Chinese cities. International Council on Clean Transportation, October 2024. https://theicct.org/publication/rw-use-cases-for-zero-emission-buses-operations-charging-and-maintenance-in-chinese-cities-oct24/

ICCT (2026). Global EV Market Monitor. International Council on Clean Transportation.

JEC (2020). JEC Well-to-Wheels Report v5. Joint Research Centre / EUCAR / CONCAWE.

Liu, J., Zhou, N., Ma, M., You, K. (2025). Decarbonizing China's private passenger vehicles: A dynamic material flow assessment of metal demands and embodied emissions. arXiv:2512.24332. https://arxiv.org/abs/2512.24332

Ma, Q. et al. (2022). The Characteristics of Light-Duty Passenger Vehicle Mileage and Impact Analysis in China from a Big Data Perspective. Atmosphere 13(12), 1984.

MoT (2019). 2019年交通运输行业发展统计公报 (Statistical Bulletin on the Development of Transportation Industry 2019). Ministry of Transport of the People's Republic of China, June 2020. https://xxgk.mot.gov.cn/jigou/zhghs/202006/t20200630_3321335.html

MoT (2024). 2024年交通运输行业发展统计公报 (Statistical Bulletin on the Development of Transportation Industry 2024). Ministry of Transport of the People's Republic of China, June 2025. https://xxgk.mot.gov.cn/jigou/zhghs/202506/t20250610_4170228.html

MoT (2025). 2025年交通运输行业发展统计公报 (Statistical Bulletin on the Development of Transportation Industry 2025). Ministry of Transport of the People's Republic of China, June 2026. https://xxgk.mot.gov.cn/jigou/zhghs/202606/t20260618_4207752.html

National Big Data Alliance of New Energy Vehicles (2024). Annual Report on the Big Data of New Energy Vehicles in China 2024.

Ou, X. et al. (2019). Intensity and daily pattern of passenger vehicle use by region and class in China. Mitigation and Adaptation Strategies for Global Change.

Peng, Y., Liu, H., Huang, X. (2024). Research Method for Classification and Survival Rate of Heavy Commercial Vehicles in China. Transport Research, Vol. 10, Issue 3, pp. 29–36. DOI: 10.16503/j.cnki.2095-9931.2024.03.004

Yang, L., Zhang, S., Wu, Y., Hao, J. et al. (2016). Evaluating real-world CO₂ and NOₓ emissions for public transit buses using a remote wireless on-board diagnostic (OBD) approach. Environmental Pollution 218, 453–462. https://doi.org/10.1016/j.envpol.2016.07.025

Zheng, J. et al. (2019). Survival rate of China passenger vehicles: A data-driven approach. Energy Policy 129, 587–597.

Based on IEA data from IEA (2026) Global EV Outlook 2026, https://www.iea.org/data-and-statistics
