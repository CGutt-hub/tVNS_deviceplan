# Sicherheit und Risiken

> **Dieses Dokument steht bewusst prominent. Es ist der Rahmen für
> alles andere in diesem Repository.**
>
> vagalBrake ist ein Forschungskonzept, **kein Medizinprodukt** und
> **keine Anwendung**. Es gibt hier keine Freigabe für einen Bau zur
> Anwendung am Körper, kein Selbstexperiment und keine
> Anwendungsanleitung — zu Elektrodenplatzierung, Timing oder
> Stimulationsparametern wird hier bewusst nichts als Anleitung
> angegeben.

## 1. Medizinprodukt- und Zweckbestimmungsfrage

- Sobald ein Gerät mit der Absicht entwickelt oder verwendet wird,
  physiologische Zustände zu beeinflussen, stellt sich die Frage der
  Medizinprodukt-Einordnung (in der EU u. a. MDR), inklusive
  Zweckbestimmung, Risikoklassifizierung, klinischer Bewertung und
  Herstellerpflichten. Diese Einordnung ist hier **nicht** geklärt.
- Auch „nur für mich selbst“ oder „nur Forschung“ beseitigt diese
  Fragen nicht automatisch; Eigenbau und Eigenanwendung haben eigene
  rechtliche und sicherheitstechnische Dimensionen.
- Offene Frage: Welche Zweckbestimmung wäre überhaupt angestrebt —
  reines Konzept/Papier, Labor-Forschungsaufbau unter Aufsicht, oder
  perspektivisch ein reguliertes Produkt? Jede Antwort ändert
  Anforderungen, Dokumentation und erlaubte nächste Schritte.
- Bis diese Frage mit qualifizierter Beratung (Regulatorik/Ethik)
  geklärt ist, bleibt der Status: **Konzeptdokumentation**.

## 2. Keine Selbstanwendung

- Keine Anwendung am eigenen oder fremden Körper auf Basis dieses
  Repositories.
- Kein Selbstexperiment als Abkürzung an Ethik, Aufsicht oder
  Sicherheitsprüfung vorbei. Forscher an sich selbst ist keine
  Aufsicht.
- Historische Notizen im Repository (siehe `Stim plan.txt`,
  Januar 2026) sind Bestand, keine Freigabe und keine Anleitung.
  Sie wurden nicht sicherheitstechnisch geprüft.

## 3. Haut, Elektrode, Kontakt (als Risikofelder, nicht als Anleitung)

Diese Punkte sind offene Risikofragen, keine Gebrauchshinweise:

- Hautreaktionen, Irritation und Verbrennungs-/Schädigungsrisiken an
  der Kontaktstelle — abhängig u. a. von Kontaktqualität, Dauer,
  Hautzustand und Material. Grenzwerte und Prüfverfahren sind hier
  **nicht** festgelegt und müssten qualifiziert bestimmt werden.
- Elektrodenmaterial, -alterung, Übergangswiderstände und deren
  Veränderung über die Zeit (Austrocknung, Bewegung, Schweiß) als
  unbekannte Größen.
- Hygiene, Wiederverwendung, Materialverträglichkeit bei längerem
  Hautkontakt.
- Fehlzustände: Wackelkontakt, Kabelbruch, ungewollter Kontakt,
  Flüssigkeit, beschädigte Isolierung.
- Besondere Verletzlichkeiten (z. B. vorgeschädigte Haut,
  Implantate, Herz-Kreislauf-Vorerkrankungen, Medikation,
  Schwangerschaft, Minderjährige) — Ausschlusskriterien wären vor
  jeder Forschung zu definieren, nicht nachträglich.

## 4. Platzierung und Timing (offene Fragen, keine Anleitung)

- Wo, wann und wie lange ein solches Konzept überhaupt wirken
  sollte, ist eine offene wissenschaftliche und sicherheitstechnische
  Frage — hier wird dazu keine Anwendungsvorgabe gemacht.
