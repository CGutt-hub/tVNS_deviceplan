# Sicherheitsarchitektur (Defense in Depth) — Konzept für die Expertenrunde

> **Status: Konzept- und Sicherheitsarchitektur, kein Medizinprodukt,
> keine Anwendung, keine medizinische Freigabe.** Dieses Dokument
> schließt die in [safety-and-risks.md](safety-and-risks.md) Abschnitt
> 5.2 benannten Lücken **konzeptionell** — jede Lücke bekommt eine
> benannte, unabhängige Schutzschicht, ein quantifiziertes Restrisiko
> im Modell und einen Nachweis/Test, den Experten im Labor führen
> müssten. Es enthält **keine Auslegung einer Stimulationsschaltung
> und keine Stimulationsparameter als Bauanleitung**. „Technisch
> einsatzbereit“ heißt hier ausdrücklich nur: Die Architektur ist als
> Konzept geschlossen, sodass eine Expertenrunde sie prüfen, widerlegen
> oder in ein Labor-Forschungsdesign überführen kann. Es heißt nicht
> einsatzbereit am Körper.

## 1. Prinzipien

1. **Fail-safe statt fail-operational.** Oberhalb des vorgeschriebenen
   Nutzbereichs (kontinuierliche Gesamtabwärme ≤ 0,10 W, siehe
   safety-and-risks 5.3) darf das Gerät sterben. Ein Gerät, das im
   Fehlerfall sicher abschaltet oder sich opfert, ist das Ziel; eines,
   das im Fehlerfall weiterläuft, ist es nicht.
2. **Keine Schicht hängt an einer einzigen Ursache.** Jede
   Schutzschicht muss von den anderen unabhängig sein: anderes
   Wirkprinzip, andere Sensorik, andere Aktorik, andere
   Energieversorgung des Schutzpfads, soweit konzeptionell möglich.
   Zwei identische Elemente mit gemeinsamer Fehlerursache sind keine
   Redundanz, sondern Dekoration (quantifiziert in Abschnitt 4,
   Common-Cause-Faktor β).
3. **Begrenzung vor Trennung.** Der Normalbetrieb wird durch ein
   unabhängiges Strom- und Dauer-Limit begrenzt, bevor überhaupt ein
   Fehlerfall eintritt. Das Opfer-Element ist die letzte Schicht,
   nicht die einzige.
4. **Stille Fehler sind verboten.** Jeder Schutz, der ausgelöst hat,
   vorgeschädigt ist oder nicht geprüft werden kann, muss erkennbar
   sein: Selbsttest beim Start, Zustandsanzeige für den Träger,
   Startverweigerung bei defektem Schutz. Ein still versagender
   Schutz ist schlechter als kein Schutz, weil er Sicherheit vortäuscht.
5. **Physischer Stopp ohne Software.** Der Träger muss jederzeit ohne
   App, Funk oder Software abbrechen können (Kabel abziehen /
   Anhänger abnehmen ist durch den Formfaktor gegeben; ein
   zusätzlicher harter Stopp ist Konzeptanforderung, Auslegung offen).
6. **Annahmen sind markiert.** Alle Wahrscheinlichkeiten, Schwellen
   und Zeiten in diesem Dokument und in der Simulation sind
   **Annahmen zur Architektur-Bewertung**, keine Bauteildaten, keine
   Messwerte, keine qualifizierten Grenzwerte.

## 2. Die Schichten

Reihenfolge vom Normalbetrieb zum Fehlerfall. Jede Schicht ist eine
**Anforderung an ein späteres Design**, keine Bauanleitung; konkrete
Bauteile, Werte und Schaltungen legt dieses Repository nicht fest.

### Schicht 0 — Nutzbereich und Leistungsdeckelung (Designbedingung)

- Kontinuierliche Gesamtabwärme ≤ 0,10 W als definierter Nutzbereich
  (Modell: Batterie 34,0 °C, Margen 9,2 K / 26,0 K zu Referenzwerten).
  Stimulationsleistung sehr klein und gedeckelt, volle Geräte-Leistung
  wird nie genutzt.
- Erkennung, Regelung und Funk konzeptionell auf der Smartwatch
  (spätere Stufe), Anhänger-Minimum im Maß (angenommen 0,02–0,08 W).
