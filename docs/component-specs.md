# vagalBrake — Component Specs

Stand: 2026-12-26. Datenblatt-Werte aus Herstellerquellen (TI, Espressif).
Keine Stimulationsparameter, keine Bauanleitung zur Anwendung am Körper.
Unsichere / nicht verifizierte Angaben sind als solche markiert.

## Besorgte Bauteile (Originalplan)

### ESP32 SuperMini (ESP32-C3)
- Kein offizielles Espressif-Board; „SuperMini" ist ein Name mehrerer
  Board-Hersteller für ein ESP32-C3-Layout, typisch 22,5 × 18 mm,
  ESP32C3FN4, 4 MB Flash, 400 KB SRAM, Wi-Fi 802.11 b/g/n,
  Bluetooth 5 LE, USB-C (USB-Serial-JTAG), 11–13 GPIO, 6 ADC-Kanäle
  (12-bit SAR). Board-Varianten unterscheiden sich — exakte Variante
  des besorgten Boards **nicht verifiziert**.
- SoC-Versorgung: 3,0–3,6 V, typisch 3,3 V; GPIO nicht 5-V-tolerant.
  Espressif empfiehlt eine Versorgung, die ≥ 500 mA liefern kann
  (Regler-Fähigkeit, nicht Dauerverbrauch).
- Strom (SoC, Datenblatt-Größenordnungen): Wi-Fi TX Spitze ~335–350 mA,
  RX ~82–100 mA, CPU aktiv ohne Funk ~23–30 mA, Modem-Sleep ~16 mA,
  Light-Sleep ~130 µA, Deep-Sleep ~5 µA (nacktes Silizium).
  Board-Level Deep-Sleep typisch ~43 µA (LDO, LED).
- Temperatur: SoC −40 bis +105 °C (Variante abhängig); Board-Angaben
  typisch −40 bis +85 °C. **Variante prüfen.**
- Schnittstellen: SPI, I2C, UART, PWM/LEDC, ADC.
- Relevanz: Funk-Spitzen und Dauerbetrieb sind der Overhead, der den
  Nutzbereich ≤ 0,10 W sprengen kann; Schlafzustände und
  Auslagerung auf Handy/Uhr sind die Hebel.
- Quellen: Espressif ESP32-C3 Hardware Design Guidelines
  https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c3/schematic-checklist.html
  und ESP-IDF Sleep Modes
  https://docs.espressif.com/projects/esp-idf/en/v5.4-beta1/esp32c3/api-reference/system/sleep_modes.html

### DAC60501ZDGST (Texas Instruments)
- 12-bit, 1 Kanal, Spannungsausgang, interne 2,5-V-Referenz
  (5 ppm/°C max), Ausgangsbereiche 1,25 / 2,5 / 5 V.
- Versorgung VDD: 2,7–5,5 V. Strom ~1 mA bei 5,5 V;
  Power-Down typisch 15 µA bei 5 V.
- Schnittstelle: SPI/I2C (pin-selektierbar), VIH min 1,62 V.
- Gehäuse ZDGST: VSSOP-10 (DGS), 3,00 mm breit.
- Temperatur: −40 bis +125 °C. INL/DNL max 1 LSB, Settling ~5 µs.
- Quelle: TI DAC60501, Datenblatt SBAS794 Rev. E
  https://www.ti.com/product/DAC60501?keyMatch=DAC60501&tisearch=universal_search&usecase=GPN-ALT

### OPA333AIDBVT (Texas Instruments)
- Zero-Drift CMOS OpAmp, Rail-to-Rail In/Out.
- Versorgung: 1,8–5,5 V (single) bzw. ±0,9 bis ±2,75 V.
  Absolutmaximum Versorgung +7 V; Eingänge diodengeklemmt,
  > 0,3 V über Rails auf ≤ 10 mA begrenzen.
- Ruhestrom: 17 µA typisch (25 µA max). Offset max 10 µV,
  Drift max 0,05 µV/°C.
- Gehäuse AIDBVT: SOT-23-5 (DBV), 2,90 × 1,60 mm.
- Temperatur: −40 bis +125 °C spezifiziert.
- Quelle: TI OPAx333 Datenblatt SBOS351 Rev. E
  https://au.mouser.com/datasheet/2/405/1/opa2333-3378999.pdf

