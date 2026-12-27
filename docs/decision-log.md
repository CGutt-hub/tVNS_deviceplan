# Entscheidungslog und offene Fragen

Format: Datum — Entscheidung/Frage — Begründung/Status.
Offene Punkte werden nicht mit erfundenem Inhalt gefüllt; sie bleiben
offen, bis sie geklärt sind.

## Entscheidungen

### 2026-12-27 — Shielding: Kapton + Abschirmblech (Vorschlag)

- Cagatay: Kapton und Abschirmblech kombinieren, theoretisch
  funktionsfähig konstruieren. Neue Schichtfolge außen → innen:
  **Wasserfestes Gehäuse – Hitzebauteile – PCB –
  Nicht-Hitze-Bauteile – Kapton – Abschirmblech – Batterie –
  Wasserfestes Gehäuse**.
- Batterie-als-Shielding-Widerspruch des Originalplans damit als
  Vorschlag aufgelöst: Blech schirmt, Kapton trennt thermisch/
  elektrisch, Batterie bleibt innen. Thermik-Check im 1D-Modell:
  Blech neutral (0,10 W Batterie 34,0 °C unverändert), Annahmen in
  temperature-sandwich.md.
- Offen Fachprüfung: Blechmaterial/-dicke, Erdung, Antennen-
  Keepout, Kanten-/Zell-Isolierung, Platzbudget, EMV-Messung.
  Keine Stimulationsparameter, keine Fertigungsfreigabe.

### 2026-12-26 — Name: vagalBrake

- Der Konzeptname **vagalBrake** wurde angenommen.
- Das Repository heißt noch `tVNS_deviceplan`. Die Umbenennung ist
  über den verwendeten GitHub-Connector nicht sicher möglich (kein
  Rename-Werkzeug) und bleibt **manueller Schritt** des Eigentümers
  in den Repository-Einstellungen. GitHub leitet alte URLs nach
  einer Umbenennung in der Regel weiter; lokale Klone sollten die
  Remote-URL danach aktualisieren.

### 2026-12-26 — Status: Konzeptdokumentation, kein Design

- Das Repository wird als Konzept-/Forschungsdokumentation geführt.
- Es enthält kein fertiges, stimulationsfähiges Design und keine
  Anwendungsanleitung. Begründung und Grenzen:
  [safety-and-risks.md](safety-and-risks.md).

### 2026-12-26 — `Stim plan.txt` bleibt unverändert

- Historischer Bestand (Januar 2026), nicht ausgebaut, nicht
  optimiert, nicht freigegeben. Einordnung:
  [existing-stim-plan.md](existing-stim-plan.md).

### 2026-12-26 — Korrektur: Originalplan erst jetzt ausgewertet

- Cagatay stellte klar: `Stim plan.txt` ist sein konstruierter Plan,
  den Mneme hätte korrigieren und optimieren sollen. Er wurde bis
  hierhin nur als Bestand eingeordnet, nicht ausgewertet — Fehler.
- Auswertung und Abgleich jetzt in
  [originalplan-abgleich.md](originalplan-abgleich.md): ESP32
  SuperMini ist im Originalplan enthalten, Bauteile teils besorgt,
  Monitoring stark, Schutzschichten und Thermik fehlten, Batterie-
  Shielding widerspricht Schichtfolge (Fachprüfung).

### 2026-12-26 — Ordnerstruktur vorbereitet, leer

- `hardware/kicad/`, `hardware/fabrication/` und `mechanical/` sind
  dokumentierte, leere Strukturen für spätere Arbeit — kein
  Schaltplan, kein PCB, keine Gerber-Dateien.

### 2026-12-26 — Simulation vor Wirksamkeit

- Reihenfolge festgelegt: erst Schaltungsschutz, Thermik und
  Regelkreis-Stabilität als Modell testen, dann — mit Experten und
  Ethik — über physiologische Wirksamkeit nachdenken.
- Simulationsprogramm in `simulation/` (stdlib, Tests, Annahmen
  markiert). Kernbefund Modell: Isolierung allein überhitzt die
  heiße Seite; es braucht einen Wärme-Abfuhrweg weg von Haut und
  Batterie. Opfer-Widerstand: Tail-Risiko bei Fail-Short, Redundanz
  konzeptionell nötig. Regelkreis: Sensor-Verzögerung ist das
  Stabilitätsbudget.
- MIT-Lizenz liegt im Repo (26.12.2026); Patent-Spannung bleibt
  offene Eigentümer-Entscheidung.

### 2026-12-26 — Formfaktor Ohranhänger, Smartwatch-Kopplung als spätere Stufe

- Formfaktor: Ohranhänger mit Technik im Hänger; außen
  hitzeerzeugend, innen Batterie, PCB zur Batterie-Seite in Kapton
  gewickelt.
