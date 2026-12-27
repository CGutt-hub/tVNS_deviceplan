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

### 5.0 Formfaktor Ohranhänger — zusätzliche thermische Risikofelder

Formfaktor (26.12.2026), exakte Schichtfolge außen → innen
(Cagatays Korrektur): **Wasserfestes Gehäuse – Hitzebauteile –
PCB – Nicht-Hitze-Bauteile – Kapton – Abschirmblech – Batterie –
Wasserfestes Gehäuse** (Shielding-Vorschlag 27.12.2026). Der Anhänger berührt die Haut nicht, er hängt an
einem Haken am Ohrloch; ein einsteckbares Kabel führt die
Elektroden zum Ohr (separate Kontaktfrage). Daraus folgen
eigene, offene Risikofragen (Modellbefunde in
[../simulation/README.md](../simulation/README.md), Abschnitt 0;
Annahmen, keine Messwerte, keine Freigabe):

- **Heiße Außenfläche:** Die nach außen gerichtete Seite ist
  absichtlich die warme Seite — Kontakt- und Verbrennungsfrage bei
  Berührung (eigene Hand, andere Personen, Kinder, Textilien),
  inklusive Fehlerfall mit maximaler Wärme. Referenzwerte ersetzt
  keine qualifizierte Grenzwertfestlegung.
- **Heißer frei hängender Anhänger:** Ohne Hautsenke wird das
  Gehäuse im Modell bei 0,25 W außen 46,3 °C / innen 43,6 °C,
  bei 0,5 W über 60 °C. Berührung, Verhaken in Kleidung/Haaren,
  Anliegen an der Haut im Fehler-/Bewegungsfall und Kinderhände
  sind zu bewerten; kein Dauerkontakt ist nicht dasselbe wie kein
  Kontakt.
- **Haken und Kabel:** Zug am Ohrloch, Hakenbruch/-verlust,
  Kabelzug und -bruch, Steckverbindung (wasserdicht? Zugentlastung?
  Fehlstecken?), Kabel als unbeabsichtigte Wärmebrücke zum Ohr.
  Elektrodenkontakt selbst ist separate Risikofrage (Abschnitt 3),
  hier nicht ausgelegt.
- **Grenzen der Kapton-Schicht:** Elektrische Isolierung und
  Hitzebeständigkeit sind nicht dasselbe wie thermischer Schutz der
  Batterie. Dünne Lagen sind im Modell ein schwacher
  Wärmewiderstand; ohne Hautsenke setzt Konvektion an beiden
  Gehäuseseiten die Batterietemperatur.
  Klebstoffe, Kanten, Scheuern, Feuchtigkeit/Schweiß und Alterung
  sind ungeprüft.
- **Abschirmblech zwischen Kapton und Batterie (Vorschlag
  27.12.2026):** Löst den Batterie-als-Shielding-Widerspruch des
  Originalplans theoretisch auf, schafft aber eigene Risiken:
  Kurzschluss Blech↔Zelle bei Isolierungsversagen/Scheuern,
  scharfe Blechkanten, ungebundenes Blech als Antenne,
  Antennen-Verstimmung des ESP32, Wärmebrücke um die Kapton-Kante,
  Korrosion im wasserdichten Gehäuse. Erdung, Material/Dicke,
  Kanten-Isolierung und EMV-Wirksamkeit sind Fachprüfung; im
  1D-Thermikmodell ist das Blech neutral (s.
  temperature-sandwich.md).
- **Wasserdichtigkeit vs. Wärmeabfuhr:** Ein wasserfestes Gehäuse
  ist thermisch geschlossen in beide Richtungen; dickeres
  Kunststoffgehäuse heizt im Modell Batterie und Hitzebauteile
  deutlich. Dichtungsversagen, Schweiß/Feuchtigkeit im Gehäuse,
  Korrosion und Druckausgleich sind offene Fragen; keine
  Schutzart (IP) ist behauptet oder geprüft.
- **Batterie zwischen Abschirmblech und Innengehäuse:** Zelle im frei
  hängenden, wasserdichten Gehäuse; mechanischer Schutz bei
  Sturz/Schwingen, Aufblähen gegen die Gehäusewand,
  Dichtungsdruck und Wärmeabfuhr ohne Hautsenke sind ungeklärt.
- **Kein Hautkontakt als Annahme:** Die Thermik rechnet ohne
  Hautsenke. Berührt der heiße Anhänger doch Haut (Bewegung,
  Liegen, Verhaken), ist das ein eigener Zustand mit eigener
  Bewertung, nicht der Normalfall des Modells.
