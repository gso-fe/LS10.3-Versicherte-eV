# Startgerüst — HTML und CSS

> Statische Oberfläche passend zu `modelle/wireframes/`: Stepper-Formular (vier
> Schritte), Dokumentauswahl, Bereitstellungsart, Adressfelder, Prüfen/Absenden,
> Bestätigung — **ohne JavaScript**. Jeder Bereich trägt `class="app-panel"` und
> `data-panel="…"`; genau einer ist sichtbar, alle anderen tragen `d-none` — Ihr
> JavaScript steuert das Umschalten anhand Ihres State-Objekts.

Hier arbeiten Sie. HTML und CSS liegen fertig vor; Ihre Aufgabe ist das **JavaScript**.

```
startgeruest/
  index.html      Stepper, alle Zustände als .app-panel (nur einer sichtbar)
  css/            eigenes CSS, sparsam — nur die Schrittanzeige (Bootstrap deckt den Rest ab)
  js/             hier entsteht Ihr Code
  vendor/         Bootstrap 5.3.8 (vendored)
```

**Zum Ausprobieren brauchen Sie einen lokalen Webserver** — siehe
[`../docs/howto_setup.md`](../docs/howto-troubleshooting/howto_setup.md).

> **Hinweis:** Die **Feldnamen** im HTML entsprechen `docs/api_spezifikation.md` und
> dem Pflichtenheft. Die Datenschutz-Fläche ist **neutral** — sie trägt keine
> Beschriftung, die die Leitfrage vorwegnimmt.

**Feldnamen = `name`-Attribute.** Jedes Eingabefeld trägt als `name` genau den
API-Feldnamen (`document_ids`, `delivery`, `member_id`, `first_name`, `last_name`,
`street_address`, `postal_code`, `city`) — `new FormData(form)` liefert damit
direkt die Schlüssel, die `POST /subscribers/` erwartet.

**Mitgliedschaft (Schritt 2):** Die beiden Radios „Ich bin Mitglied" / „Ich bin
kein Mitglied" bilden die Wireframe-Vorgabe ab. Der tatsächliche Mitgliedsstatus
ist über die URL simuliert (`?mitglied=<Nummer>`, Pflichtenheft `/FA50/`) — ob die
Radios frei wählbar bleiben oder durch die
URL-Simulation vorbelegt und gesperrt werden, entscheiden Sie bei der Umsetzung.