- Oberhalb des Maßes greift Fail-Safe (Schichten 2–5), nicht
  Weiterbetrieb.

### Schicht 1 — Unabhängiges Strom- und Dauer-Limit (Normalbetrieb)

- Begrenzt, was im fehlerfreien Betrieb überhaupt ankommen kann —
  die Lücke, die ein Opfer-Widerstand allein nicht schließt.
- **Unabhängigkeitsanforderung:** Das Limit darf nicht vom selben
  Bauteil, derselben Firmware-Schleife oder derselben Messkette
  abhängen wie die Funktion, die es begrenzt. Fällt die Regelung aus
  oder hängt sie, muss das Limit trotzdem gelten.
- Dauer-Limit als eigene Größe: maximale ununterbrochene Dauer und
  Wiederholungsbegrenzung als Konzeptanforderung; konkrete Zeiten
  sind Forschungs-/Expertenfrage (safety-and-risks Abschnitt 4),
  hier nicht festgelegt.
- Im Modell als unabhängige Energie-Kappe quantifiziert
  (Abschnitt 4): Sie begrenzt die Fehlerenergie auch dann, wenn
  beide Opfer-Elemente versagen.

### Schicht 2 — Zwei unabhängige Opfer-/Trennelemente in Serie

- Zwei opferbare Trennelemente im Pfad zum Ohr statt einem
  (Single Point of Failure beseitigt). Jedes allein muss den Pfad
  sicher trennen können; das zweite ist nicht „Verstärkung“,
  sondern unabhängige Reserve.
- **Diversitätsanforderung:** Möglichst unterschiedliche
  Wirkprinzipien / Bauarten / Herstellerchargen, räumlich und
  thermisch getrennt, damit eine gemeinsame Ursache (Hitze,
  Feuchtigkeit, Alterung, Fertigungsfehler) nicht beide gleichzeitig
  in den Fail-Short treibt. Der Common-Cause-Faktor β im Modell
  zeigt, warum: Bei β = 0,1 (Annahme) steigt die ungeschützte
  Fehlerquote von ~0,06 % (unabhängig) auf ~0,30 % — immer noch
  ~7× besser als ein Element (~2,1 %), aber die Unabhängigkeit ist
  der eigentliche Hebel, nicht die Anzahl.
- Fail-Open ist eine **nachzuweisende Eigenschaft realer Bauteile**,
  keine Annahme dieses Dokuments (Abschnitt 6).

### Schicht 3 — Watchdog / Timeout

- Unabhängige Zeitüberwachung: Bleibt ein Zustand länger bestehen
  als vorgesehen oder bleibt ein Lebenszeichen der Regelung aus,
  wird abgeschaltet/getrennt — auch wenn Strom- und Dauer-Limit
  (Schicht 1) und Opfer-Elemente (Schicht 2) nicht ansprechen.
- Im Modell: Watchdog (angenommen 5 s) verkürzt die Dauer eines
  ungeschützten Fehlers von angenommenen 60 s (bis Bemerken) auf
  5 s und drückt die p99,9-Fehlerenergie von ~600 auf ~50 pu·s
  (Annahmen, Abschnitt 4). Er ersetzt keine Trennung, er begrenzt
  die Expositionszeit, bis eine andere Schicht greift.

### Schicht 4 — Temperatur-Überwachung mit Abschaltung

- Sensorik an Gehäuseaußenseite und Batterie (Konzeptanforderung),
  Abschaltung mit **Latch** (kein Auto-Restart nach Abkühlung;
  Neustart nur bewusst und nach Selbsttest).
- Im Modell (transient, Annahmen markiert, Schwellen angenommen
  außen 40 °C / Batterie 45 °C, **nicht qualifiziert**): Bei 0,5 W
  Fehlerleistung ohne Abschaltung Spitzen außen 65,6 °C / Batterie
  65,6 °C nach 60 min; mit Abschaltung Trip nach ~5,3 min, Spitzen
  außen 40,0 °C / Batterie 34,6 °C. Bei 0,25 W Trip nach ~20,2 min,
  Batterie-Spitze 38,8 °C statt 45,6 °C ohne Abschaltung.
