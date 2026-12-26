# vagalBrake — Bauteil-Vorschläge für fehlende Blöcke

Stand: 2026-12-26. **Ausdrücklich Vorschläge für die Fachprüfung, keine
Entscheidung, keine Bauanleitung, keine Stimulationsparameter.**
Kandidaten mit Hersteller, Datenblatt-Quelle, Gehäuse, Schlüssel-Specs,
Vor-/Nachteilen und offenen Nachweisen. Werte sind Herstellerangaben und
gegen aktuelles Datenblatt und Bestellvariante zu verifizieren.
Unsicheres ist markiert. Anforderungen: siehe
[component-specs.md](component-specs.md) und
[safety-architecture.md](safety-architecture.md).

## 1. Unabhängiges Strom-/Dauer-Limit

### TI TPS2553 / TPS2553-1 (Latch-off)
- Hersteller: Texas Instruments. Datenblatt:
  https://www.ti.com/lit/ds/symlink/tps2552.pdf?HQS=ti-null-null-sf-df-pf-sep-wwe&ts=1778790434744
- Gehäuse: SOT-23-6 (2,90 × 1,60 mm) oder WSON-6 (2,00 × 2,00 mm).
- Specs: einstellbares Limit 75 mA–1,7 A typ. per Widerstand,
  2,5–6,5 V, Ansprechzeit ~2 µs typ., FAULT-Ausgang, -1-Version
  Latch-off statt Konstantstrom.
- Vorteil: echte Hardware-Grenze unabhängig von Firmware, klein,
  Latch-off passt zu Fail-safe statt Weiterbetrieb.
- Nachteil: Limit-Untergrenze 75 mA kann über dem nötigen
  Normalbereich liegen (**offen, Fachprüfung**); Genauigkeit bei
  kleinen Limits schlechter als ±6 % bei 1,7 A.
- Nachweis offen: Toleranzbudget über Temperatur, Verhalten bei
  eigenem Bauteilausfall (Fail-Short des Schalters).

### Analog Devices LTC4365 (OV/UV-Controller)
- Hersteller: Analog Devices. Quelle:
  https://www.analog.com/media/en/technical-documentation/user-guides/dc1555af.pdf
- Gehäuse: DFN-8 3 × 2 mm oder TSOT-23-8, externe MOSFETs nötig.
- Specs: Betrieb 2,5–34 V, Schutz bis 60 V / −40 V, ~125 µA,
  einstellbare OV/UV-Schwellen, FAULT-Ausgang.
- Vorteil: Spannungsfenster statt nur Strom, divers zu TPS2553.
- Nachteil: kein Strom-Limit allein, externe MOSFETs sind eigene
  Fehlerquelle, mehr Fläche.
- Nachweis offen: MOSFET-Fail-Verhalten, Schwellen-Qualifizierung.

### TI TPL5110 (Dauer-Limit / Hardware-Timer)
- Hersteller: Texas Instruments. Datenblatt:
  https://www.mouser.jp/datasheet/2/405/1/tpl5110-3382976.pdf
- Gehäuse: SOT-23-6 (3,00 × 3,00 mm).
- Specs: 1,8–5,5 V, 35 nA typ., Intervalle 100 ms–7200 s per
  Widerstand, One-Shot-Modus, MOSFET-Treiber.
- Vorteil: Dauerbegrenzung in Hardware, Nanopower, unabhängig von
  ESP32-Firmware.
- Nachteil: Power-Gating-Timer, kein Sicherheitsbauteil im engeren
  Sinn; DONE-Pfad darf nicht von derselben Firmware abhängen, die
  begrenzt wird (**Designfrage Fachprüfung**).
- Nachweis offen: Verhalten bei hängendem DONE, Toleranz.

## 2. Zwei diverse Trennelemente / Opferwiderstand (Fail-Open)

Diversität ist die Anforderung: unterschiedliches Prinzip, nicht zwei
gleiche Sicherungen.