- **Smartwatch-Kopplung als spätere Stufe:** Erkennung von Aufregung
  und dynamische Gegenregulation (Forschungsvision) werfen
  Fehlklassifikation, Verzögerung, Datenschutz physiologischer
  Daten und sicheres Verhalten bei falscher/ausbleibender Auslösung
  auf — unbeantwortet, siehe Abschnitt 4 und 6.

### 5.1 Vorhandenes Schutzkonzept: Opfer-Widerstand (sacrificial resistor)

Von Cagatay eingebracht und hier als vorhandenes Konzept dokumentiert
(26.12.2026): Vor dem Ohr ist ein Widerstand als Überspannungsschutz
platziert, der bei Überspannung unter jedem Umstand kaputtgehen — also
sich opfern — und damit den Strompfad zum Ohr unterbrechen soll
(sacrificial resistor / Opfer-Widerstand).

Das ist als Schutz*idee* ernst zu nehmen: Ein bewusst opferbares
Element im Pfad zum Körper, das im Fehlerfall trennen soll, statt den
Fehler an die Kontaktstelle weiterzugeben, ist ein nachvollziehbarer
Sicherheitsgedanke. Dokumentiert ist damit aber nur das Konzept —
**nicht** ein nachgewiesener Schutz. Ob das Element in jedem
relevanten Fehlerfall tatsächlich sicher und rechtzeitig trennt, ist
unbewiesen; es gibt hier keine Prüfung, Messung oder Validierung
dazu, und dieses Dokument legt das Element nicht aus (keine Werte,
keine Bauteilwahl, keine Schaltungsauslegung).

### 5.2 Was ein einzelner Opfer-Widerstand nicht abdeckt — offene Sicherheitslücken

Die folgenden Punkte sind ausdrücklich als **offene
Sicherheitslücken / Prüfpunkte** markiert, nicht als gelöst. Ein
einzelnes opferbares Element ersetzt keine dieser Klärungen:

- **Kein Strom-Limit im Normalbetrieb:** Der Opfer-Widerstand soll
  erst im Überspannungs-Fehlerfall reagieren. Er begrenzt für sich
  genommen nicht, was im fehlerfreien Betrieb an der Kontaktstelle
  ankommt; ein Normalbetrieb ohne eigene, geprüfte Begrenzung bleibt
  eine offene Lücke.
- **Ausfallmodus des Widerstands selbst ungeklärt:** Ob er im
  Fehlerfall offen (trennend) oder kurzgeschlossen (nicht trennend)
  ausfällt, ist die entscheidende Frage — und unbeantwortet. Dazu
  kommen Toleranz, Alterung, Temperatur- und Vorgeschichts-
  abhängigkeit: Die Behauptung „geht unter jedem Umstand sicher
  kaputt“ ist eine Annahme, kein nachgewiesenes Verhalten.
- **Keine Redundanz (single point of failure):** Ein einziges
  Schutzelement ist ein einzelner Fehlerpunkt. Fällt es nicht wie
  angenommen aus, gibt es keine zweite, unabhängige Schutzebene.
- **Keine Überwachung/Erkennung:** Es ist nicht geklärt, ob und wie
  erkannt würde, dass der Schutz ausgelöst hat, dass er bereits
  vorgeschädigt ist oder dass der Kontakt schlecht ist. Ein still
  ausgelöster oder still versagender Schutz ist von außen nicht
  unterscheidbar — offene Lücke.
- **Kein Schutz bei falscher Platzierung / Hautkontakt /
  Hautschäden:** Platzierung, Kontaktqualität, Hautzustand,
  Irritation und Schädigungsrisiken an der Kontaktstelle (Abschnitt
  3 und 4) werden durch ein Überspannungs-Element nicht adressiert.
- **Keine Begrenzung von Dauer/Timing:** Wie lange und wie oft
  überhaupt etwas anliegen dürfte, Auslöse- und Wiederholungsfragen
  (Abschnitt 4) bleiben offen; der Opfer-Widerstand begrenzt keine
  Zeit.
- **Thermische Fehler nicht abgedeckt:** Wärme an der Haut, ein
  sich erhitzendes Schutzelement selbst und die Thermik des
  Temperatur-Sandwichs (temperature-sandwich.md) sind eigene
  Risikofelder, die ein elektrisches Opfer-Element nicht löst.
- **Batteriefehler nicht abgedeckt:** Zell-, Lade- und
  mechanische Batteriefehler (Abschnitt 5) liegen außerhalb dessen,
  was ein Element im Pfad zum Ohr abfangen könnte.
