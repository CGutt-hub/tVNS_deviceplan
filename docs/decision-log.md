# Entscheidungslog und offene Fragen

Format: Datum — Entscheidung/Frage — Begründung/Status.
Offene Punkte werden nicht mit erfundenem Inhalt gefüllt; sie bleiben
offen, bis sie geklärt sind.

## Entscheidungen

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

### 2026-12-26 — Ordnerstruktur vorbereitet, leer

- `hardware/kicad/`, `hardware/fabrication/` und `mechanical/` sind
  dokumentierte, leere Strukturen für spätere Arbeit — kein
  Schaltplan, kein PCB, keine Gerber-Dateien.

### 2026-12-26 — Schutzkonzept Opfer-Widerstand dokumentiert, Lücken offen

- Cagatays vorhandenes Konzept: ein Widerstand vor dem Ohr, der bei
  Überspannung unter jedem Umstand kaputtgehen und den Pfad trennen
  soll (sacrificial resistor). Als Schutzidee dokumentiert in
  [safety-and-risks.md](safety-and-risks.md), Abschnitt 5.1.
- Ausdrücklich **nicht** als gelöst markiert: Die Lückenliste in
  Abschnitt 5.2 (u. a. kein Strom-Limit im Normalbetrieb,
  Ausfallmodus offen vs. kurzgeschlossen unbewiesen, keine
  Redundanz, keine Überwachung, Platzierung/Haut, Dauer/Timing,
  Thermik, Batterie, keine medizinische Validierung) bleibt offen.
- Keine Werte/Auslegung für das Element in diesem Repository.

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
- [ ] Opfer-Widerstand: Lückenliste safety-and-risks Abschnitt 5.2
      qualifiziert prüfen (Ausfallmodus, Redundanz, Überwachung,
      Normalbetrieb-Begrenzung) — bis dahin Schutzidee, kein
      nachgewiesener Schutz.
- [ ] Teileliste von Januar 2026: Status noch aktuell? (Nur
      Bestandsaufnahme, keine Kauf-/Bauentscheidung.)
- [ ] Lizenz für Dokumentation/Code, falls öffentlich weitergeführt.