### Bourns SF-1206F (Chip-Sicherung, fast acting)
- Hersteller: Bourns. Datenblatt:
  https://my.avnet.com:443/wcm/connect/10a0490a-d6e3-4c30-a6e6-9098a1417590/Bourns-SF-1206F-M-Series-Fast-Acting-SMD-Fuse-Family-EN-Datasheet.pdf?MOD=AJPERES&CVID=nPBHq8o
- Gehäuse: 1206 (3,2 × 1,6 mm). Specs: Schmelzfilm auf Keramik,
  definierte I²t-Kennlinie, −55 bis +125 °C (M-Serie).
- Vorteil: definiertes Fail-Open-Prinzip, klein, SMD.
- Nachteil: Auslöse-Energie muss weit über Normalbetrieb und weit
  unter Schadensgrenze liegen — beides unqualifiziert (**offen**).
- Nachweis offen: Fail-Open über Alterung/Feuchte, Teilauslösung.

### Littelfuse 0603L (PPTC, rückstellbar)
- Hersteller: Littelfuse. Quelle:
  https://www.manuallib.com/file/littelfuse-0603l-series-datasheet/
- Gehäuse: 0603. Specs: Hold 0,01–0,50 A, Trip 0,05–1,00 A,
  −40 bis +85 °C, Oberfläche im Trip bis 125 °C.
- Vorteil: divers zur Schmelzsicherung, begrenzt statt trennt,
  rückstellbar für Diagnose.
- Nachteil: **kein echtes Trennen**, Leckstrom im Trip, heiß im
  Fehlerfall, Widerstand driftet nach Trip. Als alleiniges
  Trennelement ungeeignet, nur als diverse zweite Schicht denkbar.
- Nachweis offen: Trip-Temperatur im geschlossenen Gehäuse.

### Vishay NFR25 / NFR25H (fusible resistor, Opferwiderstand)
- Hersteller: Vishay BCcomponents. Datenblatt:
  https://www.mouser.ee/datasheet/2/427/nfr25-1761886.pdf
- Gehäuse: axial bedrahtet, Körper ~6,5 mm. Specs: 0,22 Ω–15 kΩ,
  ±5 %, 0,33 W / 0,5 W, flammhemmend, Fusing-Kennlinien im
  Datenblatt.
- Vorteil: entspricht Cagatays Opferwiderstand-Konzept, im Kabel
  räumlich getrennt von der PCB.
- Nachteil: bedrahtet/groß, Fusing-Streuung groß, Auslösung ist
  thermisch langsam; „unter allen Umständen bricht er“ ist damit
  **nicht bewiesen**.
- Nachweis offen: zerstörende Prüfung an realen Teilen, Fail-Open
  vs. Fail-Short, Alterung.

### Panasonic EYP / SEFUSE SF (Thermosicherung, diverse dritte Option)
- Hersteller: Panasonic / NEC-SEFUSE. Quellen:
  https://datasheet.octopart.com/EYP-2BN127-Panasonic-datasheet-156215528.pdf
  https://www.scribd.com/document/482724917/SEFUSE-SF-SERIES-Datasheet-pdf
- Gehäuse: axial, Metallkörper. Specs: Auslösetemperaturen ab
  ~70 °C (SF70E) bzw. 82 °C (EYP2BN082), einmalig, nicht
  rückstellbar.
- Vorteil: Temperatur als diverse Auslösegröße statt Strom.
- Nachteil: Auslösetemperaturen liegen über den
  Simulations-Referenzwerten (40/45 °C) — schützt Gerät/Zelle,
  nicht Haut (**offen, Fachprüfung**); groß für Anhänger.
- Nachweis offen: Einbauort, thermische Kopplung, Verfügbarkeit
  (EYP teils abgekündigt, **prüfen**).

## 3. Temperatur-Sensor + Latch

### TI TMP1075 / TMP1075N
- Hersteller: Texas Instruments. Datenblatt:
  https://www.ti.com/lit/ds/symlink/tmp1075.pdf?ts=1729412948734
