# Infodokument: Bootstrap-Validierung — Formulare prüfen und Fehler anzeigen

> **Ziel:** verstehen, warum ein Formular in `startgeruest/` nach einem Fehlversuch
> rot wird und `.invalid-feedback` erscheint — und wie `setCustomValidity()` aus
> AP1 in genau dieses Verhalten einspeist.

## 1. Zwei getrennte Dinge, die zusammenspielen

- **Die Prüfung** kommt vom Browser selbst: der **Constraint Validation API**
  (`required`, `checkValidity()`, `setCustomValidity()` — HTML-Standard, kein
  Bootstrap).
- **Die Anzeige** kommt von Bootstraps CSS: Klassen und Selektoren, die auf das
  **Ergebnis** dieser Prüfung reagieren.

Bootstrap validiert also nichts selbst — es macht nur sichtbar, was der Browser
bereits weiß. Das betrifft ausschließlich CSS-Klassen; die JS-Komponenten von
Bootstrap (z. B. `new bootstrap.Modal(…)`) bleiben davon unberührt und weiterhin
🟡 der JS-Ampel. Validierung ist 🟢.

## 2. `novalidate` schaltet nur die Browser-Sprechblasen ab

Jedes `<form>` in `index.html` trägt `novalidate`. Das deaktiviert **ausschließlich**
die eingebauten Sprechblasen des Browsers beim Absenden — `required`,
`checkValidity()` und `setCustomValidity()` funktionieren unverändert weiter. Ohne
`novalidate` würden Browser und eigene Anzeige gleichzeitig auftauchen.

## 3. `.was-validated` macht die Fehler sichtbar

`.invalid-feedback` ist standardmäßig **unsichtbar** (`display: none`). Bootstrap
blendet es erst ein, wenn **beide** Bedingungen zutreffen:

1. Ein Vorfahre trägt die Klasse **`.was-validated`**.
2. Das zugehörige Feld ist gerade **ungültig** (`:invalid`).

```javascript
stepTwoForm.classList.add("was-validated");   // AP1 — schaltet die Anzeige scharf
```

**Wichtig fürs Markup:** `.invalid-feedback` wirkt nur auf das direkt
**vorangehende Geschwisterelement** (CSS-Selektor `~`). In `index.html` steht es
deshalb unmittelbar nach dem `<input>`, nicht in einem Wrapper darum herum —
verschieben Sie die Zeile, verschwindet die Meldung, ohne dass JavaScript daran
schuld ist.

## 4. `setCustomValidity()` speist in dieselbe Prüfung ein

`:invalid` kennt keinen Unterschied zwischen „leer trotz `required`" und „falsch
geformt trotz `setCustomValidity()`" — beides macht das Feld **ungültig**, und
`.was-validated` zeigt in beiden Fällen dieselbe `.invalid-feedback`-Zeile an. Das
ist der Grund für die AP1-Kontrollfrage: Ein leerer String bei `setCustomValidity`
heißt „gültig"; jeder andere String macht das Feld ungültig — **unabhängig davon,
ob es leer ist** — und die Meldung bleibt der im HTML hinterlegte Text, bis Sie ihn
gezielt austauschen (z. B. über `textContent` auf dem `.invalid-feedback`-Element).

## 5. Wenn nichts geht

| Symptom | Wahrscheinliche Ursache |
|---|---|
| Nach „Weiter" bleibt alles grau, keine Meldung erscheint | `classList.add("was-validated")` fehlt im `submit`-Handler |
| Meldung erscheint nicht, obwohl `.was-validated` gesetzt ist | `.invalid-feedback` ist nicht das direkte Geschwisterelement des Feldes (z. B. durch einen zusätzlichen `<div>` getrennt) |
| Feld bleibt rot, obwohl die Eingabe jetzt passt | `setCustomValidity()` wurde nicht erneut mit `""` aufgerufen — eine alte, nicht zurückgesetzte Meldung hält das Feld ungültig |
| Browser-Sprechblase erscheint trotzdem | `novalidate` fehlt am `<form>` oder wurde entfernt |
| Meldung zeigt immer den Standardtext, nie die eigene | `setCustomValidity()` setzt zwar das Feld ungültig, ändert aber **nicht** den Text in `.invalid-feedback` — der Text im `<div>` ist fest im HTML und muss bei Bedarf separat per `textContent` geändert werden |

## Zum Weiterlesen

Wie `document.getElementById(...)` das Feld überhaupt findet, auf dem hier
`classList.add(...)`/`setCustomValidity()` aufgerufen wird:
[`info_dom_zugriff.md`](info_dom_zugriff.md). In welchem
Event-Handler diese Zeilen stehen und was `event.preventDefault()` dabei
leistet: [`info_ereignisverarbeitung.md`](info_ereignisverarbeitung.md).
`was-validated` ist nur ein Beispiel für eine Klasse, die zur Laufzeit von
JavaScript gesetzt wird. Das allgemeine Muster dahinter (State-Objekt, `render()`,
`classList`/`dataset`) steht in
[`info_state_rendering.md`](info_state_rendering.md).
