# LS10.3 – Kundenauftrag: Bestellprozess für Informationsmaterial (vdv.NRW)

## Ausgangssituation

vdv.NRW, eine regionale Verbraucherschutzorganisation, stellt auf ihrer Website
unter „Service" Broschüren, Antragsformulare, Hinweis- und Merkblätter als PDF
bereit. Anfordern lässt sich dieses Material bisher nur über ein Kontaktformular:
Die Geschäftsstelle stellt die gewünschten Dokumente händisch zusammen und
verschickt sie per Post oder E-Mail. Unvollständige Angaben führen zu
Rückfragen, die Nachfrage steigt, und seit der DSGVO sind zusätzlich Hinweise
zur Einwilligung nötig. Der neue, digitale Bestellprozess soll diesen Aufwand
deutlich senken.

## Mail der Kundin

> **Von:** Anita Brock (vdv.NRW) · **An:** OHMega-IT
> **Betreff:** Neuer Bestellprozess — kurze Rückmeldung
>
> Liebes OHMega-IT-Team,
>
> vielen Dank für die bisherige Abstimmung. Uns ist vor allem die
> **Benutzerfreundlichkeit** wichtig — unsere Mitglieder und Interessierten sind
> nicht alle technikaffin. Als Vorbild für das Formular hatten wir an ein
> **Stepper-Formular** gedacht, wie man es von Bestellprozessen kennt: wenige,
> klar abgegrenzte Schritte, immer sichtbar, in welchem Schritt man sich
> befindet.
>
> Die Wirtschaftlichkeitsbetrachtung brauchen wir **nicht als Präsentation** —
> es reicht, wenn Rechenweg und Ergebnis nachvollziehbar in Ihrer Dokumentation
> stehen.
>
> Viele Grüße
> Anita Brock

---

## Ihre Aufträge

### A1 – Wirtschaftlichkeit des Prozesses beurteilen

Bearbeiten Sie die drei Arbeitsaufträge in [`zahlenblatt.md`](zahlenblatt.md):
Ist- und Soll-Prozess anhand der **vorgegebenen** Aktivitätsdiagramme
(`modelle/aktivitaet/`) vergleichen, Investition und Wirtschaftlichkeit
berechnen, Amortisationsdauer bewerten.

**Erwartetes Ergebnis:** Rechenweg, Ergebnis und Bewertung stehen nachvollziehbar
in Ihrer Dokumentation (keine Präsentation, siehe Mail der Kundin).

### A2 – Den Bestellprozess umsetzen

Setzen Sie [`pflichtenheft.md`](pflichtenheft.md) auf dem fertigen HTML/CSS in
`startgeruest/` um — Ablauf nach `modelle/zustand/`, Oberfläche nach
`modelle/wireframes/`. Die Arbeitspakete dazu: [`arbeitspakete.md`](arbeitspakete_geleitet/arbeitspakete.md).

**Erwartetes Ergebnis:** lauffähiger Prototyp, der mindestens den Grundausbau aus
`pflichtenheft.md` §7 erfüllt (/FA10/–/FA40/, /FA60/, /FA70/). Erweiterungen:
siehe unten.

### A3 – Datenschutz klären und umsetzen

Beantworten Sie die Leitfrage „Zustimmung
notwendig?": Kenntnisnahme oder Einwilligung vor dem Absenden? Machen Sie Ihre
Entscheidung im Code sichtbar (Checkbox/Guard, im Network-Tab am Request-Body
prüfbar). Der Hinweis „Rechtliche Prüfung durch Anwalt vorgesehen" bleibt — Sie
liefern einen **Vorschlag**, keine Rechtsberatung.

**Erwartetes Ergebnis:** kurze Hinweisliste für das Kundengespräch + sichtbare
Umsetzung im Code.

### A4 – Testen und abnehmen

Füllen Sie die Testfalltabelle in [`testfaelle.md`](testfaelle.md) (mindestens
fünf Fälle, darunter ein Fehler- und ein Randfall), führen Sie die Fälle tatsächlich
aus und dokumentieren Sie, was Sie daraufhin geändert haben.

**Erwartetes Ergebnis:** ausgefüllte Testfalltabelle, Befund-Tabelle.

---

## Erweiterungen (freiwillig, werden positiv angerechnet)

- **E1** — Mitglied/Post vollständig umsetzen (/FA50/): Anschrift aus
  `GET /members/{member_id}` anzeigen.
- **E2** — Freiwillige Zusatzfragen (/FA90/) mit eigener, von der
  Datenschutzerklärung getrennter Einwilligung.
- **E3** — Mitglieder aktualisieren die angezeigte Anschrift (/FA80/).
- **E4** — Zurück-Schritt zwischen den Formularschritten, ohne bereits
  eingegebene Daten zu verlieren.

---

## Dokumentation (Abgabe als PDF)

Gliederung und Umfang: [`docs/dokumentationsvorlage.md`](../docs/dokumentationsvorlage.md).

> **Sie erstellen keine eigenen Diagramme und keine eigenen Wireframes.**
> Aktivitätsdiagramme, Zustandsdiagramm und Wireframes liegen in `modelle/` vor und
> sind Ihre **Arbeitsgrundlage**.

## Voraussetzungen

Lokaler Webserver für das Frontend statt `file://` — siehe
[`docs/howto_setup.md`](../docs/howto-troubleshooting/howto_setup.md). Lokaler Backend-Server (FastAPI)
— siehe [`docs/howto_backend.md`](../docs/howto-troubleshooting/howto_backend.md).

## Anlage: Bereitgestellte Dateien

| Datei                                                                | Inhalt                                                                 |
| -------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| `aufgabenstellungen/pflichtenheft.md`                                | Anforderungen (MUSS / KANN / Abgrenzung)                               |
| `aufgabenstellungen/zahlenblatt.md` + `zahlenblatt_investition.xlsx` | Mengen, Zeiten und Sätze für die Wirtschaftlichkeit                    |
| `aufgabenstellungen/arbeitspakete_geleitet/arbeitspakete.md`         | AP1–AP4, je geleitet oder offen                                        |
| `aufgabenstellungen/testfaelle.md`                                   | Vorlage für Testfälle                                                  |
| `modelle/`                                                           | Aktivitätsdiagramm Ist/Soll · Zustandsdiagramm · Wireframes            |
| `startgeruest/`                                                      | fertiges HTML/CSS ohne JavaScript                                      |
| `server/main.py` + `requirements.txt`                                | lokaler Backend-Server (Setup: `howto_backend.md`)                     |
| `docs/api_spezifikation.md`                                          | Endpunkte, Feldnamen, Statuscodes der REST-API                         |