- Gehäuse: WSON-8 2 × 2 mm, N-Version SOT563 1,6 × 1,6 mm.
- Specs: I2C, ±1 °C max −40 bis +110 °C, ALERT-Pin,
  1,7–5,5 V (N: 1,62–3,6 V).
- Vorteil: ALERT kann Hardware-Latch treiben statt nur Firmware.
- Nachteil: I2C-Konfiguration ist Firmware-abhängig; Default-Zustand
  nach Power-On muss sicher sein (**prüfen**).
- Nachweis offen: Sensor-Ausfallverhalten (offen/kurz = sicher?),
  Messort Batterie vs. Gehäuse, Schwellen-Qualifizierung.

### TI TMP117
- Hersteller: Texas Instruments. Quelle:
  https://www.ti.com/lit/snit001
- Gehäuse: DSBGA/WSON 2 × 2 mm. Specs: ±0,1 °C −20 bis +50 °C,
  I2C, ALERT, 1,8–5,5 V, EEPROM.
- Vorteil: höchste Genauigkeit, Schwellen im EEPROM persistent.
- Nachteil: BGA/WSON Montage anspruchsvoller, Genauigkeit über
  Bedarf; EEPROM-Konfiguration ist Vertrauensfrage.
- Nachweis offen: wie TMP1075.

### NTC + Komparator (diverse analoge Option, Serien-Vorschlag)
- Serien: Murata NCP18 / TDK NTCG, 0402–0603, z. B. 10 kΩ B-Wert
  ~3380–3950 K (**exakte Serie Fachprüfung**).
- Vorteil: kein Bus, kein Register, Komparator-Schwelle in Hardware,
  divers zu digitalen Sensoren.
- Nachteil: Toleranz/Alterung, Selbstheizung, Latch muss separat.
- Nachweis offen: Schwellen-Toleranzbudget, Sensorbruch-Erkennung.

Latch selbst: als Anforderung, kein Bauteil-Vorschlag ohne
Schaltungsentscheidung der Fachprüfung (Latch-IC, Supervisor oder
TPS2553-1-Latch-off als Aktor). Kein Auto-Restart.

## 4. Batterie-Schutz (LiPo 1s)

### TI BQ297xx (z. B. BQ29700)
- Hersteller: Texas Instruments. Datenblatt:
  https://www.mouser.sg/datasheet/2/405/1/bq2972-3373389.pdf
- Gehäuse: WSON-6 1,50 × 1,50 mm, externe FETs.
- Specs: OVP/UVP/OCC/OCD/SCP werkseitig programmiert, 4 µA normal,
  100 nA Shutdown, −40 bis +85 °C.
- Vorteil: winzig, zweckgebaut für 1s Li-Ion/LiPo, wenig Strom.
- Nachteil: Schwellen fix per Bestellvariante, externe FETs eigene
  Fehlerquelle, kein Temperatur-Schutz der Zelle allein.
- Nachweis offen: Schwellen zur exakten Zelle (Zelle unspezifiziert),
  FET-Fail-Verhalten, Lade-Konzept.

### ABLIC S-8200A / S-82-Serie
- Hersteller: ABLIC (ehem. Seiko). **Datenblatt-URL hier nicht
  verifiziert, Fachprüfung/Herstellerquelle nachreichen.**
- Gehäuse: SOT-23-6 typisch. Specs: 1s-Schutz OVP/UVP/Überstrom,
  externe FETs, weit verbreitet in Pouch-Zellen-Schutzboards.
- Vorteil: diverser Hersteller zu TI, bewährte Serie.
- Nachteil: Schwellen-Varianten unübersichtlich, Quelle offen.
- Nachweis offen: wie BQ297xx.

### Schutzboard in der Zelle (Kandidat als Systemoption)
- Viele 1s-Pouch-Zellen kommen mit integriertem Schutzboard.
- Vorteil: Zelle + Schutz abgestimmt, weniger Eigenfehler.
- Nachteil: **unbekannt, ob besorgte Zelle eines hat**; Schwellen
  und FET-Qualität oft undokumentiert.
