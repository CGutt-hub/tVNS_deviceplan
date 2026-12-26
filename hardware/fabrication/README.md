# Fertigung: KiCad → Gerber → PCBWay (nur Prozess)

Prozessbeschreibung für den Fall, dass es irgendwann ein geprüftes,
freigegebenes Platinen-Design geben sollte. Aktuell gibt es **kein**
Design und **keine** Gerber-Dateien; dieser Text ist keine
Bestellanleitung für ein Stimulationsgerät.

## Prozessschritte (allgemein)

1. **Design-Freeze:** Schaltplan/PCB in KiCad finalisieren,
   Design-Rule-Check (DRC) und Electrical-Rules-Check (ERC) ohne
   offene Fehler, Revision im Entscheidungslog festhalten.
2. **Gerber-Export aus KiCad:** Fertigungsdaten exportieren
   (Kupferlagen, Lötstopplack, Bestückungsdruck, Bohrdaten,
   Kontur). In KiCad über den Plot-/Gerber-Dialog des PCB-Editors;
   Bohrdateien separat erzeugen.
3. **Prüfung der Ausgaben:** Gerber-Dateien in einem Viewer
   kontrollieren (Lagen vollständig, Kontur geschlossen, Bohrungen
   plausibel), Dateiliste gegen die Anforderungen des Fertigers
   abgleichen.
4. **Upload bei PCBWay:** Gerber-Archiv (ZIP) im PCBWay-Bestellprozess
   hochladen, Platinenparameter (u. a. Lagenzahl, Material, Dicke,
   Oberfläche, Stückzahl) aus dem Design übernehmen — nicht raten.
   Die Online-Vorschau/Prüfung des Fertigers abwarten und Rückfragen
   klären, statt sie zu überspringen.
5. **Eingangskontrolle:** Gelieferte Platinen gegen die Gerber-Daten
   und den Bestückungsplan prüfen, bevor irgendetwas bestückt wird.
6. **Dokumentation:** Bestelldaten, Revision, Fertiger-Rückfragen und
   Prüfergebnisse hier bzw. im Entscheidungslog ablegen.

## Ablagekonvention

- Fertigungsstände als datierte, revisionsbenannte Ordner, z. B.
  `2026-12-26_rev-A/` mit Gerber-ZIP und kurzer Notiz (Designstand,
  DRC/ERC-Ergebnis, Bestellnummer erst nach Bestellung).
- Keine stillen Überschreibungen: Neuer Stand = neuer Ordner.

## Offene Fragen

- [ ] Gibt es überhaupt ein Design, das in Fertigung gehen darf?
      (Sicherheits-/Ethikrahmen, siehe
      [../../docs/safety-and-risks.md](../../docs/safety-and-risks.md))
- [ ] Fertigerwahl und Parameter erst mit konkretem, geprüftem
      Design festlegen — PCBWay ist hier der dokumentierte
      Prozessweg, keine Vorab-Entscheidung für ein Produkt.
- [ ] Kosten, Lieferzeit und Zoll erst bei konkreter Bestellung
      prüfen, nicht als Annahmen dokumentieren.