- Thermik-Modell auf Anhänger-Geometrie angepasst (Simulation
  Abschnitt 0). Kernbefund Modell: Kapton-Wicklung schützt die
  Batterie stationär kaum (~1 K von 1 auf 10 Wicklungen bei 0,5 W),
  Hauptwärmepfad ist nach innen zur Haut, Außen-Konvektion ist bei
  Anhängergröße schwach. Fläche/Spreizung und kleines
  Leistungsbudget sind die Hebel, nicht mehr Wicklung.
- Erkennungs-/Regelungsdetails hängen an späterer Smartwatch-
  Kopplung; Vision (Aufregung erkennen, gegenregulieren statt
  Fight-Flight-Freeze) als Forschungsprogramm dokumentiert, kein
  Produktversprechen. Physiologische Wirksamkeit erst testen,
  wenn Sicherheit/Thermik/Regelung und Experten-/Ethikrahmen soweit
  sind.

### 2026-12-26 — Schichtfolge korrigiert (Cagatay)

- Exakte Schichtfolge im Ohranhänger außen → innen:
  **Wasserfestes Gehäuse – Hitzebauteile – PCB –
  Nicht-Hitze-Bauteile – Kapton – Batterie – Wasserfestes
  Gehäuse** (hautseitig).
- Die vorherige Simulation/Doku (Außenfläche → Außenschale → PCB →
  Kapton-Wicklung → Batterie → Innengehäuse → Innenfläche, Commit
  f98685a) hatte die falsche Folge und ist entsprechend korrigiert;
  alte Zahlen sind als überholt markiert.
- Modellbefund korrigierte Folge (Annahmen markiert): bei 0,25 W
  Batterie 39,2 °C, Aufteilung 0,095 W außen / 0,155 W Haut;
  Gehäusedicke/-material ist Hebel, Kapton-Anzahl kaum.
  Wasserdicht = thermisch geschlossen in beide Richtungen.

### 2026-12-26 — Anhänger ohne Hautkontakt: Haken + Kabel (Cagatay)

- Korrektur: Der Anhänger berührt die Haut **nicht**. Er hängt an
  einem Haken am Ohrloch; ein einsteckbares Kabel führt die
  Elektroden zum Ohr. Kompakt, kein Klotz am Ohr, als Designziel.
- Damit ist die Hautsenke/Hautkontakt-Randbedingung der Thermik
  (Commits f98685a, f44c786) ersetzt: Wärme geht nur über
  Konvektion/Strahlung beider Gehäuseseiten an die Umgebung,
  Haken/Kabel allenfalls als kleine Wärmebrücken.
- Modellbefund ohne Hautsenke (Annahmen markiert): 0,05 W Batterie
  29,8 °C, 0,1 W 34,0 °C, 0,25 W außen 46,3 °C / Batterie
  46,6 °C / innen 43,6 °C, 0,5 W Batterie 67,6 °C. Kompakt trägt
  thermisch nur bei kleinem Leistungsbudget; Fläche/Spreizung/
  Gehäuseleitung sind Hebel, Kapton-Anzahl nicht. Kein
  Dauerkontakt-Risiko durch den Anhänger selbst, dafür heißes
  Gehäuse bei Berührung/Verhaken und Kabel-/Steckerfragen.
- Elektrodenkontakt bleibt separate Frage, nicht ausgelegt.

### 2026-12-26 — Realistischer Nutzbereich und Fail-Safe (Cagatay)

- Designprinzip: Stimulationsleistung sehr wenig und gedeckelt,
  volle Geräte-Leistung wird nie genutzt. Oberhalb des
  vorgeschriebenen Nutzbereichs läuft das Gerät außerhalb des
  Maßes und darf kaputt gehen (Opfer-Widerstand durchbrennen) —
  fail-safe statt fail-operational, schützt Bauteile und Träger.
- Feinsweep Gesamtabwärme 0,01–0,15 W (Modell, Annahmen
  markiert): definierter Nutzbereich kontinuierlich ≤ 0,10 W
  (außen 33,8 °C, Batterie 34,0 °C, Margen 9,2 K Berührungs-/
  26,0 K Batterie-Referenz), 0,10–0,15 W Rand, darüber
  außerhalb. Duty Cycle starker Hebel (0,25 W Spitze bei 25 %
  → Batterie 30,9 statt 46,6 °C). Smartwatch-Auslagerung hält
  Anhänger-Minimum (angenommen 0,02–0,08 W) im Maß; alles lokal
  (0,15–0,25 W angenommen) ist Rand bzw. außerhalb.