- Nachweis offen: Zellen-Datenblatt, Board-Specs.

## 5. Watchdog (Hardware, falls gefordert)

### TI TPS3430 (Window Watchdog)
- Hersteller: Texas Instruments. Datenblatt:
  https://www.ti.com.cn/lit/ds/symlink/tps3430.pdf?ts=1784531791735
- Gehäuse: VSON-10 3 × 3 mm. Specs: 1,6–6,5 V, 10 µA typ.,
  programmierbares Fenster, ±2,5 % typ., Open-Drain WDO.
- Vorteil: Fenster erkennt auch zu schnelles/zu langsames
  Lebenszeichen, unabhängig vom ESP32.
- Nachteil: 3 × 3 mm auf Blattform-PCB groß, Disable-Pfad muss
  gegen Missbrauch/Firmware-Fehler gesichert sein.
- Nachweis offen: WDO-Aktor (Reset vs. Trennung), Startverhalten.

### TI TPL5010 (Nanopower Watchdog-Timer)
- Hersteller: Texas Instruments, Schwester des TPL5110.
  **Datenblatt hier nicht einzeln verifiziert.**
- Gehäuse: SOT-23-6. Specs: Nanopower, programmierbares Intervall.
- Vorteil: klein, stromsparend, divers zu TPS3430.
- Nachteil: nur Timeout, kein Fenster.
- Nachweis offen: wie TPS3430.

Firmware-Watchdog des ESP32 bleibt zusätzlich, ersetzt aber keine
unabhängige Hardware-Schicht (Common Cause, siehe
safety-architecture.md Schicht 3).

## 6. BUY-Teile — Serien-Vorschläge

Keine Werte-Entscheidung, nur Serien mit Auswahlkriterien:

- **10 µF DC-Blocking**: Murata GRM31/GRM32 X7R (1206/1210) oder
  TDK C3216 X7R; Film-Alternative Panasonic ECPU. Kriterien:
  Spannungsfestigkeit über Fehlerspannung mit Reserve, DC-Bias-
  Derating (effektive Kapazität), Fail-Short ist sicherheitskritisch
  — zwei in Serie als Diversität ist Fachprüfungs-Frage.
- **1 µF LDO-Caps**: Murata GRM188 X7R 0603 oder TDK C1608X7R1E105
  (0603, 25 V, ±10 %). Kriterien: LP5907-Datenblatt (Keramik,
  Low-ESR), effektive Kapazität unter DC-Bias, Spannungsreserve.
  Quelle TDK-Beispiel: https://eu.mouser.com/datasheet/2/609/DC2137A_UG-1297-1601839.pdf
- **10 kΩ Widerstände**: Vishay CRCW0603 (±1 %, 0,1 W) oder
  Panasonic ERJ-3. Kriterien: Toleranz/TK nach Funktion,
  Belastbarkeit im Fehlerfall, Bauform 0603 zur Blattform.
- **3,3 nF LPF-Caps**: Murata GRM188 C0G oder TDK C1608 C0G.
  Kriterien: C0G für Stabilität, Toleranz bestimmt
  Grenzfrequenz-Genauigkeit, Spannungsreserve.

## Offene Nachweise (alle Kandidaten)

1. Fail-Open/Fail-Short realer Bauteile inkl. Alterung, Feuchte,
   Fertigungsstreuung — Datenblatt allein reicht nicht.
2. Qualifizierte Grenzwerte (Strom, Dauer, Temperatur) statt
   Simulations-Annahmen; erst dann ist Kandidaten-Auswahl möglich.
3. Exakte LiPo-Zelle und ESP32-SuperMini-Variante identifizieren.
4. Unabhängigkeit der Schichten in realer Schaltung (Common Cause).
5. Verfügbarkeit/Lifecycle jeder Bestellvariante prüfen.
6. Ethik, Zulassung/MDR, Platzierung/Haut — durch Bauteile nicht
   lösbar.
