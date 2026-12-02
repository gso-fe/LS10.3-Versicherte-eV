# AP5 – Automatisierte Tests (optional, Experten)

**Ziel:** eine reine Funktion ohne DOM-Zugriff aus Ihrem Code herauslösen und mit
`console.assert` auf einer eigenen Testseite prüfen — **ohne** npm. Kein Ersatz für
die Testfalltabelle (`testfaelle.md`), sondern eine Ergänzung auf Funktionsebene.

## Geleitete Fassung

### Schritt 1 — Prüfregel in eine reine Funktion auslösen

In [AP1](ap1_formular-validierung.md) steckte die Prüfregel für die Postleitzahl
direkt im Event-Handler:

```javascript
const hatFuenfZiffern = /^\d{5}$/.test(postalCodeField.value);
```

Lösen Sie diese eine Zeile in eine eigene **reine** Funktion heraus — kein
`document`, kein DOM-Zugriff, nur Eingabewert und Rückgabewert:

```javascript
function istGueltigePLZ(wert) {
  return /^\d{5}$/.test(wert);
}
```

Der Event-Handler aus AP1 ruft die Funktion jetzt nur noch auf:

```javascript
postalCodeField.addEventListener("input", () => {
  if (istGueltigePLZ(postalCodeField.value)) {
    postalCodeField.setCustomValidity(""); // gültig
  } else {
    postalCodeField.setCustomValidity("ungültig");
  }
});
```

### Schritt 2 — Reine Funktionen in eine eigene Datei auslagern

Legen Sie `js/validierung.js` an und verschieben Sie `istGueltigePLZ` dorthin —
diese Datei darf **nichts** aus dem DOM lesen. `index.html` bindet `app.js` bereits
ein; ergänzen Sie **genau eine neue Zeile direkt darüber** (nicht die bestehende
`app.js`-Zeile noch einmal mit einfügen — dieselbe Datei zweimal per `<script src>`
einzubinden, wirft einen Fehler: „Identifier … has already been declared"):

```html
<script src="js/validierung.js"></script>
```

### Schritt 3 — Testseite anlegen

Neue Datei `js/testseite.html` — **ohne** Bootstrap, **ohne** `app.js`, nur die
reine Funktion und Ihre Prüfungen:

```html
<!doctype html>
<html lang="de">
  <head>
    <meta charset="utf-8" />
    <title>Tests</title>
  </head>
  <body>
    <p>
      Ergebnisse stehen in der Konsole (F12) — diese Seite selbst bleibt leer.
    </p>
    <script src="validierung.js"></script>
    <script>
      console.assert(
        istGueltigePLZ("51105") === true,
        "gültige PLZ sollte true liefern",
      );
      console.assert(
        istGueltigePLZ("123") === false,
        "zu kurze PLZ sollte false liefern",
      );
      console.assert(
        istGueltigePLZ("abcde") === false,
        "Buchstaben sollten false liefern",
      );
    </script>
  </body>
</html>
```

Öffnen Sie `js/testseite.html` über denselben lokalen Webserver (nicht per
Doppelklick) und prüfen Sie die Konsole: Kein Eintrag bedeutet, alle Prüfungen sind
bestanden — `console.assert` meldet sich **nur**, wenn eine Bedingung fehlschlägt.
Testen Sie das einmal gezielt: Vertauschen Sie kurz ein `true` und `false` in einer
der drei Zeilen, laden Sie neu und sehen Sie sich die Fehlermeldung in der Konsole
an — danach die Zeile wieder zurücksetzen.

> **Kontrollfrage:** Warum lässt sich `erstelleBestellung()` aus
> [AP4](ap4_bestellung.md) nicht ebenso einfach testen wie `istGueltigePLZ()`, ohne
> sie vorher zu verändern?

## Erwartetes Ergebnis (unabhängig von der Fassung)

Mindestens eine reine Funktion in `js/validierung.js`
ausgelagert und in `app.js` weiterverwendet; `js/testseite.html` mit mindestens
drei bestehenden `console.assert`-Prüfungen. Einmal im Verlauf wurde eine Prüfung
absichtlich zum Fehlschlagen gebracht, um die Fehlermeldung in der Konsole
gesehen zu haben. Beide Dateien laufen ohne Build-Schritt im Browser.