- Sensor selbst ist Fehlerquelle: Plausibilitätsprüfung (zwei
  Sensoren / Abgleich mit Modell) und sicherer Zustand bei
  Sensorausfall sind Konzeptanforderungen; ein toter Sensor darf
  nicht „kalt“ melden und damit die Schicht deaktivieren.

### Schicht 5 — Batterie-Schutz (konzeptionell)

- Über-/Unterspannung, Ladefehler, Temperatur und mechanischer
  Schutz der Zelle im frei hängenden, wasserdichten Gehäuse als
  eigene Schutzschicht, unabhängig von Schichten 1–4.
- Laden nur in definiertem Zustand (Konzeptanforderung, z. B. nicht
  am Körper / nicht mit gestecktem Elektrodenkabel — Entscheidung
  für Expertenrunde, hier nicht festgelegt).
- Aufblähen/Dichtungsdruck, Sturz/Schwingen, Zellchemie hautnah
  (über Kabel/Haken) bleiben offene Expertenfragen; diese Schicht
  benennt die Anforderung, sie löst die Zellfrage nicht.

### Schicht 6 — Selbsttest beim Start und Zustandsanzeige

- Beim Start: Prüfung, ob ein Schutzelement bereits offen oder
  vorgeschädigt ist, ob Limits/Watchdog/Temperatursensorik
  antworten, ob die Batterie in zulässigem Zustand ist.
  **Bei defektem oder unprüfbarem Schutz startet das Gerät nicht**
  und meldet den Grund.
- Im Modell (angenommene latente Defektprävalenz 1 % der Starts):
  Selbsttest-Abdeckung 0 % → 1,0 % Starts mit unerkanntem Defekt;
  90 % → 0,10 %; 99 % → 0,01 %, bei ~1,1 % verweigerten Starts
  (inkl. angenommener Fehlverweigerung 0,1 %). Fehlverweigerung ist
  ein Nutzbarkeits-, kein Sicherheitsverlust.
- Zustandsanzeige für den Träger (Konzeptanforderung): bereit /
  Schutz ausgelöst / defekt / Batterie- oder Temperaturwarnung —
  ohne App-Zwang für die sicherheitsrelevante Aussage.
- Grenze ehrlich: Ein Selbsttest erkennt offene/vorgeschädigte
  Elemente; ein latent kurzschlussbereites Element (Fail-Short im
  Fehlerfall) ist durch einen Starttest allein nicht sicher
  erkennbar. Dafür bleiben Schicht 2 (Redundanz/Diversität) und
  Schicht 1 (unabhängiges Limit) zuständig.

### Schicht 7 — Mechanik, Kabel, Stecker, Wasserdichtigkeit

- Haken: Zug am Ohrloch, Bruch/Verlust, Verhaken; Kabel: Zug,
  Bruch, Wackelkontakt; Stecker: Fehlstecken, Zugentlastung,
  Wasserdichtigkeit der Steckverbindung. Konzeptanforderungen:
  definiertes Verhalten bei Kabelbruch (offener Pfad = sicher),
  kein undefinierter Zwischenzustand bei Wackelkontakt.
- Wasserdichtigkeit vs. Wärmeabfuhr bleibt Zielkonflikt
  (safety-and-risks 5.0); keine Schutzart (IP) ist behauptet.
  Dichtungsversagen/Schweiß/Korrosion müssen in einen sicheren
  Zustand führen (Selbsttest Schicht 6), nicht in stillen
  Schutzverlust.
- Elektrodenkontakt/Haut bleibt separate Risikofrage
  (safety-and-risks Abschnitt 3): Diese Architektur begrenzt
  Energie, Dauer und Temperatur des Geräts; sie validiert weder
  Platzierung noch Hautverträglichkeit noch Wirksamkeit.

### Schicht 8 — Sensor-/Smartwatch-Fehlklassifikation (spätere Stufe)

- Fehlklassifikation darf nie zu mehr als dem begrenzten
  Normalbetrieb führen: Schichten 1–6 gelten unabhängig davon,
  was die Erkennung glaubt. Falsche Auslösung wird durch Strom-/
  Dauer-Limit und Watchdog gedeckelt; ausbleibende Auslösung ist
  ein Wirksamkeits-, kein Sicherheitsproblem.
