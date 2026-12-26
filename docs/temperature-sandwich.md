# Temperatur-Sandwich (Konzept)

Status: Konzeptbeschreibung, keine geprüfte Konstruktion, keine
Materialfreigabe, keine Temperaturangaben als Ziel- oder Grenzwerte.
Alle quantitativen Fragen (Temperaturen, Dicken, Zeiten, Leistungen)
sind offen und müssten gemessen bzw. qualifiziert festgelegt werden —
sie werden hier nicht erfunden.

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
