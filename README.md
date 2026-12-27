# vagalBrake

Forschungskonzept zur dynamischen Parasympathikus-Unterstützung bei
noradrenerger Überlastung.

> **Status: Konzept- und Forschungsdokumentation. Kein Medizinprodukt.
> Keine Anwendung am Körper. Kein Selbstexperiment.**
>
> Dieses Repository enthält kein fertiges, stimulationsfähiges Design,
> keine Bauanleitung zur Anwendung am Körper und keine
> Stimulationsparameter als Anleitung. Wer hier etwas findet, das wie
> eine Anwendungsanleitung aussieht, liest es falsch — der maßgebliche
> Rahmen steht in [docs/safety-and-risks.md](docs/safety-and-risks.md).
> Vor jeder weiteren Arbeit an diesem Konzept ist dieser Abschnitt zu
> lesen.

## Worum es geht

Die Idee hinter vagalBrake: ein System, das — als Forschungskonzept —
dynamisch parasympathische Gegenregulation unterstützen soll, wenn
noradrenerge Überlastung droht oder vorliegt. „Brake“ steht dabei für
das Abbremsen einer Übererregung, nicht für ein fertiges Gerät.

Was dieses Repository leisten soll:

- das Konzept, seine Annahmen und seine offenen Fragen ehrlich
  festhalten,
- thermische und mechanische Konzeptfragen (Temperatur-Sandwich,
  Batterie, Gehäuse/Band) strukturiert dokumentieren,
- Entscheidungen und verworfene Wege nachvollziehbar machen
  (Entscheidungslog),
- eine leere, dokumentierte Ordnerstruktur für spätere
  KiCad-/Fertigungsarbeit vorbereiten — ohne fertiges Design,
- Risiken, regulatorische Fragen und Abbruchkriterien prominent und
  früh sichtbar machen, statt sie ans Ende zu schieben.

Was es ausdrücklich **nicht** ist:

- kein Medizinprodukt und kein Prototyp zur Anwendung,
- keine Anleitung zum Bau eines Stimulationsgeräts für den Körper,
- keine Anleitung zu Elektrodenplatzierung, Timing oder
  Stimulationsparametern,
- keine Einladung zum Selbstexperiment — auch nicht „vorsichtig“,
  auch nicht an sich selbst als Forscher.

## Formfaktor und Stufen (Konzept)

- **Formfaktor Ohranhänger** (26.12.2026): Der Hänger enthält die
  Technik, **berührt die Haut nicht** — er hängt an einem Haken am
  Ohrloch, ein einsteckbares Kabel führt die Elektroden zum Ohr.
  Kompakt, kein Klotz am Ohr, als Designziel. Exakte Schichtfolge
  außen → innen: **Wasserfestes Gehäuse – Hitzebauteile – PCB –
  Nicht-Hitze-Bauteile – Kapton – Abschirmblech – Batterie –
  Wasserfestes Gehäuse**. Schichtfolge
  und Modellbefunde: [docs/temperature-sandwich.md](docs/temperature-sandwich.md),
  [simulation/README.md](simulation/README.md).
- **Spätere Stufe Smartwatch-Kopplung:** Details der Erkennung und
  Regelung hängen konzeptionell an einer Kopplung zu einer Smartwatch
  (z. B. Puls-/Zustandsproxys). Vision als Forschungsprogramm, nicht
  als Produktversprechen: Aufregung etwa vor einer Präsentation
  erkennen und gegenregulieren, damit ordentliches Denken möglich
  bleibt statt Fight-Flight-Freeze. Ob Erkennung valide, Regelung
  stabil und Wirkung überhaupt vorhanden ist, müsste erst — mit
  Experten und Ethik — getestet werden, wenn es soweit ist.
  Physiologische Wirksamkeit ist nicht belegt und wird nicht
  behauptet; Reihenfolge bleibt Sicherheit/Thermik/Regelung als
  Modell, dann empirische Prüfung.

## Name und Repository