- Timing-Fragen (Auslöser, Dauer, Wiederholung, Wechselwirkungen mit
  Schlaf, Belastung, Medikation oder anderen Interventionen) sind
  ungeklärt und gehören in ein begutachtetes Forschungsdesign, nicht
  in eine Bastelanleitung.
- Dynamische Regelung („Brake“ bei Überlastung) wirft zusätzlich
  Fragen nach Sensorik, Fehlklassifikation und sicherem Verhalten bei
  falscher Auslösung bzw. ausbleibender Auslösung auf. Unbeantwortet.

## 5. Elektrische und thermische Risiken (Konzeptfragen)

- Fehlerfälle statt Normalbetrieb denken: Kurzschluss, Bauteilausfall,
  Softwarefehler, hängender Ausgang, leere/defekte Batterie,
  Ladefehler. Ein sicheres Konzept müsste für jeden Fehlerfall ein
  definiertes, ungefährliches Verhalten nachweisen — das ist hier
  nicht geschehen.
- Lithium-Akkus und Wärme sind ein eigenes Risikofeld; siehe
  [temperature-sandwich.md](temperature-sandwich.md): Batterie
  thermisch von der heißen Seite trennen, keine Lade-/Betriebszustände
  ohne Prüfung, mechanischer Schutz gegen Beschädigung.
- Wärme an der Haut ist selbst ein Risiko (siehe Abschnitt 3) und
  kein Nebeneffekt, den man wegdesignen kann, ohne ihn zu messen.

## 6. Ethik und Labor-Aufsicht für Forschung

Vor jeder Forschung, die über Papier/Konzept hinausgeht, offen zu
klären:

- Ethikvotum bzw. zuständige Ethikkommission und deren Anforderungen.
- Labor-/Institutionsaufsicht: Wer verantwortet Aufbau, Prüfung und
  Abbruch? Wer darf teilnehmen, wer nicht?
- Einwilligung, Aufklärung, Datenschutz (physiologische Daten sind
  besonders sensibel), Datenminimierung und Aufbewahrung.
- Studien-/Versuchsdesign mit vorab festgelegten Endpunkten statt
  explorativem Ausprobieren am Menschen.
- Versicherung, Haftung und Dokumentationspflichten.
- Interessenkonflikte und Veröffentlichungsdruck als Bias-Quellen —
  gerade bei einem Konzept, das persönlich motiviert ist.

## 7. Abbruchkriterien (als offene Fragen formuliert)

Noch **nicht** festgelegt — vor jeder weiteren Stufe zu definieren:

- Welche beobachtbaren Zeichen (Haut, Befinden, Messwerte,
  Geräteverhalten) erzwingen einen sofortigen Abbruch?
- Wer darf/kann abbrechen, und ist der Abbruch jederzeit und ohne
  Software möglich (harter, physischer Stopp)?
- Welche Schwellen gelten für Temperatur, Kontaktqualität und
  Gerätefehler — und wer legt sie nach welchem Standard fest?
- Was passiert nach einem Abbruch: Dokumentation, Nachsorge,
  Ursachenklärung, Sperre für erneute Versuche bis zur Klärung?
- Unter welchen Bedingungen wird das ganze Konzept gestoppt
  (z. B. regulatorisch nicht darstellbar, Risiko ohne Aufsicht nicht
  beherrschbar, Materialfragen nicht lösbar)?

## 8. Was dieses Repository deshalb nicht enthält

- keine Auslegung einer Stimulationsschaltung zur Anwendung am Körper,
- keine Stimulationsparameter (Strom, Spannung, Frequenz, Pulsbreite,
  Dauer) als Bau- oder Anwendungsanleitung,
- keine Elektrodenplatzierungs- oder Timing-Anleitung,
- kein fertiges, stimulationsfähiges Design,
- keine Ermutigung zum Nachbau.

Konzept, Thermik, Mechanik, Dokumentation und Sicherheit sind der
Gegenstand dieses Repositories. Alles darüber hinaus braucht erst
die oben genannten Klärungen.
