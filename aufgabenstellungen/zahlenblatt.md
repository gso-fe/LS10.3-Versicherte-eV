# LS10.3 – Zahlenblatt: Prozesskosten vdv.NRW

> **Arbeitsauftrag:** Dieses Blatt enthält drei Arbeitsaufträge zur
> Wirtschaftlichkeitsanalyse des digitalisierten Bestellprozesses, jeweils mit
> Material zum Nachschlagen direkt darunter. Die Zahlen darin sind plausible
> Schätzungen der Geschäftsstelle, **keine belegten Messwerte**. Pflichtaufgabe,
> aber **unbenotet** — wie Reflexion und KI-Offenlegung.

## Arbeitsauftrag 1 – Ist- und Soll-Prozess vergleichen

Öffnen Sie die Aktivitätsdiagramme Ist und Soll (`modelle/aktivitaet/`) und
vergleichen Sie die Stelle, an der sich die Wege trennen (Post/E-Mail im Ist,
Download/Post im Soll):

1. Wer trifft dort die Entscheidung — die Geschäftsstelle oder die
   Bestellerin/der Besteller?
2. Liegt diese Entscheidung **vor** oder **nach** den Aktivitäten, die die
   Geschäftsstelle bis dahin schon erledigt hat?
3. Welche Aktivitäten entfallen **je nach gewähltem Weg** — im Ist, im Soll?

Prüfen Sie Ihre Antwort anschließend an der Tabelle „Mengengerüst und Kosten"
weiter unten: Woran erkennen Sie dort, welche Aktivitäten entfallen?

## Annahmen (zum Nachschlagen)

Die Zahlen sind Schätzwerte der Geschäftsstelle, **gerundet** und als **Vollkosten**
angesetzt (Personalkosten inklusive Lohnnebenkosten: **32 €/h**). Sie stehen auch als
Notizen in den Aktivitätsdiagrammen Ist/Soll (`modelle/aktivitaet/`) — plausibel
gesetzt und nachgerechnet, **nicht durch eine reale Erhebung belegt**.

> **Wiederholung — Lohnnebenkosten:** Der Vollkostensatz von 32 €/h liegt über dem
> reinen Stundenlohn, weil der Arbeitgeber zusätzlich Sozialversicherung,
> Unfallversicherung, Entgeltfortzahlung und Urlaubsentgelt trägt — in der Praxis
> grob **25–30 % zusätzlich zum Bruttolohn**.

- **500 Anfragen/Bestellungen pro Jahr** (rund **zwei pro Arbeitstag**), analog wie
  digital — die Digitalisierung ändert die Nachfrage nicht, nur die Bearbeitung.
- **Digital teilt sich auf: 70 % Download (350), 30 % Postversand (150).**
- **Analog gehen 200 der 500 Anfragen postalisch heraus**, die übrigen 300 per
  E-Mail-Anhang.

> **Eigene Annahme — warum 70 % statt 60 %?** Der Anteil „kein Postversand" steigt von
> **60 %** im Ist (E-Mail) auf **70 %** im Soll (Download). Das ist eine
> **zusätzliche, nicht belegte Annahme**: Für die E-Mail-Zustellung braucht die
> Geschäftsstelle weiterhin eine E-Mail-Adresse, also **personenbezogene Daten**.
> Der Download kommt dagegen ganz ohne **Personendaten** aus — **Datenminimierung**
> im besten Sinn. Download verlangt damit als einzige Option überhaupt keine
> Angaben — das macht ihn gegenüber E-Mail noch attraktiver, als E-Mail es
> gegenüber Post bereits war. Prüfen Sie beim Dokumentieren, ob Sie diese Annahme
> teilen oder anders begründen würden.

## Mengengerüst und Kosten (zum Nachschlagen)

| Größe                                   | analog (Ist)                                 | digital (Soll)                                                                  | zugehörige Aktivität (Ist/Soll)                                                                                                                                                                                                                                                       |
| --------------------------------------- | -------------------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Anfragen/Bestellungen pro Jahr          | 500                                          | 500 (davon 350 Download, 150 Post)                                              | Ist: „Kontaktformular ausfüllen und absenden" → „Anfrage sichten" · Soll: „Bestellung absenden" → „Bestellung entgegennehmen und bestätigen"                                                                                                                                          |
| Bearbeitung je Anfrage (Personalzeit)   | 15 min à 32 €/h × 500 | Download: 0 € (automatisiert) · Post: 3 min à 32 €/h × 150 | Ist: „Anfrage sichten", „Rückfrage per Mail stellen", „Rückfrage beantworten", „Dokumente zusammenstellen", „Dokumente per Mail senden" (zusammengerechnet, siehe Notiz im Diagramm) · Soll: „Downloadlinks bereitstellen" (0 min) bzw. „Dokumente kommissionieren" (3 min, nur Post) |
| Druck und Porto (4,10 € je Postsendung) | 200 Postsendungen × 4,10 €       | 150 Postsendungen × 4,10 €                                          | Ist/Soll: „Drucken, kuvertieren und frankieren"                                                                                                                                                                                                                                       |
| Betrieb (Hosting, Wartung)              | —                                            | **800 €**                                                                       | Soll: „Bestellung entgegennehmen und bestätigen" (laufender Betrieb der Anwendung, siehe Notiz im Diagramm)                                                                                                                                                                           |
| **Summe pro Jahr**                      |                                               |                                                                                  |                                                                                                                                                                                                                                                                                       |

