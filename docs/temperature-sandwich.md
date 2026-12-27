# Temperatur-Sandwich (Konzept)

Status: Konzeptbeschreibung, keine geprüfte Konstruktion, keine
Materialfreigabe, keine Temperaturangaben als Ziel- oder Grenzwerte.
Alle quantitativen Fragen (Temperaturen, Dicken, Zeiten, Leistungen)
sind offen und müssten gemessen bzw. qualifiziert festgelegt werden —
sie werden hier nicht erfunden.

## Formfaktor: Ohranhänger (26.12.2026)

Cagatays Formfaktor: ein **Ohranhänger**, der die Technik enthält.
Er **berührt die Haut nicht**: Er hängt an einem Haken am Ohrloch,
und ein einsteckbares Kabel führt die Elektroden zum Ohr
(Elektrodenkontakt ist eine separate Frage, hier nicht ausgelegt).
Die frühere Hautsenke/Hautkontakt-Annahme (Commits f98685a,
f44c786) ist damit ersetzt.

**Exakte Schichtfolge außen → innen (Cagatays Korrektur,
26.12.2026):**

> **Wasserfestes Gehäuse – Hitzebauteile – PCB –
> Nicht-Hitze-Bauteile – Kapton – Abschirmblech – Batterie –
> Wasserfestes Gehäuse** (Shielding-Erweiterung 27.12.2026, s. u.)
>

Die frühere Folge (Außenfläche → Außenschale → PCB →
Kapton-Wicklung → Batterie → Innengehäuse → Innenfläche) war falsch
und ist ersetzt. Hitzebauteile sitzen direkt am äußeren
wasserfesten Gehäuse (Wärme-Abfuhr nach außen), die Batterie
zwischen Abschirmblech (hinter Kapton) und innerem wasserfesten Gehäuse. Beide
Gehäuseseiten geben Wärme nur per Konvektion/Strahlung an die
Umgebung ab; Haken/Kabel sind allenfalls kleine Wärmebrücken.
Wasserdicht heißt auch thermisch geschlossen: Das Gehäuse ist ein
Wärmewiderstand in beide Richtungen (Dichtung/IP als Konzept, keine
Schutzart behauptet).

Quantitative Einordnung steht im Simulationsmodell
([../simulation/README.md](../simulation/README.md), Abschnitt 0;
Annahmen markiert, keine Messwerte). Kernbefunde des Modells:

- Ohne Hautsenke (Annahmen im Simulations-README): 0,05 W
  Batterie 29,8 °C, 0,1 W 34,0 °C, 0,25 W Außenfläche 46,3 °C /
  Hitzebauteile 49,5 °C / Batterie 46,6 °C / Innenfläche 43,6 °C
  (Aufteilung 0,128 W außen / 0,111 W innen / 0,011 W
  Haken-Kabel), 0,5 W Batterie 67,6 °C. Der Anhänger wird ohne
  Hautpfad deutlich heißer als im ersetzten Modell; kompakt
  (kein Klotz am Ohr) trägt thermisch nur bei kleinem
  Leistungsbudget. Dafür entfällt Dauerkontakt-Risiko durch den
  Anhänger selbst; Berührung/Verhaken und Batterietemperatur
  werden die Fragen.
- Fläche, Spreizung, Gehäuseleitung und h_eff sind Hebel,
  Kapton-Anzahl nicht: Stirnfläche 1 → 4 cm² kühlt die Batterie
  bei 0,25 W 65,5 → 36,2 °C; Kapton 1 → 10 Lagen bei 0,5 W nur
  68,0 → 66,1 °C. Kapton bleibt elektrischer Isolator, kein
  thermischer Schild.

Offen bleibt alles unter „Was gemessen werden müsste“; die
Simulation ersetzt keine Messung am Prüfstand/Phantom.

## Shielding-Lösung: Kapton + Abschirmblech (27.12.2026, Vorschlag)

Der Widerspruch aus dem Originalplan („Battery between ESP32 and
analog components as shielding“) gegen die thermische Schichtfolge
ist als **Vorschlag aufgelöst**: Die Batterie muss nicht selbst
Abschirmung sein. Zwischen Kapton und Batterie liegt ein dünnes
**Abschirmblech** (z. B. Kupfer-/Nickelsilber-Folie, Material und
Dicke Fachprüfung). Kapton trennt thermisch und elektrisch zur
PCB-Seite, das Blech schirmt die Batterie-Seite gegen die
PCB-/Funk-Seite ab, die Batterie bleibt thermisch getrennt innen.