Der Konzeptname **vagalBrake** wurde am 26.12.2026 angenommen.
Das Repository heißt derzeit noch `tVNS_deviceplan`; die Umbenennung
auf `vagalBrake` ist ein manueller Schritt in den GitHub-Einstellungen
(siehe Entscheidungslog) und zum Zeitpunkt dieser Dokumentation noch
nicht erfolgt.

Die öffentliche Sichtbarkeit dieses Repositories ist eine bewusste
Privatsphäre-/Veröffentlichungsentscheidung des Eigentümers und wird
hier nicht eigenmächtig geändert. Sie ist im Entscheidungslog als
offene Entscheidung markiert.

## Bestehender Bestand

- [`Stim plan.txt`](Stim%20plan.txt) — vorhandene Skizze aus dem
  Januar 2026 (Power-/Signal-/Monitoring-Übersicht, Setup-Notiz und
  Teileliste mit damaligem Status). Sie wird unverändert respektiert
  und hier nicht als Anleitung ausgebaut, optimiert oder freigegeben.
  Einordnung, Lücken und offene Fragen dazu:
  [docs/existing-stim-plan.md](docs/existing-stim-plan.md).
  Auswertung und Abgleich mit dem heutigen Stand (2026-12-26):
  [docs/originalplan-abgleich.md](docs/originalplan-abgleich.md).
- Letzter inhaltlicher Stand vor dieser Dokumentation: Januar 2026.
  Ob Teile, Annahmen oder Statusangaben aus dieser Zeit noch stimmen,
  ist **nicht** geprüft und als offen markiert.

## Struktur

```text
.
├── README.md                  Diese Datei: Zweck, Status, Struktur
├── Stim plan.txt              Historischer Bestand (Jan 2026), unverändert
├── docs/
│   ├── safety-and-risks.md    Sicherheit, Risiken, Ethik, Abbruchkriterien
│   ├── safety-architecture.md Defense-in-Depth-Konzept, FMEA, Restrisiken
│   ├── temperature-sandwich.md Thermik-/Mechanik-Konzept
│   ├── existing-stim-plan.md  Einordnung des Bestands, Lücken
│   └── decision-log.md        Entscheidungen + offene Fragen
├── hardware/
│   ├── README.md              Hardware-Struktur, Grenzen
│   ├── kicad/README.md        Vorbereitete KiCad-Struktur (leer)
│   └── fabrication/README.md  Gerber-/PCBWay-Prozess (nur Prozess)
├── simulation/                Thermik-/Schutz-/Regelkreis-Modell (keine Messung)
├── mechanical/
│   └── README.md              Mechanik/Band/Gehäuse — Konzeptfragen
└── .gitignore                 u. a. KiCad-Arbeitsdateien
```

## Reihenfolge der Arbeit (Konzeptphase)

1. Sicherheit, Ethik und regulatorische Einordnung klären
   ([docs/safety-and-risks.md](docs/safety-and-risks.md)).
2. Offene Konzept- und Materialfragen beantworten oder als
   unbeantwortet stehen lassen
   ([docs/decision-log.md](docs/decision-log.md),
   [docs/temperature-sandwich.md](docs/temperature-sandwich.md)).
3. Erst wenn Aufsicht, Ethik und Zweckbestimmung geklärt sind:
   über Hardware-Entwürfe überhaupt nachdenken. Die vorbereitete
   KiCad-Struktur ist dafür nur ein leerer Rahmen.

## Ehrlicher Status

- Konzept: ja. Geprüftes Design: nein.
- Sicherheitsarchitektur (Defense in Depth, FMEA, quantifizierte
  Restrisiken im Modell): [docs/safety-architecture.md](docs/safety-architecture.md).
  Konzeptionell geschlossen für die Expertenrunde, **nicht**
  einsatzbereit am Körper; Nachweis, Grenzwerte, Ethik und
  Zulassung bleiben Experten-/Laborfragen.
- Simulation (Thermik/Schutz/Regelung, Modell mit Annahmen):
  [simulation/](simulation/README.md). Messungen/Validierung: keine.
- Medizinische Wirksamkeit: nicht belegt, nicht behauptet.
- Nächster sinnvoller Schritt ist Klärung (Sicherheit/Ethik/Material),
  nicht Bauen.