## Arbeitsauftrag 2 – Investition und Wirtschaftlichkeit berechnen

Die Investition „Entwicklung, Test und Einführung des digitalen Bestellprozesses
(OHMega-IT)" entsteht aus Arbeitspaketen für **Backend** und **Frontend** — so, wie
OHMega-IT sie auch abgerechnet hätte. Die Backend-Pakete sind bereits abgerechnet (der
Server ist fertig und getestet); bei den Frontend-Paketen fehlt noch der Aufwand für
**Test** (Ihre Testfälle, `testfaelle.md`).

**Schritt 1:** Öffnen Sie [`zahlenblatt_investition.xlsx`](zahlenblatt_investition.xlsx),
Blatt „Investition" — Satz **75 €/h**, der externe Abrechnungssatz von OHMega-IT
(nicht zu verwechseln mit den 32 €/h Vollkosten der Geschäftsstelle oben). Der
Aufwand (Std.) für Backend und AP1–AP4 ist bereits eingetragen; ergänzen Sie die
gelbe Zelle „Test" im Frontend-Block nach demselben Muster wie beim gegebenen
Backend-Paket „Test". Tragen Sie außerdem in jeder gelben Zelle der Spalte
„Kosten (€)" selbst eine Formel ein, die den jeweiligen Aufwand mit dem
Stundensatz verrechnet.

**Schritt 2:** Wechseln Sie zum Blatt „Wirtschaftlichkeit" — es ist **nicht**
bereits ausgefüllt. Tragen Sie die entsprechenden Werte aus den „Annahmen" oben in
die gelben Zellen ein, und ergänzen Sie die zwei offenen Formeln (Mengengerüst,
„Druck und Porto"). Berechnen Sie damit:

1. Die **jährliche Ersparnis** durch die Digitalisierung.
2. Die **Amortisationsdauer** der Investition in Monaten.

Rechenweg und Ergebnis gehören in Ihre Dokumentation.

## Arbeitsauftrag 3 – Amortisationsdauer bewerten

Recherchieren Sie, welche Amortisationsdauer bei vergleichbaren Projekten üblich
ist (z. B. IT- und Digitalisierungsprojekte bei kleineren Organisationen), und
vergleichen Sie damit Ihre in Arbeitsauftrag 2 berechnete Amortisationsdauer.
Formulieren Sie daraus eine begründete Gesamtbewertung: Ist die Investition aus
Sicht von vdv.NRW trotzdem sinnvoll? Berücksichtigen Sie dabei:

1. Wie weit liegt Ihre Amortisationsdauer von den recherchierten Vergleichswerten
   entfernt — und wie stark fällt das ins Gewicht? Geben Sie Ihre Quelle(n) an.
2. Welche der nicht monetären Wirkungen (weiter unten) wiegen für Sie am
   schwersten, welche am wenigsten? Legen Sie selbst eine Reihenfolge fest und
   begründen Sie sie.
3. Fällt Ihnen eine weitere nicht monetäre Wirkung ein, die unten fehlt?

Ihre Bewertung samt Begründung und Quellenangabe gehört in Ihre Dokumentation.

## Nicht monetäre Wirkungen (zum Nachschlagen)

Nicht monetäre Aspekte einer Wirtschaftlichkeitsbetrachtung werden in der Regel nur benannt, **nicht bepreist**. Die Reihenfolge hier ist **zufällig** — das Gewichten und Ordnen wäre Ihre Aufgabe (Teil von Arbeitsauftrag 3), nicht hier schon vorgegeben:

- **Keine Rückfragen mehr bei unvollständigen Angaben.** Der Ist-Prozess braucht einen
  eigenen Zweig „Rückfrage per Mail stellen" / „Rückfrage beantworten", weil das
  Kontaktformular nichts prüft. Im Soll-Prozess gibt es diesen Zweig nicht — die
  Validierung im Formular verhindert unvollständige Bestellungen von vornherein.
- **Weniger Datenschutzrisiko beim Download-Pfad** — siehe die Annahme oben zum
  70-%-Anteil.
- **Entlastung der Geschäftsstelle** bei den 350 Download-Bestellungen pro Jahr —
  dort entfällt die gesamte manuelle Bearbeitung.
