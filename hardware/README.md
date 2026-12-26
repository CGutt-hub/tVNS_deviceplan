# Hardware (vorbereitete Struktur, kein Design)

Dieser Ordner bereitet nur eine Struktur für mögliche spätere
Hardware-Arbeit vor. Er enthält **kein** fertiges oder
stimulationsfähiges Design, keinen Schaltplan und kein PCB-Layout.

Voraussetzung für jede Hardware-Arbeit über die Dokumentation hinaus
ist die Klärung in [../docs/safety-and-risks.md](../docs/safety-and-risks.md)
(Zweckbestimmung, Ethik, Aufsicht, Abbruchkriterien).

## Struktur

- [`kicad/`](kicad/README.md) — Platz für ein künftiges KiCad-Projekt,
  aktuell leer und nur dokumentiert.
- [`fabrication/`](fabrication/README.md) — Fertigungsprozess
  (KiCad → Gerber → PCBWay) als Prozessbeschreibung, ohne Dateien.

Mechanik, Band und Thermik stehen in
[../mechanical/README.md](../mechanical/README.md) bzw.
[../docs/temperature-sandwich.md](../docs/temperature-sandwich.md).
