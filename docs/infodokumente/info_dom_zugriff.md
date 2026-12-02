# Infodokument: DOM-Zugriff — Elemente finden, erzeugen und sicher befüllen

> **Ziel:** verstehen, wie `document.getElementById(...)` überhaupt ein Element
> findet, bevor Sie in AP1 den ersten eigenen Zugriff schreiben — und wie Sie
> später (AP2, AP3) neue Elemente aus Daten erzeugen, ohne vorhandenen Inhalt
> versehentlich zu überschreiben oder fremde Daten als HTML ausführen zu lassen.

## 1. Was JavaScript vom HTML überhaupt sieht

Der Browser baut aus `index.html` beim Laden eine **lebende** Abbildung der Seite
im Speicher — das **DOM** (Document Object Model). „Lebend" heißt: Ändert
JavaScript diese Abbildung, ändert sich sofort auch das, was zu sehen ist, ganz
ohne dass die Seite neu geladen wird. `document` ist der Einstiegspunkt in diese
Abbildung — alles, was in diesem Infodokument folgt, geht von `document` aus.

## 2. Ein Element finden

| Werkzeug | Liefert | Wann |
|---|---|---|
| `document.getElementById("x")` | genau **ein** Element oder `null` | Standardfall für die meisten Hooks in `startgeruest/` — jede `id` ist pro Seite eindeutig (siehe [`referenz_selektoren-startgeruest.md`](../hilfestellungen/referenz_selektoren-startgeruest.md)) |
| `document.querySelector("...")` | das **erste** passende Element oder `null` | beliebiger CSS-Selektor, auch ohne `id` — z. B. `.app-panel` oder `[data-panel="step-2"]` |
| `document.querySelectorAll("...")` | **alle** passenden Elemente auf einmal | wenn mehrere Elemente gleichzeitig gebraucht werden, z. B. alle `.app-panel` |

```javascript
const stepTwoForm = document.getElementById("form-step-2"); // ein Element
const panels = document.querySelectorAll(".app-panel");     // mehrere Elemente
```

**Zwei Stolperstellen direkt vorab:**

- Findet keines der drei Werkzeuge etwas Passendes, liefern `getElementById`/
  `querySelector` **`null`** (kein Fehler) — erst der nächste Zugriff darauf
  (`null.classList`, `null.value`, …) wirft die Fehlermeldung
  „Cannot read properties of null". Die eigentliche Ursache liegt dann **vorher**:
  Tippfehler in der `id`, oder das Element existiert zu diesem Zeitpunkt im HTML
  noch nicht.
- `querySelectorAll(...)` liefert **kein** echtes Array, sondern eine `NodeList` —
  `.forEach()` funktioniert direkt darauf (wie in `panels.forEach(...)` oben),
  Array-Methoden wie `.map()` oder `.filter()` dagegen nicht, ohne das Ergebnis
  vorher mit `Array.from(...)` umzuwandeln.

## 3. Inhalt lesen und ändern — `textContent` vs. `innerHTML`

Beide Eigenschaften ändern den Inhalt eines Elements, aber auf grundsätzlich
verschiedene Art:

| Eigenschaft | Macht mit dem zugewiesenen String |
|---|---|
| `element.textContent` | behandelt ihn als **reinen Text** — Zeichen wie `<`, `>` erscheinen genauso, wie sie im String stehen |
| `element.innerHTML` | **parst** ihn als HTML — enthält der String z. B. `<b>`, wird daraus tatsächlich fettgedruckter Text, kein sichtbares `<b>` |

```javascript
summaryDelivery.textContent = "Per Post zusenden"; // erscheint wörtlich so
```

> **Warum das mehr als Geschmackssache ist:** Stammt ein String aus **Nutzereingaben
> oder einer API-Antwort** (also aus Daten, die Sie nicht selbst im Quelltext
> geschrieben haben) und landet er per `innerHTML` im Dokument, führt der Browser
> **jedes** darin enthaltene HTML tatsächlich aus — stünde im Dokumenttitel aus der
> API z. B. `<img src=x onerror="…">`, würde das `onerror`-Skript beim Rendern
> ausgeführt. Das ist eine reale Angriffsklasse (**XSS**, Cross-Site-Scripting).
> Deshalb gilt in diesem Material durchgängig: **fremde Daten nie per `innerHTML`
> einfügen** — immer `textContent` (reiner Text) oder `createElement` (Abschnitt 4,
> baut das Element selbst, nicht aus einem geparsten String).
>
> **Keine Ausnahme nötig für `container.innerHTML = "";`:** Ein Container vor dem
> erneuten Befüllen zu leeren (wie in AP2/AP3) weist **keinen** Fremdinhalt zu,
> sondern einen leeren String — dabei wird nichts interpretiert, nichts
> ausgeführt. Riskant ist ausschließlich das **Einfügen** fremder, nicht leerer
> Strings per `innerHTML`.

