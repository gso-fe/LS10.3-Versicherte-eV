# LS10.3 – Pflichtenheft: Bestellprozess für Informationsmaterial (vdv.NRW)

## 1. Zielbestimmung

vdv.NRW ersetzt das bisherige Kontaktformular durch einen mehrschrittigen,
digitalen Bestellprozess für Informationsmaterial. Mitglieder und Interessierte
wählen Dokumente aus einem Katalog, entscheiden sich für Sofort-Download oder
Postversand und schließen die Bestellung selbst ab — ohne Rückfragen durch die
Geschäftsstelle. Der Prozess ist DSGVO-konform, insbesondere durch
Datenminimierung beim Download. Ziel ist eine nachweisbar geringere
Prozesskostenbelastung der Geschäftsstelle (siehe [`zahlenblatt.md`](zahlenblatt.md)).

## 2. Funktionale Anforderungen (MUSS)

Jede Anforderung entspricht einem Use Case oder einer Erweiterung im SOLL-Konzept:

- **/FA10/** Dokumente auswählen — Katalog laden (`GET /documents/`), mehrere
  Dokumente auswählbar.
- **/FA20/** Bereitstellungsart auswählen — Download **oder** Postversand.
- **/FA30/** Datenschutzerklärung lesen & zustimmen — fester Bestandteil jeder
  Bestellung (**include**). Form und Rechtsgrundlage sind Teil Ihres Auftrags,
  hier **nicht** vorgegeben (Leitfrage: „Zustimmung notwendig?").
- **/FA40/** Versandinformationen eingeben (Postversand, Nicht-Mitglied, **EP1**)
  — Interessierte geben ihre Anschrift ein.
- **/FA50/** Versandinformationen prüfen & übernehmen (Postversand, Mitglied,
  **EP2**) — Anschrift aus `GET /members/{member_id}` anzeigen. Der eingeloggte
  Zustand wird **simuliert** (feste Mitgliedsnummer in der URL) — keine
  Anmeldung, keine Cookie-Auswertung.
- **/FA60/** Bestellung absenden (`POST /subscribers/`) — Bestätigung mit
  Bestellnummer anzeigen.
- **/FA70/** Download-Pfad — Downloadlinks bereitstellen, **ohne** Name oder
  Anschrift zu verlangen (Datenminimierung).

## 3. Kann-Anforderungen

Geht über das gezeichnete SOLL-Konzept hinaus — nicht als eigener Use Case
enthalten:

- **/FA80/** Mitglieder aktualisieren die angezeigte Anschrift.
- **/FA90/** Freiwillige Zusatzfragen: „Wie alt sind Sie?" (`birthdate`), „Wie
  sind Sie auf uns aufmerksam geworden?" (`noticed`) — **nur** mit eigener, von
  der Datenschutzerklärung getrennter Einwilligung.

## 4. Abgrenzung

- Keine eigene Benutzerverwaltung — die Mitgliederplattform wird nur über
  `GET /members/{member_id}` gelesen.
- Keine Registrierung von Interessierten.
- Kein Backend: Die REST-API ist vorhanden und wird genutzt, nicht programmiert.
- Keine Anmeldung, keine Cookie-Auswertung.

## 5. Qualitäts- / nichtfunktionale Anforderungen

- **/QA10/ Datenschutz:** DSGVO-konforme Umsetzung, insbesondere Rechtmäßigkeit
  und Transparenz; rechtliche Prüfung durch eine Anwältin/einen Anwalt ist
  vorgesehen. Die Form der Zustimmung (Kenntnisnahme oder Einwilligung?) ist
  Teil Ihres Auftrags.
- **/QA20/ Datensicherheit:** Eingaben bei jedem Schritt prüfen; Übertragung
  läuft verschlüsselt (HTTPS wird benannt, nicht gebaut).
- **/QA30/ Usability:** Steuerbarkeit, Selbstbeschreibungsfähigkeit,
  **Robustheit gegen Benutzungsfehler** (DIN EN ISO 9241-110:2020).

## 6. Daten- und Schnittstellenanforderungen

- **/DA10/** Endpunkte, Feldnamen und Statuscodes exakt nach
  [`api_spezifikation.md`](../docs/api_spezifikation.md). Beachten Sie: Die API
  nennt den Postversand `"mail"`, nicht `"post"` (Feld `delivery`).

## 7. Ausbaustufen

| Stufe       | Umfang                                                      |
| ----------- | ----------------------------------------------------------- |
| Grundausbau | /FA10/–/FA40/, /FA60/, /FA70/ — Download + Interessent/Post |
| Erweiterung | /FA50/ (Mitglied/Post) + /FA90/ (freiwillige Zusatzfragen)  |
| Experten    | /FA80/ (Adresse aktualisieren) + vertiefte /QA10/–/QA30/    |

## 8. Abnahme (verhaltensbasiert)

Prüfhandlungen und Protokoll: [`testfaelle.md`](testfaelle.md).