- Sensorverlust / Funkverlust / Smartwatch-Ausfall → definierter
  sicherer Zustand (kein autonomes Weiterregeln im Anhänger ohne
  Aufsicht, Konzeptanforderung).
- Regelkreis-Stabilität bleibt eigenes Modellthema
  (simulation/README Abschnitt 3: Verzögerung ist das
  Stabilitätsbudget); Oszillationsschutz (Ratenbegrenzung,
  Verstärkungsplanung) als Konzeptanforderung, nicht ausgelegt.
- Datenschutz physiologischer Daten: Datenminimierung,
  Zweckbindung, Aufbewahrung — Ethik-/Regulatorikfrage
  (safety-and-risks Abschnitt 6).

## 3. Fehlerbaum / FMEA (Konzeptstand)

Restrisiko-Spalte: Modellwerte mit Annahmen aus Abschnitt 4 oder
„offen“ wo kein Modell existiert. Nachweis/Test ist die Aufgabe der
Expertenrunde / des Labors, nicht dieses Repositories.

| # | Fehler | Ursache (Beispiel) | Wirkung ohne Schutz | Schutzschicht(en) | Restrisiko (Modell/Annahme) | Nachweis / Test für Experten |
|---|---|---|---|---|---|---|
| F1 | Opfer-Element fällt kurzgeschlossen aus (Fail-Short) | Bauteilversagen, Alterung, Hitze | Fehlerenergie unbegrenzt bis Bemerken | 2 (zwei in Serie, divers), 1 (Energie-Kappe), 3 (Watchdog) | Einzeln ~2,1 % Fehler ungeschützt (p=2 % angenommen); zwei unabhängig ~0,06 %; β=0,1 ~0,30 %; mit Kappe p99,9 ≤ 2 pu·s | Fail-Open-Nachweis realer Bauteile über Fehlerfälle/Alterung; Common-Cause-Analyse |
| F2 | Gemeinsame Ursache trifft beide Elemente | Hitze, Feuchtigkeit, Charge, Montage | Redundanz wirkungslos | 2 (Diversität, Trennung), 1, 3, 4 | β ist der Hebel: β=0,1 frisst Faktor ~5 des Redundanzgewinns (Modell) | Diversitätskonzept prüfen; Umwelttests (Feuchte/Temperatur) im Labor |
| F3 | Normalbetrieb ohne Begrenzung | Regelungs-/Softwarefehler, hängender Ausgang | Zu viel Energie/Dauer im fehlerfreien Betrieb | 1 (unabhängiges Strom-/Dauer-Limit), 3 | Im Modell durch Energie-Kappe begrenzt; reales Limit unqualifiziert | Unabhängigkeit des Limits nachweisen (Fehlerinjektion); Grenzwertqualifizierung |
| F4 | Dauer/Timing überschritten | Fehlklassifikation, Wiederholung, Hängen | Zu lange/zu häufige Exposition | 1 (Dauer-Limit), 3, 8 | Konzept geschlossen; konkrete Zeiten offen | Forschungsdesign: Dauer/Wiederholung qualifizieren, Ethik |
| F5 | Schutzelement bereits offen/vorgeschädigt, unbemerkt | Vorgeschichte, Teilauslösung | Gerät tot (sicher) oder Schutz still reduziert | 6 (Selbsttest, Startverweigerung, Anzeige) | Unerkannte Defektstarts 1,0 % → 0,01 % bei 99 % Abdeckung (Annahmen) | Selbsttest-Abdeckung an realer Hardware messen; Fehlverweigerungsrate |
| F6 | Überhitzung Gehäuse/Batterie | Überlast, alles lokal statt Auslagerung, Umgebung heiß | Berührungsrisiko, Zellschädigung | 0 (Nutzbereich), 4 (Temp.-Abschaltung, Latch), 5 | 0,5 W: Batterie-Spitze 65,6 → 34,6 °C mit Abschaltung (Modell, Schwellen angenommen) | Thermische Messung am Aufbau; Schwellen qualifizieren; Sensorfehler-Tests |
| F7 | Temperatursensor tot / meldet falsch kalt | Sensor-/Kontaktfehler | Schicht 4 still deaktiviert | 4 (Plausibilität, sicherer Zustand), 6 | Offen — kein Modell; Anforderung benannt | Fehlerinjektion Sensorik; Diagnoseabdeckung bestimmen |
| F8 | Batteriefehler (Laden, Zelle, Mechanik) | Ladefehler, Sturz, Aufblähen, Alterung | Hitze, Gehäusedruck, Ausfall | 5, 4, 0 | Offen — Zellfrage nicht gelöst | Zellchemie/-schutz mit Batterieexperten; Ladezustand definieren |
| F9 | Kabelbruch / Wackelkontakt / Fehlstecken | Zug, Verschleiß, Bewegung | Undefinierter Kontaktzustand | 7 (definiert offen = sicher), 6 | Offen — Mechanik nicht ausgelegt | Mechanische Tests; Stecker-/Zugentlastungskonzept prüfen |
| F10 | Dichtungsversagen, Schweiß/Feuchtigkeit | Alterung, Druck, Beschädigung | Korrosion, stiller Schutzverlust | 7, 6 (Selbsttest erkennt Folgefehler) | Offen — keine IP-Behauptung | Dichtungskonzept + Umwelttests; Korrosionsfolgen bewerten |
| F11 | Falsche Platzierung / schlechter Hautkontakt | Anwendung, Anatomie, Hautzustand | Hautreaktion, unwirksam oder schädlich | 1 (Energie/Dauer gedeckelt), sonst **keine Schicht** | **Nicht geschlossen** — Architektur begrenzt Energie, validiert keine Platzierung | Medizinische/Ethik-Klärung; Ausschlusskriterien; kein Selbstexperiment |
| F12 | Smartwatch-Fehlklassifikation / Funkverlust | Sensorproxy, Verzögerung, Ausfall | Falsche/ausbleibende Gegenregulation | 8, 1, 3 (Deckelung unabhängig von Erkennung) | Sicherheitsseitig gedeckelt (Modell); Wirksamkeit offen | Proxy-Validität, Stabilität, Datenschutz — Forschungsdesign |
| F13 | Träger bemerkt Fehler nicht | Keine Anzeige, stiller Zustand | Exposition bis zufällig bemerkt (Modell: 60 s) | 6 (Anzeige), 3 (Watchdog statt Bemerken) | Watchdog ersetzt Bemerken im Modell (60 s → 5 s angenommen) | Anzeige-/Alarmkonzept mit Nutzern prüfen (Labor) |
| F14 | Auto-Restart nach Abschaltung | Firmware-Verhalten | Wiederholte Exposition nach Fehler | 4 (Latch), 6 (Neustart nur mit Selbsttest) | Konzept geschlossen | Verhaltenstests Firmware/Fehlerinjektion |