Theoretische Funktionsbedingungen (Konzept, keine Fertigungsangabe):

- Blech einseitig, niederohmig an PCB-GND angebunden (Erdungskonzept
  Fachprüfung); ungebundenes Blech wäre Antenne statt Schirm.
- Elektrische Isolierung Blech ↔ Zelle und Blechkanten (Kapton/
  Lack), kein Kurzschlussrisiko bei Scheuern, Aufblähen oder Sturz.
- Antennen-Keepout des ESP32 SuperMini freihalten: Blech darf die
  Antenne nicht abdecken oder verstimmen (Platzierung Fachprüfung).
- Intra-PCB-Kopplung (ESP32 ↔ Analogteil auf derselben Platte)
  löst das Blech hinter der PCB nicht; Masseführung/Partitionierung
  auf der Platte bleibt eigene EMV-Frage der Fachprüfung.
- Platzbudget: Blech + Isolierung addieren Dicke im Anhänger;
  Kompaktheit (kein Klotz am Ohr) gegenprüfen.

Thermik-Check im bestehenden 1D-Modell (Annahmen wie
[../simulation/README.md](../simulation/README.md): 2 cm²,
25 °C Umgebung, h_eff 12 W/m²K, kein Hautkontakt): Kupferblech
0,1 mm (k≈400 W/mK angenommen) hat R≈0,001 K/W und ändert nichts.
Mit angenommenem Interface-Widerstand 1 bzw. 5 K/W (Kleber/Kontakt,
Annahme) sinkt die Batterietemperatur bei 0,10 W von 34,0 auf
34,0 bzw. 33,9 °C, PCB-Seite steigt um ≤0,1 K; bei 0,25 W
Batterie 46,6 → 46,6 bzw. 46,4 °C. Das Blech ist thermisch
neutral bis leicht günstig und sprengt den Nutzbereich ≤0,10 W
nicht. Laterale Wärmespreizung im Blech ist im 1D-Modell nicht
abgebildet und wäre am Phantom zu messen; Wärmebrücke um die
Kapton-Kante herum ist durch Kanten-Isolierung zu verhindern.

Offen für die Fachprüfung: Blechmaterial/-dicke, Erdungspunkt,
Antennen-Keepout, Kanten-/Zell-Isolierung, Platzbudget, EMV-
Wirksamkeit (Messung, keine Behauptung).

## Ausgangsproblem

Im Konzept gibt es eine „heiße Seite“: eine Seite des Aufbaus, an der
Wärme entsteht oder anliegt. Diese Wärme darf weder

- die Haut bzw. die körperseitige Schicht unkontrolliert aufwärmen,
  noch
- die Batterie thermisch belasten, noch
- sich in einer Zwischenschicht stauen und zeitverzögert abgeben.

Daraus ergibt sich die Sandwich-Idee: Schichten mit getrennten
thermischen Aufgaben, statt eines homogenen Blocks.

## Schichtidee (von heiß nach körperseitig, konzeptionell)

1. **Heiße Seite**
   - Quelle bzw. Träger der Wärme im Konzept. Was genau die heiße
     Seite ist (Bauteile, Gehäusewand, Heizelement-Frage), ist offen
     und hier nicht ausgelegt.
   - Offene Fragen: Wärmeleistung im Normal- und Fehlerfall,
     zeitlicher Verlauf, Hotspots statt gleichmäßiger Wärme,
     Verhalten bei Ausfall einer Regelung/Kühlung.

2. **Nicht aufwärmende Zwischenschicht**
   - Aufgabe: Wärme nicht speichern und nicht an die nächste Schicht
     weiterreichen — also weder Wärmespeicher noch Wärmebrücke sein.
   - Offene Fragen: Welches Material erfüllt das bei geforderter
     Dicke, Flexibilität und Hautnähe? Wie verhält es sich unter
     Druck/Kompression (Bandzug), Feuchtigkeit/Schweiß und Alterung?
     „Isolierend“ auf dem Datenblatt ist nicht automatisch
     „nicht aufwärmend“ im getragenen, komprimierten Zustand.

