# Originalplan-Abgleich: `Stim plan.txt` vs. heutiger Stand

> Auswertung am 2026-12-26 auf Cagatays ausdrücklichen Wunsch. Der
> Originalplan ist sein konstruierter Plan; er wurde bis heute nur als
> Bestand eingeordnet, nicht ausgewertet (siehe Entscheidungslog).
> Dieses Dokument ist Konzept-Abgleich für die Fachprüfung, keine
> Bauanleitung und keine Stimulationsauslegung.

## 1. Inventar des Originalplans (Januar 2026)

Bauteile wörtlich aus der Partlist, Statusfeld der Datei:

| Bauteil | Funktion laut Plan | Status laut Plan |
|---|---|---|
| ESP32 Supermini | MCU | ✓ Have |
| DAC60501ZDGST | 16-bit DAC + 2.5V VREF | ✓ Have |
| OPA333AIDBVT | Buffer/LPF | ✓ Have |
| LiPo Battery 3.7V | Power | ✓ Have |
| 10Ω resistor | Shunt | ✓ Have |
| LP5907MFX-3.3 | Low-noise LDO | ✓ Have |
| INA181A1IDBVT | Current sense (20V/V) | ✓ Have |
| 10μF cap | DC blocking | BUY |
| 1μF cap | LDO in/out | BUY |
| 10kΩ resistor | LPF (2) + dividers (4) | BUY |
| 3.3nF cap | LPF (Sallen-Key) | BUY |

Architektur laut Plan: Power Chain (Batterie → ESP32 Supermini mit
onboard regulator; Batterie → LP5907-3.3 → DAC/OPA/INA), Signal
Chain (ESP32 SPI → DAC60501 → OPA333 LPF/buffer → DC-Blocking Cap →
Shunt → Elektrode), Monitoring über sieben ADC-Kanäle des ESP32
(Referenz, Versorgung, DAC-/OPA-Ausgang, Strom über INA181, Wellenform
nach DC-Cap, Batterie). Setup-Notiz: „Battery between ESP32 and
analog components as shielding“.

Nicht im Originalplan enthalten: Formfaktor/Schichtfolge, Gehäuse,
Haken/Kabel, Opferwiderstand, Smartwatch/Handy-Kopplung,
Sicherheitsarchitektur, Thermik.

## 2. Abgleich mit heutigem Stand

| Aspekt | Originalplan | Heutiger Stand | Bewertung |
|---|---|---|---|
| MCU | ESP32 Supermini, Puls-/Signalquelle + Monitoring | ESP32 SuperMini führt Pulse zeitgenau aus, Handy entscheidet/justiert Werte in lokaler Hülle | Übereinstimmung, Rolle präzisiert |
| Analogkette | DAC60501, OPA333, DC-Cap, Shunt, INA181 | Funktionsblöcke Versorgung/Limit/Trennung/Watchdog/Latch/Selbsttest | Bauteile vorhanden, Schutzschichten fehlen im Plan |
| Monitoring | 7 ADC-Kanäle, Strommessung INA181 | Selbsttest, Temperatur-Latch, Zustandsanzeige gefordert | Starke Grundlage, aber nur Beobachtung, keine unabhängige Abschaltung |
| Versorgung | LiPo + LP5907 LDO, getrennte Analogversorgung | Batterie-Schutz, Nutzbereich ≤0,10 W | LDO-Trennung sinnvoll, Batterie-Schutz fehlt |
| Anordnung | Batterie als Shielding zwischen ESP32 und Analogteil | Schichtfolge Gehäuse–Hitze–PCB–Nicht-Hitze–Kapton–Abschirmblech–Batterie–Gehäuse, Haken ohne Hautkontakt | Widerspruch als Vorschlag aufgelöst (27.12.2026): Blech übernimmt Shielding, Batterie bleibt thermisch getrennt; Material/Erdung/Platz Fachprüfung |
| Schutz | DC-Blocking Cap, Shunt-Messung | Opferwiderstand, zwei diverse Trennelemente, unabhängiges Strom-/Dauer-Limit | Lücke im Originalplan, heute konzeptionell geschlossen |
| Kopplung | keine | Smartwatch→Gadgetbridge→Handy, Werte nur in lokaler Hülle | Ergänzung, keine Cloud |
| Thermik | keine | Simulation, Nutzbereich, ESP32-Overhead als Hauptfrage | Lücke im Originalplan |

## 3. Korrekturen und Optimierungen (Konzept)

- **Passt zur Sicherheitsarchitektur:** ESP32 SuperMini (lokale
  Ausführung, Monitoring), INA181 (Strombeobachtung als Diagnose,
  nicht als alleiniger Schutz), LP5907 (saubere Analogversorgung),
  DAC/OPA als vorhandene Signalblöcke.
- **Fehlt/ergänzen (konzeptionell):** unabhängiges Strom- und
  Dauer-Limit außerhalb des Firmware-Pfads, zwei diverse
  Trennelemente inkl. Opferwiderstand mit bewiesenem Fail-Open,
  Watchdog, Temperatur-Überwachung mit Latch, Batterie-Schutz,
  Selbsttest mit Startverweigerung. Monitoring allein schützt nicht,
  wenn dieselbe Firmware misst und entscheidet (Common Cause).
- **Widerspruch als Vorschlag aufgelöst (27.12.2026):** Kapton +
  Abschirmblech kombinieren — Schichtfolge … Nicht-Hitze-Bauteile –
  Kapton – Abschirmblech – Batterie … Das Blech übernimmt die
  Shielding-Rolle des Originalplans, die Batterie muss nicht
  zwischen ESP32 und Analogteil liegen und bleibt thermisch
  getrennt. Thermik-Check (1D-Modell, Annahmen markiert): Blech
  thermisch neutral, Nutzbereich unverändert. Offen Fachprüfung:
  Blechmaterial/-dicke, Erdung, Antennen-Keepout, Kanten-/Zell-
  Isolierung, Platzbudget, EMV-Messung, Intra-PCB-Kopplung.
- **ESP32 SuperMini thermisch:** Funk und Dauerbetrieb sind der
  Overhead, der den Nutzbereich ≤0,10 W sprengen kann; Schlafzustände,
  Funk nur bei Bedarf, Erkennung auf Handy/Uhr ausgelagert.
- **Status BUY-Teile:** Passive Bauteile laut Plan noch zu besorgen;
  keine Kaufempfehlung hier, erst Fachprüfung der Architektur.
- **Keine Aussage** zu Stimulationsparametern oder Anwendung; offene
  Punkte bleiben Fachprüfung, Fail-Open-Nachweis, Grenzwerte, Ethik.