### LiPo Battery 3.7 V
- **Exakte Zelle nicht spezifiziert** (Kapazität, Maße, Hersteller,
  Schutzschaltung unbekannt) — Hersteller-Datenblatt der besorgten
  Zelle ist nachzureichen.
- Typische 1s-LiPo-Werte (Referenz, keine Zusage für diese Zelle):
  Nennspannung 3,7 V, Ladeschluss 4,2 V, Entladebereich bis
  ~2,5–3,0 V Cut-off, Laden 0–45 °C, Entladen −20 bis +60 °C
  (Herstellerangaben variieren).
- Quelle (Beispiel-Datenblätter, nicht die besorgte Zelle):
  https://www.fpbattery.com/wp-content/uploads/2024/06/fpbattery-304050-3.7V-500mAh-Lithium-Polymer-Battery-Specification.pdf

### 10 Ω Shunt
- **Nicht spezifiziert**: Bauform, Belastbarkeit, Toleranz, TK
  unbekannt. Für Strommessung über INA181 relevant; Leistung
  P = I²·R ist im Fehlerfall zu prüfen (Fachprüfung).

### LP5907MFX-3.3 (Texas Instruments)
- LDO, 3,3 V Festspannung, Ausgangsstrom 250 mA,
  Eingang 2,2–5,5 V, Toleranz ±2 %, Dropout typisch 120 mV.
- Ruhestrom: 12 µA aktiviert, < 1 µA deaktiviert (EN).
  Rauschen < 10 µVrms, PSRR 82 dB @ 1 kHz.
- Stabil mit 1 µF Keramik Eingang und Ausgang (BUY-Teile).
- Gehäuse MFX: SOT-23-5, 2,90 × 1,60 mm.
  Thermische Überlast- und Kurzschluss-Schutz intern.
- Temperatur: Sperrschicht −40 bis +125 °C Betrieb,
  TJMAX 150 °C.
- Quelle: TI LP5907 Datenblatt SNVS798 Rev. H
  https://datasheet.octopart.com/LP5907MFX-1.2-Texas-Instruments-datasheet-34148436.pdf

### INA181A1IDBVT (Texas Instruments)
- Strommessverstärker, bidirektional, A1 = Verstärkung 20 V/V.
- Versorgung: 2,7–5,5 V, Ruhestrom max 260 µA.
  Common-Mode −0,2 bis +26 V unabhängig von Versorgung.
- Offset max ±150 µV @ VCM = 0 V, Gain-Fehler max ±1 %,
  Bandbreite 350 kHz (A1), Slew 2 V/µs.
- Gehäuse IDBVT: SOT-23-6 (DBV), 2,90 × 1,60 mm Körper
  (Package-Angaben 2,90 × 2,80 mm inkl. Leads variieren).
- Temperatur: −40 bis +125 °C.
- Quelle: TI INA181
  https://www.ti.com/product/INA181?litpdf=sboa161
  Datenblatt SBOS793 Rev. H
  https://www.mouser.lu/datasheet/2/405/1/ina4181-3375927.pdf

## BUY-Teile (geplant, nicht besorgt)

- 10 µF DC-Blocking Cap: Bauform, Spannungsfestigkeit, Dielektrikum
  **nicht spezifiziert**.
- 1 µF LDO-Caps: für LP5907 Keramik, Low-ESR, je Eingang/Ausgang
  (Datenblatt-Anforderung, siehe oben).
- 10 kΩ Widerstände: Bauform/Toleranz/Belastbarkeit nicht spezifiziert.
- 3,3 nF LPF-Caps: Bauform/Toleranz/Spannungsfestigkeit nicht
  spezifiziert.

## Fehlende Sicherheitsblöcke — Anforderungs-Specs

Diese Blöcke existieren im Originalplan nicht. Anforderungen, keine
Bauteilauswahl:

- **Unabhängiges Strom-/Dauer-Limit**: begrenzt Ausgangsstrom und
  -dauer in Hardware, unabhängig von Firmware/Handy-Entscheidung;
  Handy darf nur innerhalb dieser lokal festen Hülle justieren.
- **Zwei diverse Trennelemente in Serie** inkl. Opferwiderstand im
  Kabel: bewiesenes Fail-Open-Verhalten (nicht Fail-Short),
  Diversität gegen Common Cause, Alterungs-/Fertigungsnachweis.