- Fail-Safe-Prinzip mit ehrlichen Lücken dokumentiert
  (safety-and-risks 5.3): Fail-Short-Tail-Risiko, Redundanz,
  unabhängiges Strom-/Dauer-Limit, Offen-Erkennung bleiben
  Expertenfragen. Keine Schaltung/Parameter ausgelegt.

### 2026-12-26 — Sicherheitslücken als Defense-in-Depth-Architektur geschlossen (Konzept)

- Auftrag (Cagatay): Lücken nicht einfach, sondern gut und sicher
  füllen, sodass es technisch einsatzbereit wäre — als Konzept/
  Sicherheitsarchitektur für die Expertenrunde, keine
  Stimulationsschaltung/Parameter, keine medizinische Freigabe.
- Ergebnis: [safety-architecture.md](safety-architecture.md) mit
  Schichten 0–8 (Nutzbereich, unabhängiges Strom-/Dauer-Limit,
  zwei diverse Opfer-/Trennelemente in Serie, Watchdog,
  Temperatur-Abschaltung mit Latch, Batterie-Schutz, Selbsttest
  mit Startverweigerung + Zustandsanzeige, Mechanik/Kabel/
  Dichtung, Fehlklassifikations-Deckelung), FMEA-Tabelle F1–F14
  mit Restrisiko und Nachweisauftrag.
- Modellquantifizierung (Annahmen markiert, Simulation Abschnitt
  „Defense in depth“): ein Element ~2,06 % Opfer-Schicht versagt,
  p99,9-Fehlerenergie 1200 pu·s; zwei unabhängig ~0,06 %; mit
  Common-Cause β=0,1 ~0,30 %; volle Architektur (Watchdog +
  unabhängige Energie-Kappe angenommen 2 pu·s) p99,9 = 2,0 pu·s,
  auch pessimistisch bei p=10 %. Selbsttest 99 % Abdeckung
  (Annahme): unerkannte Defektstarts 1,0 % → 0,01 %.
  Temperatur-Abschaltung (Schwellen angenommen): 0,5 W
  Batterie-Spitze 65,6 → 34,6 °C.
- Ehrliche Einordnung: technisch als Konzept geschlossen;
  qualifizierte Grenzwerte, bewiesenes Fail-Open, reale
  Diagnoseabdeckung, Platzierung/Haut (F11 offen), Wirksamkeit,
  Ethik/Zulassung bleiben Experten-/Laborfragen. Keine
  Behauptung „einsatzbereit am Körper“.

## Offene Entscheidungen (Eigentümer)

- [ ] **Repository-Umbenennung** `tVNS_deviceplan` → `vagalBrake`
      manuell ausführen (oder bewusst nicht).
- [ ] **Sichtbarkeit:** Das Repository ist öffentlich. Ob es öffentlich
      bleibt oder privat gestellt wird, ist eine Privatsphäre-/
      Veröffentlichungsentscheidung des Eigentümers und wurde hier
      nicht eigenmächtig geändert. Zu bedenken u. a.: Konzept- und
      Gesundheitsbezug, historische Skizze im Bestand, spätere
      Ethik-/Publikationspläne.
- [ ] **Zweckbestimmung:** Papierkonzept, Labor-Forschung unter
      Aufsicht oder perspektivisch reguliertes Produkt?
      (siehe safety-and-risks, Abschnitt 1)
- [ ] **Aufsicht/Ethik:** Zuständige Ethikkommission, Laboraufsicht,
      verantwortliche Personen — falls es über das Konzept hinausgeht.

## Offene Fragen (Konzept)

- [ ] Wirkannahme präzisieren: Was genau soll „dynamische
      Parasympathikus-Unterstützung gegen noradrenerge Überlastung“
      messbar bedeuten — und woran würde man Scheitern erkennen?
- [ ] Sensorik/Regelung als Konzeptfrage: Woran wird Überlastung
      erkannt, mit welcher Fehlerrate, und was ist das sichere
      Verhalten bei Fehlklassifikation?
- [ ] Platzierung/Timing als Forschungsfragen (keine Anleitung):
      Wer klärt sie, nach welchem Standard, in welchem Design?
- [ ] Abbruchkriterien festlegen (safety-and-risks, Abschnitt 7).
- [ ] Haut/Elektrode: Materialien, Kontakt, Hygiene, Ausschluss-
      kriterien (safety-and-risks, Abschnitt 3).
- [ ] Temperatur-Sandwich: Materialfragen und Messplan
      ([temperature-sandwich.md](temperature-sandwich.md)).
- [ ] Batterie: Zelltyp, thermische Trennung, Schutz, Laden,
      Überwachung.
- [ ] Teileliste von Januar 2026: Status noch aktuell? (Nur
      Bestandsaufnahme, keine Kauf-/Bauentscheidung.)
- [ ] Lizenz für Dokumentation/Code, falls öffentlich weitergeführt.