## 4. Quantifizierung im Modell (Annahmen, keine Messwerte)

Simulation: [../simulation/README.md](../simulation/README.md),
Abschnitt „Defense in depth“. Per-unit-Fehlerenergie, angenommene
Fail-Short-Wahrscheinlichkeiten, angenommener Watchdog 5 s,
angenommene unabhängige Energie-Kappe 2 pu·s. Die Schwelle
„> 10 pu·s“ ist ein Vergleichs-Proxy für Architekturen, **keine
Schadensschwelle**.

| Architektur (Annahmen) | Opfer-Schicht versagt | Median | p99 | p99,9 | > 10 pu·s |
|---|---|---|---|---|---|
| Ein Element, p = 2 % | 2,06 % | 0,5 | 600 | 1200 | 2,06 % |
| Zwei in Serie, unabhängig | 0,06 % | 0,5 | 1,6 | 2,7 | 0,06 % |
| Zwei in Serie, β = 0,1 | 0,30 % | 0,5 | 1,7 | 600 | 0,30 % |
| Zwei β = 0,1 + Watchdog 5 s | 0,30 % | 0,5 | 1,7 | 50 | 0,24 % |
| **Voll: zwei β = 0,1 + Watchdog + unabhängige Kappe** | 0,30 % | 0,5 | 1,7 | **2,0** | **0 %** |
| Ein Element, pessimistisch p = 10 % | 10,06 % | 0,53 | 1200 | 1200 | 10,06 % |
| **Voll, pessimistisch p = 10 %** | 1,92 % | 0,51 | 2,0 | **2,0** | **0 %** |