## 4. Elemente erzeugen, einfügen, entfernen

Ein Element, das im HTML nicht vorgesehen ist (z. B. ein `<li>` je Eintrag einer
Liste, deren Länge erst zur Laufzeit feststeht), erzeugen Sie in drei Schritten:

```javascript
const eintrag = document.createElement("li"); // 1. Element erzeugen, noch "lose"
eintrag.textContent = "Beispieltext";          // 2. Inhalt setzen — niemals innerHTML mit Fremddaten
container.appendChild(eintrag);                // 3. ans Ziel-Element anhängen
```

- **`document.createElement("li")`** erzeugt das Element nur im Speicher — es
  taucht erst auf der Seite auf, sobald es irgendwo **eingefügt** wird.
- **`element.appendChild(kind)`** hängt `kind` als letztes Kind an `element` an.
  (Gleichwertig, moderner: `element.append(kind)` — erlaubt zusätzlich mehrere
  Argumente auf einmal und auch reine Textstrings.)
- **`element.remove()`** entfernt ein Element wieder vollständig, ohne dass Sie
  (anders als früher üblich) erst dessen Elternelement bestimmen müssen.

## 5. Zusammenspiel an einem Beispiel

Alle vier Werkzeuge zusammen — **nicht** das Szenario aus AP2/AP3, damit der
eigentliche Lösungsweg dort offenbleibt, sondern eine Linkliste als neutrales
Beispiel:

```javascript
const linktipps = [
  { titel: "MDN: querySelector", url: "https://developer.mozilla.org/docs/Web/API/Document/querySelector" },
  { titel: "MDN: createElement", url: "https://developer.mozilla.org/docs/Web/API/Document/createElement" },
];

const liste = document.getElementById("beispiel-liste");
liste.textContent = ""; // 1. alten Inhalt entfernen, bevor neu gerendert wird

linktipps.forEach((eintrag) => {
  const listenpunkt = document.createElement("li"); // 2. Element erzeugen
  const link = document.createElement("a");
  link.textContent = eintrag.titel;                  // 3. Inhalt setzen
  link.href = eintrag.url;
  listenpunkt.appendChild(link);                      // 4. verschachteln
  liste.appendChild(listenpunkt);                     // 5. ans Ziel anhängen
});
```

Dasselbe Muster — Container finden, leeren, pro Dateneintrag ein Element
erzeugen und anhängen — brauchen Sie wortwörtlich wieder, sobald Sie in AP2 die
Zusammenfassung und in AP3 die Dokumentliste aus echten Daten rendern; was dort
jeweils genau in das `<li>` gehört, ist der eigentliche Auftrag der beiden
Arbeitspakete.

## 6. Typische Stolperstellen

| Symptom | Wahrscheinliche Ursache |
|---|---|
| „Cannot read properties of null" direkt nach einem `getElementById`/`querySelector`-Aufruf | das Element existiert (noch) nicht — Tippfehler in der `id`/im Selektor, oder das Skript läuft vor dem betroffenen HTML |
| Nach erneutem Rendern stehen doppelte Einträge in der Liste | der Container wurde vor dem erneuten Befüllen nicht geleert (`textContent = ""` bzw. `innerHTML = ""` fehlt) |
| `querySelectorAll(...).map(...)` wirft einen Fehler | das Ergebnis ist eine `NodeList`, kein Array — `.forEach()` geht direkt, für `.map()`/`.filter()` erst `Array.from(...)` |
| Ein Titel aus der API mit `<`/`>` erscheint kaputt oder verschwindet teilweise | `innerHTML` statt `textContent`/`createElement` verwendet — der String wird als HTML interpretiert statt als Text angezeigt |

## 7. Zum Nachschlagen

Was mit einem so gefundenen Element passiert, sobald ein Ereignis eintritt
(`addEventListener`): [`info_ereignisverarbeitung.md`](info_ereignisverarbeitung.md).
Wie `classList`/`dataset`/`FormData` auf denselben Selektoren aufbauen, um die
Oberfläche aus einem State-Objekt zu steuern:
[`info_state_rendering.md`](info_state_rendering.md). Welche Klasse bzw. welches
Attribut in `index.html` konkret wofür da ist:
[`referenz_selektoren-startgeruest.md`](../hilfestellungen/referenz_selektoren-startgeruest.md).
