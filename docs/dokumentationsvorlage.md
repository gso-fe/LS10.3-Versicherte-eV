# Dokumentationsvorlage — Bestellprozess vdv.NRW

**Abgabe:** PDF, ca. 4–6 Seiten ohne Anlagen · **Team/ Einzelperson:** (Namen eintragen) ·
**Datum:** (Abgabedatum eintragen)

## 1. Ausgangslage und Ziel

Ausgangssituation und Ziel des Bestellprozesses in eigenen Worten, kurz.

## 2. Wirtschaftlichkeit

Rechenweg und Ergebnis aus `zahlenblatt.md`: Ersparnis pro Jahr, Amortisationsdauer,
Ihre Bewertung aus Arbeitsauftrag 3 (Branchenvergleich, nicht monetäre Wirkungen).

## 3. Umsetzung

### 3A. Anfrage-Antwort-Protokoll *(nur bei Einzelarbeit auf dem geleiteten Weg)*

- Aufbau des State-Objekts
- Zustände der Oberfläche (Ergänzung des Zustandsdiagramms)
- Einbindung von GET und POST

Je eine Zeile für `GET /documents/` und `POST /subscribers/`, aus dem
Network-Tab abgeschrieben.

| Methode | URL | Request-Body (Auszug) | Statuscode | Response-Body (Auszug) |
|---|---|---|---|---|
| GET | `/documents/` | — | … | … |
| POST | `/subscribers/` | … | … | … |

### 3B. Umsetzung *(offene Variante)*

- (eigenständig unter Berücksichtigung der Vorgaben)
- kommentierte, erläuterte Codeauszüge in Doku 
- Link auf Code-Repository


## 4. Datenschutz

Hinweisliste fürs Kundengespräch: Rechtsgrundlage, welche Daten wofür erhoben
werden, was **nicht** erhoben wird, Antwort auf die Leitfrage „Zustimmung
notwendig?".

## 5. Test und Abnahme

Testfalltabelle aus `testfaelle.md` und was daraufhin geändert wurde.

## 6. Rückblick

### 6A. Lernprozess *(nur bei Einzelarbeit auf dem geleiteten Weg)*

Statt der Beobachtung in der Gruppe: Welche
TODO-Lücke war am schwierigsten, und warum? Was hat beim Verstehen geholfen (ein
Howto, eine Musterzeile im Code, Ausprobieren über die Konsole)? Konkret an
mindestens einer Stelle im eigenen Code festmachen, nicht allgemein halten.

### 6B. Entscheidungen und Begründungen *(offene Variante)*

Zwei bis drei Stellen, an denen Sie sich zwischen Alternativen entschieden haben —
mit Begründung. 


## 7. Reflexion und KI-Offenlegung *(unbenotet, aber Pflicht)*

Wo KI genutzt wurde, wofür, was davon geprüft wurde; was Sie ohne KI geschrieben
haben.

## 8. Ausblick

Was für einen produktiven Einsatz noch fehlt (z. B. Backend-Validierung, Anmeldung,
Barrierefreiheit, Betrieb).