Lesart: Redundanz allein senkt die Häufigkeit, aber Common Cause
(β) und das Tail-Risiko bleiben; erst das **unabhängige** Limit
begrenzt die Schwere jedes Einzelfehlers, auch im pessimistischen
Fall. Häufigkeit × Schwere wird durch unterschiedliche Schichten
adressiert — genau dafür ist Defense in Depth da.

Selbsttest (angenommene Prävalenz latenter Defekte 1 %):
Abdeckung 0/90/99 % → unerkannte Defektstarts 1,0 / 0,10 / 0,01 %.

Temperatur-Abschaltung (transient 60 min, Schwellen angenommen
außen 40 °C / Batterie 45 °C, Latch auf Idle):
0,25 W ohne 45,5/45,6 °C Spitzen (außen/Batterie), mit Trip nach
~20,2 min Spitzen 40,0/38,8 °C; 0,5 W ohne 65,6/65,6 °C, mit Trip
nach ~5,3 min Spitzen 40,0/34,6 °C.

## 5. Was damit technisch geschlossen ist — und was nicht

**Konzeptionell geschlossen (Architektur-Ebene):**

- Jede Lücke aus safety-and-risks 5.2 hat eine benannte,
  unabhängige Schicht: Strom-Limit (1), Dauer-Limit (1/3),
  Redundanz mit Diversität (2), Offen-/Defekt-Erkennung (6),
  Überwachung/Anzeige (6/3), thermische Fehler (4/0),
  Batteriefehler als Schicht (5), Fehlklassifikation gedeckelt (8).
- Fail-Safe-Prinzip ist in Schichten übersetzt: Begrenzung im
  Normalbetrieb, Trennung im Fehlerfall, Zeitbegrenzung als
  Reserve, Latch statt Auto-Restart, Startverweigerung bei
  defektem Schutz.
- Restrisiken sind im Modell quantifiziert und damit für eine
  Expertenrunde angreifbar/prüfbar statt behauptet.

**Nicht geschlossen — nur Experten/Labor/Zulassung können das:**

- Qualifizierte Grenzwerte (Strom, Dauer, Temperatur, Haut) —
  hier stehen nur Referenzwerte und angenommene Schwellen.
- Bewiesenes Fail-Open realer Bauteile inkl. Alterung, Toleranz,
  Common Cause in realer Fertigung/Umgebung.
- Reale Selbsttest-/Diagnoseabdeckung, Sensorfehler-Verhalten,
  Batteriechemie und Ladezustände, Dichtungs-/Mechaniknachweise.
- Platzierung, Hautverträglichkeit, Ausschlusskriterien (F11 ist
  durch diese Architektur **nicht** geschlossen).
- Medizinische Wirksamkeit, Ethikvotum, Laboraufsicht,
  Medizinprodukt-Einordnung (MDR) und Zweckbestimmung.
- Jede Anwendung am Körper. Bis die obigen Punkte geklärt sind,
  bleibt der Status: **Konzeptdokumentation, keine Anwendung,
  kein Selbstexperiment.**

## 6. Übergabe an die Expertenrunde (Prüfauftrag)

1. Architektur angreifen: Sind die Unabhängigkeitsanforderungen
   (Schichten 1/2/3) in einem realen Aufbau überhaupt erfüllbar —
   wo verstecken sich gemeinsame Ursachen?
2. Annahmen ersetzen: reale Fail-Short-Raten, reale Schwellen,
   reale Diagnoseabdeckung aus Datenblättern/Labormessungen.
3. FMEA-Tabelle (Abschnitt 3) Zeile für Zeile mit
   Nachweisverfahren versehen oder Zeilen streichen/ergänzen.
4. F11/F12 entscheiden: Gehört Platzierung/Wirksamkeit in ein
   beaufsichtigtes Forschungsdesign — und wenn ja, unter welcher
   Ethik/Aufsicht?
5. Erst danach: über Hardware-Entwürfe nachdenken
   (safety-and-risks Abschnitt 1/2 bleiben maßgeblich).