- **Keine medizinische Validierung:** Weder Schutzwirkung noch
  Wirksamkeit sind medizinisch geprüft oder belegt. Das Konzept
  ändert nichts am Status: kein Medizinprodukt, keine Anwendung,
  keine Freigabe (Abschnitte 1 und 2).

Erst wenn diese Punkte mit qualifizierter Prüfung (Elektrotechnik,
Medizin, Regulatorik/Ethik) geklärt wären, ließe sich von einem
Sicherheitskonzept sprechen — bis dahin bleibt es eine
dokumentierte Schutzidee mit benannten Lücken.

### 5.3 Vorgeschriebener Nutzbereich und Fail-Safe-Prinzip

Designprinzip (Cagatay, 26.12.2026): Die Stimulationsleistung ist
sehr wenig und gedeckelt; die volle Leistung des Geräts wird nie
genutzt und soll nie genutzt werden. Geht das Gerät über den
vorgeschriebenen Nutzbereich hinaus, läuft es außerhalb des
vorgesehenen Maßes und **darf kaputt gehen** — der
Opfer-Widerstand brennt durch und trennt den Pfad. Das schützt
Bauteile und Träger: **fail-safe statt fail-operational**. Ein
Gerät, das im Fehlerfall sicher stirbt, ist das Ziel; ein Gerät,
das im Fehlerfall weiterläuft, ist es nicht.

Thermisch ist der Nutzbereich im Modell definiert als
**kontinuierliche Gesamtabwärme ≤ 0,10 W** (gedeckelter
Stimulationsanteil sehr klein, Elektronik-Overhead dominiert;
Smartwatch-Auslagerung hält das Anhänger-Minimum im Maß).
0,10–0,15 W ist der Randbereich, darüber außerhalb des Maßes.
Modellzahlen und Annahmen:
[../simulation/README.md](../simulation/README.md), Abschnitt
„Realistic operating range“. Referenzwerte sind keine Freigabe.

Ehrliche Einordnung: Das Prinzip ist tragfähig, aber es steht und
fällt mit den Lücken aus 5.2. „Darf kaputt gehen“ schützt nur,
wenn das Element im Fehlerfall auch wirklich offen ausfällt
(Fail-Short-Tail-Risiko), wenn Redundanz den Einzelfehler
abfängt, wenn ein unabhängiges Strom-/Dauer-Limit den
Normalbetrieb begrenzt und wenn erkannt wird, ob das Element
bereits offen ist. Ohne diese Klärungen durch Experten bleibt
Fail-Safe eine Absicht, kein nachgewiesenes Verhalten. Keine
Schaltung und keine Parameter werden hier ausgelegt.

### 5.4 Defense-in-Depth-Architektur (konzeptionelle Schließung der Lücken)

Die Lücken aus 5.2 sind seit 26.12.2026 als Sicherheitsarchitektur
konzeptionell geschlossen:
[safety-architecture.md](safety-architecture.md). Jede Lücke hat
dort eine benannte, unabhängige Schutzschicht (unabhängiges
Strom-/Dauer-Limit, zwei diverse Opfer-/Trennelemente in Serie,
Watchdog, Temperatur-Abschaltung mit Latch, Batterie-Schutz,
Selbsttest mit Startverweigerung, Zustandsanzeige, Mechanik-/
Kabel-/Dichtungsanforderungen, Fehlklassifikations-Deckelung),
eine FMEA-Tabelle mit Restrisiko und Nachweisauftrag sowie
quantifizierte Modellwerte (Annahmen markiert).

Ehrliche Grenze: Konzeptionell geschlossen heißt nicht
nachgewiesen. Qualifizierte Grenzwerte, bewiesenes Fail-Open
realer Bauteile, reale Diagnoseabdeckung, Platzierung/Haut
(FMEA-Zeile F11 bleibt offen), medizinische Validierung, Ethik
und Zulassung können nur Experten/Labor klären. Der Status
bleibt: kein Medizinprodukt, keine Anwendung, kein
Selbstexperiment. Keine Schaltung und keine Parameter werden
ausgelegt.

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
- keine Werte, Bauteilwahl oder Auslegung für den Opfer-Widerstand
  oder andere Schutzelemente (nur das Konzept und seine Lücken,
  Abschnitt 5.1/5.2),
- keine Ermutigung zum Nachbau.

Konzept, Thermik, Mechanik, Dokumentation und Sicherheit sind der
Gegenstand dieses Repositories. Alles darüber hinaus braucht erst
die oben genannten Klärungen.
