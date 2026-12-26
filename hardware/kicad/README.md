# KiCad (leer, vorbereitet)

Hier läge ein künftiges KiCad-Projekt (Schaltplan/PCB). Aktuell ist
dieser Ordner **leer**: Es gibt keinen Schaltplan, kein Layout und
keine Auslegung einer Stimulationsschaltung zur Anwendung am Körper.

## Konventionen für später (falls es je so weit kommt)

- Ein KiCad-Projekt pro Ordner, Projektdateien (`.kicad_pro`,
  `.kicad_sch`, `.kicad_pcb`) gemeinsam einchecken.
- Arbeits-/Cache-Dateien nicht einchecken — siehe `.gitignore` im
  Repository-Root (KiCad-Abschnitt).
- Eigene Symbole/Footprints in projektlokalen Bibliotheken ablegen
  und die Bibliothekstabellen (`sym-lib-table`, `fp-lib-table`)
  mit einchecken, damit das Projekt ohne lokale Einstellungen öffnet.
- Fertigungsausgaben nicht hier ablegen, sondern nach
  [`../fabrication/`](../fabrication/README.md) (versioniert und mit
  Datum/Revision benannt).
- Jede Revision braucht einen Eintrag im
  [Entscheidungslog](../../docs/decision-log.md): Was hat sich
  geändert, warum, und in welchem Sicherheits-/Ethikrahmen?

## Vorher zu klären

- Zweckbestimmung, Ethik und Aufsicht
  ([../../docs/safety-and-risks.md](../../docs/safety-and-risks.md)).
- Ob und wofür überhaupt eine Platine gebraucht wird — ein
  Konzept braucht keine Platine, um ein gutes Konzept zu sein.
