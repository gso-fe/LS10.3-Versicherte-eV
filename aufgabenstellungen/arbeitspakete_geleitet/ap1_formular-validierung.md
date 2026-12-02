# AP1 – Formular und Validierung

**Ziel:** Eingaben prüfen, bevor „Weiter" den nächsten Schritt freigibt — Fehler stehen
**am betroffenen Feld**, Eingaben bleiben erhalten (`docs/api_spezifikation.md`,
Abschnitt „Statuscodes"; /QA20/).

## Geleitete Fassung

**Vorher lesen:** [`docs/info_dom_zugriff.md`](../../docs/infodokumente/info_dom_zugriff.md) — wie
`getElementById` ein Element überhaupt findet, bevor Sie es gleich im ersten
Codeblock unten selbst benutzen. Danach
[`docs/info_ereignisverarbeitung.md`](../../docs/infodokumente/info_ereignisverarbeitung.md)
— wie ein Event-Handler funktioniert und was er bekommt (`event.preventDefault()`,
`event.target`), bevor Sie den ersten eigenen schreiben. Für das Zusammenspiel von
`novalidate`, `was-validated`, `.invalid-feedback` und `setCustomValidity()` — wird
gleich im ersten Schritt gebraucht:
[`docs/info_bootstrap_validierung.md`](../../docs/infodokumente/info_bootstrap_validierung.md).

Arbeiten Sie zuerst an **Schritt 2** (Bereitstellung) und **Schritt 3**
(Versandadresse) — beide stehen im `startgeruest/` bereits vollständig, ohne dass
AP2 oder AP3 schon fertig sein müssen. Wie Sie Schritt 3 dafür sichtbar machen, solange
`state`/`render()` aus AP2 noch nicht existieren:
[`docs/howto_schrittisolation.md`](../../docs/howto-troubleshooting/howto_schrittisolation.md).

### Schritt 1 — Senden abfangen und prüfen

Jedes `<form>` in `index.html` trägt bereits
`novalidate` (schaltet die Standard-Sprechblasen des Browsers ab, Sie steuern die
Anzeige selbst über die vorhandenen `.invalid-feedback`-Textzeilen). Das
Pflichtattribut `required` steht bisher nur bei `delivery` (Schritt 2) und beim
Vornamen-Feld in Schritt 3 — als Muster. Für Schritt 2:

```javascript
const stepTwoForm = document.getElementById("form-step-2");

stepTwoForm.addEventListener("submit", (event) => {
  event.preventDefault(); // Seite nicht neu laden
  stepTwoForm.classList.add("was-validated"); // Bootstrap: jetzt Fehler anzeigen

  if (!stepTwoForm.checkValidity()) {
    return; // mindestens ein Pflichtfeld ungültig
  }

  // Hier wird im Moment nichts von Hand geprüft: checkValidity() deckt die gesamte Prüfung
  // bereits ab (required auf der delivery-Radiogruppe). Speichern in state und
  // Weiterschalten zum nächsten Schritt folgen erst in AP2.
});
```

Übertragen Sie dasselbe Muster auf `form-step-3`.

**TODO im HTML, bevor `checkValidity()` dort etwas prüfen kann:** Nur das
Vornamen-Feld (`first-name-field`) trägt schon `required` und eine passende
`.invalid-feedback`-Meldung — als Muster. Ergänzen Sie nach demselben Muster das
`required`-Attribut **und** eine eigene, treffende deutsche Fehlermeldung für die
übrigen vier Felder (`last_name`, `street_address`, `postal_code`, `city`). Erst
danach prüft `checkValidity()` automatisch alle fünf Felder auf einmal.

### Schritt 2 — Eigene Prüfregel mit `setCustomValidity`

`required` allein erkennt keine falsch **geformten** Eingaben — dafür implementieren
Sie **`setCustomValidity`**. Beispiel Postleitzahl (fünf Ziffern):

```javascript
const postalCodeField = document.getElementById("postal-code-field");

postalCodeField.addEventListener("input", () => {
  const hatFuenfZiffern = /^\d{5}$/.test(postalCodeField.value);
  // TODO: postalCodeField.setCustomValidity() aufrufen und Fälle übergeben
});
```

Ein leerer String bei `setCustomValidity` bedeutet „gültig" — alles andere macht das
Feld ungültig, auch wenn es nicht leer ist. `form.checkValidity()` erfasst das
automatisch mit.

> **Hintergrund — Vorgriff auf AP5 (optional):** `/^\d{5}$/.test(…)` selbst hängt nur
> vom übergebenen Wert ab, nicht vom Feld — **nur** `postalCodeField.value` bindet die
> Zeile ans DOM. Deshalb lässt sich die Prüfregel später **verlustfrei** in eine
> eigene Datei `js/validierung.js` auslagern (Wert als Parameter statt direkt aus dem
> Feld gelesen) und dort ganz ohne Browser-Interaktion mit `console.assert` testen —
> mehr dazu in [AP5](ap5_automatisierte-tests.md).

> **Kontrollfrage:** Angenommen, Ihre Meldung am PLZ-Feld lautet „Bitte tragen Sie
> Ihre Postleitzahl ein.": Bei einer dreistelligen PLZ zeigt das Formular weiterhin
> genau diesen Text an, obwohl das Feld nicht leer ist. Woran liegt das — und was
> müssten Sie ändern, damit stattdessen eine eigene, treffende Meldung erscheint?

Für Schritt 1 (Dokumentauswahl) gilt dieselbe Idee, aber `required` reicht nicht —
HTML kennt keine Regel „mindestens eine Checkbox einer Gruppe angehakt". Diese Prüfung
holen Sie in [AP3](ap3_dokumentkatalog.md) nach, sobald echte Checkboxen aus dem
Katalog existieren.

## Offene Fassung

Setzen Sie die Prüfungen aus dem Pflichtenheft um (/FA10/–/FA40/, /QA20/): Kein
Schritt lässt sich mit ungültigen oder fehlenden Pflichtangaben verlassen, Meldungen
stehen am Feld, Eingaben bleiben erhalten. Nachschlagewerk: MDN —
[„Client-side form validation"](https://developer.mozilla.org/docs/Learn/Forms/Form_validation)
sowie [`docs/info_bootstrap_validierung.md`](../../docs/infodokumente/info_bootstrap_validierung.md)
zum Zusammenspiel mit den bereits vorhandenen `.invalid-feedback`-Zeilen.

## Erwartetes Ergebnis (unabhängig von der Fassung)

Schritt 2 und Schritt 3 lassen sich nicht mit leeren oder falsch geformten
Pflichtfeldern verlassen; Fehlermeldungen erscheinen am betroffenen Feld, vorhandene
Eingaben bleiben erhalten. Konkret, Feld für Feld:

| Schritt | Feld(er)                                            | Pflicht?                                                                                                                      | zusätzliche Formatregel?                                                                                                                             |
| ------- | --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2       | `delivery` (Radiogruppe)                            | ja — `required` reicht (gilt für die ganze Radiogruppe)                                                                       | keine                                                                                                                                                  |
| 2       | `membership`                                        | **nein** — hat bereits einen Default („kein Mitglied")                                                                        | —                                                                                                                                                       |
| 3       | `first_name`, `last_name`, `street_address`, `city` | ja — `required` reicht                                                                                                        | keine; die Schnittstelle verlangt hier nur „nicht leer"                                                                                                |
| 3       | `postal_code`                                       | ja                                                                                                                             | ja, **5 Ziffern** (`setCustomValidity`) — strenger als die Schnittstelle (die auch hier nur „nicht leer" prüft), aber sinnvoll für eine deutsche PLZ |
| 1       | mindestens eine Dokument-Checkbox                   | ja, aber **nicht** über `required` abbildbar — eigene Zählung statt `checkValidity()` (AP3, sobald die Checkboxen existieren) | —                                                                                                                                                       |

Mindestens eine Validierung mit Event-Handler wurde von **jeder Person** im Team
selbst als Driver geschrieben (Individualregel, oben).