- **Temperatur-Sensor + Latch**: Überwachung Gehäuse und Batterie,
  Abschaltung mit Verriegelung, kein Auto-Restart, Sensor-Plausibilität.
  Schwellen sind zu qualifizieren (Simulation nutzte Annahmen
  40 °C außen / 45 °C Batterie, keine Freigabewerte).
- **Batterie-Schutz**: Über-/Unterspannung, Lade-Schutz,
  Temperatur, Mechanik; abhängig von exakter Zelle (siehe oben).
- **Watchdog / Selbsttest**: Firmware-Funktionen des ESP32
  (keine PCB-Bauteile), Startverweigerung bei defektem/untestbarem
  Schutz, Statusanzeige ohne App-Zwang.

## Offene Punkte für die Fachprüfung

- Exakte ESP32-SuperMini-Variante und LiPo-Zelle identifizieren,
  Hersteller-Datenblätter beilegen.
- Shunt- und BUY-Teile-Spezifikationen festlegen.
- Fail-Open-Nachweis der Trennelemente, qualifizierte Grenzwerte,
  Batterie-Shielding vs. Schichtfolge (EMV gegen Thermik),
  Ethik und Zulassung.

## Auswahlkriterien fehlende Bauteile

### BUY-Teile
- 10 µF DC-Blocking: Spannungsfestigkeit über maximal möglicher
  Fehlerspannung mit Reserve, Dielektrikum mit geringer
  Spannungsabhängigkeit (Film oder C0G/X7R bewerten), Leckstrom,
  Bauform passend zur Blattform-PCB, Fail-Verhalten (Kurzschluss
  ist der sicherheitskritische Fall — Fachprüfung).
- 1 µF LDO-Caps: Keramik Low-ESR nach LP5907-Datenblatt, effektive
  Kapazität unter DC-Bias prüfen (X5R/X7R Derating), Spannungsreserve.
- 10 kΩ Widerstände: Toleranz/TK nach Funktion (Monitoring-Genauigkeit
  vs. Pull-up), Belastbarkeit im Fehlerfall, Bauform.
- 3,3 nF LPF-Caps: Toleranz bestimmt Grenzfrequenz-Genauigkeit,
  Dielektrikum C0G für Stabilität bevorzugt bewerten, Spannungsreserve.

### Sicherheitsblöcke
- Unabhängiges Limit: Hardware-Schwelle mit Toleranzbudget über
  Temperatur/Alterung, Reaktionszeit, Unabhängigkeit von Firmware,
  ESP32-Versorgung und Handy-Pfad nachweisen.
- Trennelemente/Opferwiderstand: Fail-Open-Nachweis des konkreten
  Bauteils (Datenblatt + ggf. zerstörende Prüfung), Auslöse-Energie
  vs. Normalbetrieb-Abstand, Diversität der zwei Elemente
  (unterschiedliches Prinzip/Hersteller), Common-Cause-Analyse.
- Temperatur-Sensor/Latch: Messort (Batterie + Gehäuse), Genauigkeit,
  Ausfallverhalten des Sensors selbst (offen/kurz = sicherer Zustand),
  Latch ohne Auto-Restart, Schwellen-Qualifizierung.
- Batterie-Schutz: Zellchemie-spezifische Schwellen, Ladeverfahren,
  Kurzschluss-/Überstrom-Verhalten, mechanischer Schutz der Pouch-Zelle.
- Watchdog/Selbsttest (Firmware): Abdeckung der Schutzpfade,
  Startverweigerung, Diagnose-Coverage ehrlich beziffern statt behaupten.

### Was die Fachprüfung entscheiden muss
1. Reichen Monitoring + Firmware, oder ist Hardware-Limit Pflicht?
   (Unsere Architektur: Pflicht, Common Cause.)
2. Fail-Open der konkreten Trennelemente bewiesen oder Ersatz nötig?
3. Batterie als Shielding vs. hinter Kapton (EMV gegen Thermik).
4. Qualifizierte Grenzwerte statt Simulations-Annahmen.
5. Exakte Zelle + Schutzschaltung, Lade-Konzept.
6. Ethik, Zulassung/MDR-Klassifizierung, Platzierung/Haut.