3. **Temperaturisolierendes Band**
   - Das Band ist nicht nur Befestigung, sondern Teil der thermischen
     Trennung zwischen heißer Seite und Körper.
   - Kandidaten als Konzeptoptionen (keine Auswahl, keine Freigabe):
     - **Kapton / Polyimid:** dünn, temperaturbeständig, elektrisch
       isolierend; offene Fragen u. a. Wärmeleitfähigkeit in der
       konkreten Dicke, Klebstoffe und deren Verhalten bei Wärme,
       Hautverträglichkeit, Kanten/Scheuern, Reinigbarkeit.
     - **Aerogel-Optionen** (z. B. Aerogel-Matten/-Vliese als
       Dämmkern): sehr niedrige Wärmeleitfähigkeit als Konzeptreiz;
       offene Fragen u. a. Staub-/Faserabgabe, Verkapselung,
       Kompressionsverhalten, Dicke vs. Tragekomfort, Feuchtigkeit,
       Verfügbarkeit in kleinen Mengen, Kosten, Entsorgung.
   - Weitere offene Fragen: Schichtverbund (Kleben, Nähen, Klemmen)
     ohne Wärmebrücken durch Nähte, Schrauben oder Metallteile;
     Austauschbarkeit/Reinigung; Verhalten bei Beschädigung des
     Bandes.

## Batterie: kompakt und thermisch getrennt

- Die Batterie soll **kompakt** bleiben und **thermisch von der
  heißen Seite getrennt** sein. Lithium-Zellen und Hitze sind eine
  ungünstige Kombination: Wärme beschleunigt Alterung und kann im
  Fehlerfall gefährlich werden. Konkrete Grenzwerte werden hier
  nicht behauptet; sie wären aus Zell-Datenblatt und qualifizierter
  Prüfung zu übernehmen, nicht zu raten.
- Konzeptfragen:
  - Räumliche Trennung vs. Sandwich-Nähe: Wie viel Abstand bzw.
    welche Dämmschicht zwischen heißer Seite und Zelle?
  - Wärmewege über Kabel, Gehäuse und Befestigung (Wärmebrücken)
    mitdenken, nicht nur Luftspalt.
  - Laden nur in definiertem Zustand (nicht am Körper, nicht warm) —
    als zu klärende Regel, nicht als bereits umgesetzte Sicherung.
  - Mechanischer Schutz der Zelle (Druck, Biegung, Sturz,
    Punktlast durch Bandzug), Schutzschaltung und deren
    Fehlerfälle.
  - Temperaturüberwachung der Zelle als Konzeptfrage: Sensor,
    Schwelle, Reaktion — alles offen, nichts davon ist hier
    ausgelegt oder als ausreichend behauptet.
  - Austauschbarkeit und Entsorgung statt fest verbauter,
    unprüfbarer Zelle.

## Was gemessen werden müsste (statt angenommen)

- Temperaturverlauf an jeder Schichtgrenze über Zeit, unter
  realistischen Tragebedingungen (Druck, Bewegung, Umgebungstemperatur)
  — an einem Prüfstand/Phantom, nicht als Selbstexperiment.
- Verhalten im Fehlerfall (maximale Wärme, kein Abtransport).
- Einfluss von Kompression auf die Dämmwirkung der Zwischenschicht
  und des Bandes.
- Langzeitverhalten: Klebstoffe, Aerogel-Verkapselung, Kapton-Kanten,
  Feuchtigkeit.

Messaufbau, Grenzwerte und Bewertungsmaßstäbe sind offene Punkte im
[decision-log.md](decision-log.md) und gehören in den Rahmen von
[safety-and-risks.md](safety-and-risks.md).

## Offene Materialfragen (Sammlung)

- [ ] Heiße Seite: Quelle, Leistung, Hotspots, Fehlerfall — definiert?
- [ ] Zwischenschicht: Material, Dicke, Kompressionsverhalten?
- [ ] Band: Kapton/Polyimid vs. Aerogel-Kern vs. Kombination —
      Kriterien und Tests für die Entscheidung?
- [ ] Hautkontakt-Materialien: Verträglichkeit, Reinigung, Alterung?
- [ ] Klebstoffe/Verbindungen bei Wärme, ohne Wärmebrücken?
- [ ] Batterie: Zelltyp, Trennung, Schutz, Ladebedingungen,
      Temperaturüberwachung?
- [ ] Gehäuse: Material, Wärmewege, Dichtigkeit, Reparierbarkeit?
- [ ] Entsorgung/Recycling der Materialkombination?
