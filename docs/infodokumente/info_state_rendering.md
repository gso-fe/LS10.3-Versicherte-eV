# Infodokument: State & Rendering — die Oberfläche aus dem State steuern

> **Ziel:** verstehen, warum in `startgeruest/` kein Klick direkt ein Panel umschaltet,
> sondern immer nur ein Objekt namens `state` ändert — und wie dieses Objekt die
> Oberfläche tatsächlich steuert.

## 1. Warum ein State-Objekt?

Ohne State-Objekt würde jeder Klick-Handler direkt im DOM herumschalten: „verstecke
dieses Panel, zeige jenes". Das funktioniert, solange es wenige Zustände gibt — wird
aber schnell unübersichtlich, sobald Lade-, Fehler- und Bestätigungszustand dazukommen.
`startgeruest/index.html` kennt **elf** solcher Zustände.

Die Alternative: **Ein einziges Objekt hält den aktuellen Zustand**, eine einzige
Funktion `render()` leitet daraus ab, was zu sehen ist. Klicks, Tastatureingaben und
Serverantworten ändern **nur** den State — nie direkt das Markup.

## 2. Vier Begriffe, die Sie dafür brauchen

| Begriff | Bedeutung |
|---|---|
| **Selektor** | Oberbegriff: jede Zeichenkette, mit der CSS **oder** JavaScript ein bestimmtes Element findet — Klasse, `id`, Attribut (`data-*`, `name`) |
| **Marker** | eine Klasse **ohne eigene CSS-Regel**, die nur als Erkennungszeichen für JavaScript dient (Beispiel: `app-panel`) |
| **Hook** | ein Selektor, an dem JavaScript **gezielt ein einzelnes Element oder eine Gruppe** einhängt — meist `id` (`getElementById`) oder `data-*` (`querySelector('[data-…]')`, `element.dataset.…`) |
| **Modifier** | eine **Zusatzklasse**, die den Zustand einer Basisklasse verändert, aber für sich allein keine Bedeutung hat (Beispiel: `is-active` auf `stepper-step`) |

## 3. Die drei Werkzeuge

Beim Programmieren passiert hier ständig etwas in **zwei entgegengesetzten
Richtungen** — und jedes der drei Werkzeuge gehört eindeutig zu einer davon:

| Richtung | Frage, die sich stellt | Werkzeug |
|---|---|---|
| **State → Oberfläche** (Rendern) | Der `state` hat sich geändert — wie wird das jetzt sichtbar? | `classList` |
| **Oberfläche → State** (feste Werte einsammeln) | Welches Ziel/welchen Wert hat dieses Element fest im Markup hinterlegt? | `dataset` |
| **Oberfläche → State** (Eingaben einsammeln) | Was hat die Nutzerin/der Nutzer gerade eingetippt oder ausgewählt? | `FormData` |

`dataset` und `FormData` **füllen** den State — beide liefern einen Wert, den Sie
im nächsten Schritt einer `state`-Eigenschaft zuweisen (`state.step = …`,
`state.address = …`). `classList` **liest** den State nicht und entscheidet auch
nichts selbst — es setzt nur um, was `render()` aus dem State bereits abgeleitet
hat. Diese strikte Trennung ist genau das Prinzip aus Abschnitt 1 noch einmal auf
Werkzeug-Ebene: Werte fließen nur über `dataset`/`FormData` in den State hinein,
und nur über `classList` wieder aus ihm heraus auf den Bildschirm.

### `classList` — State → Oberfläche

`element.classList` ist eine Art lebendige, direkt am Element hängende Liste der
Klassen aus seinem `class`-Attribut, mit eigenen Methoden zum Lesen und Ändern:
`.add(klasse)`, `.remove(klasse)`, `.contains(klasse)` und `.toggle(klasse)`. Für
State-getriebenes Rendern ist vor allem `.toggle()` mit **zwei** Argumenten
wichtig — das unterscheidet sich vom `.toggle()` mit nur einem Argument deutlich:

- `element.classList.toggle("x")` — **ohne** zweites Argument: **kehrt um**, was
  gerade da ist. Ist `x` vorhanden, wird sie entfernt; ist sie nicht vorhanden,
  wird sie hinzugefügt. Das Ergebnis hängt also vom *vorherigen* Zustand ab.
- `element.classList.toggle("x", bedingung)` — **mit** zweitem Argument (einem
  Boolean): **erzwingt** einen Endzustand, unabhängig davon, was vorher da war.
  Ist `bedingung` wahr, ist `x` danach **garantiert vorhanden** (wird ggf.
  ergänzt); ist `bedingung` falsch, ist `x` danach **garantiert weg** (wird ggf.
  entfernt). Man nennt dieses zweite Argument deshalb den „Force"-Parameter.

Genau diese zweite, „erzwingende" Form steht in `showPanel()`:

```javascript
function showPanel(name) {
  panels.forEach((panel) => {
    panel.classList.toggle("d-none", panel.dataset.panel !== name);
  });
}
```

Zeile für Zeile, für **jedes** der elf Panels bei **jedem** Aufruf von `showPanel`:

1. `panel.dataset.panel` liest den Wert des `data-panel`-Attributs **dieses**
   Panels (z. B. `"step-2"` oder `"catalog-error"`).
2. `… !== name` vergleicht ihn mit dem Namen, der `showPanel()` übergeben wurde
   (dem Panel, das sichtbar werden soll). Ergebnis: `true`, wenn **dieses** Panel
   **nicht** das Ziel ist — `false`, wenn es **das** Ziel ist.
3. Dieser Boolean ist der Force-Parameter von `toggle`. Ist er `true` (falsches
   Panel), wird `d-none` erzwungen **vorhanden** → Panel versteckt. Ist er `false`
   (richtiges Panel), wird `d-none` erzwungen **weg** → Panel sichtbar.

Entscheidend ist, **warum** hier die Force-Form und nicht das einfache
`toggle("d-none")` steht: `showPanel()` läuft bei jedem Rendern über **alle** elf
Panels, nicht nur über das eine, das sich ändert. Mit einem einfachen Toggle
(ohne Force) würde jeder erneute Aufruf von `showPanel()` die Sichtbarkeit jedes
Panels **umkehren** — je öfter `render()` läuft, desto zufälliger das Ergebnis.
Mit der Force-Form ist das Ergebnis dagegen **immer** dasselbe, egal wie oft
`showPanel("step-2")` nacheinander aufgerufen wird: genau ein Panel sichtbar,
alle anderen versteckt. Diese Eigenschaft — gleicher Aufruf, immer gleiches
Ergebnis — brauchen Sie überall dort, wo `render()` möglicherweise mehrfach
hintereinander läuft, ohne dass sich der State dazwischen ändert.

Dieselbe Force-Form gehört auch in Ihre eigene `updateStepper()`-Funktion (AP2,
Lücke): nicht nur `.add("is-active")` auf den aktuellen Schritt, sondern
`.toggle("is-active", stepNumber === currentStep)` auf **jeden** Schritt-Eintrag
— sonst bleibt die Markierung am vorherigen Schritt kleben, wenn Sie weiterklicken.

> `classList` ändert **nie** den Inhalt eines Elements, nur seine Klassen — der
> Text im HTML bleibt unverändert. Wollen Sie Text ändern (z. B. eine eigene
> Fehlermeldung statt des Standardtexts), brauchen Sie `textContent`, nicht
> `classList` (Details: [`info_bootstrap_validierung.md`](info_bootstrap_validierung.md)).

### `dataset` — Oberfläche → State: feste Werte aus dem Markup

Jedes `data-*`-Attribut, das **im HTML selbst** steht, ist über
`element.dataset.*` lesbar — Bindestriche im Attributnamen werden dabei zu
camelCase im Property-Namen: `data-back-to` → `dataset.backTo`, `data-panel` →
`dataset.panel`, `data-step` → `dataset.step`. Diese Werte hat **niemand
eingegeben** — sie wurden einmal, beim Schreiben von `index.html`, fest
hinterlegt (z. B. „dieser Zurück-Button führt zu Schritt 2") und ändern sich zur
Laufzeit nicht von selbst.

```javascript
const zielSchritt = Number(button.dataset.backTo); // liest data-back-to="2" → "2" → 2
```

**Wichtige Falle:** `dataset`-Werte sind **immer Strings** — auch wenn im HTML
nur Ziffern stehen. `button.dataset.backTo` liefert die Zeichenkette `"2"`, nicht
die Zahl `2`. Das reicht für `"step-" + state.step` (String-Verkettung, dort ist
es egal), bricht aber bei `===`-Vergleichen: `"2" === 2` ist in JavaScript
`false`, weil `===` auch den **Typ** vergleicht. Deshalb steht in jedem Beispiel
in diesem Material ein `Number(...)` um den `dataset`-Zugriff, sobald der Wert
später mit einer Zahl verglichen wird (z. B. `stepNumber === currentStep` in
`updateStepper()`).

### `FormData` — Oberfläche → State: das, was gerade eingegeben wurde

Anders als `dataset` liest `FormData` keine im HTML fest hinterlegten Werte,
sondern den **aktuellen, gerade eingetippten oder ausgewählten** Zustand der
Felder eines `<form>` — eine Momentaufnahme in dem Augenblick, in dem Sie
`new FormData(formular)` aufrufen. Statt jedes Feld einzeln über
`element.value` einzusammeln, liefert `FormData` **alle** Felder auf einmal,
jeweils unter ihrem `name`-Attribut als Schlüssel:

```javascript
const eingaben = Object.fromEntries(new FormData(formular)); // { street_address: "…", … }
```

Zwei Schritte stecken darin:

1. `new FormData(formular)` erzeugt ein `FormData`-Objekt mit allen aktuell
   gefüllten Feldern des Formulars.
2. `FormData` lässt sich wie eine Liste von `[name, wert]`-Paaren durchlaufen;
   `Object.fromEntries(...)` baut aus genau solchen Paaren ein gewöhnliches
   `{ … }`-Objekt. Da die `name`-Attribute im HTML absichtlich **identisch** zu
   den Feldnamen aus `docs/api_spezifikation.md` gewählt sind, ist dieses Objekt
   bereits in der Form, die später direkt in den Request-Body wandert — ohne
   eigenes Umbenennen.

Für **ein einzelnes** Feld reicht statt `Object.fromEntries` auch
`new FormData(formular).get("delivery")` — kürzer, wenn Sie nur einen Wert
brauchen, wie bei der Bereitstellungsart in Schritt 2.

**Zwei Stolperstellen bei Checkboxen/Radios:** Ein **nicht angehaktes**
Feld taucht in `FormData` gar nicht erst auf — es steht nicht etwa auf
`false`, es fehlt komplett. Und `.get(name)` liefert bei **mehreren gleich
benannten** Feldern (wie den Dokument-Checkboxen, alle `name="document_ids"`)
nur den **ersten** Treffer — für alle Treffer braucht es `.getAll(name)`. In
AP3 wird deshalb bewusst **nicht** `FormData` für die Dokumentauswahl benutzt,
sondern direkt `document.querySelectorAll('input[name="document_ids"]:checked')`.

### Typische Stolperstellen

| Symptom | Wahrscheinliche Ursache |
|---|---|
| Ein Panel bleibt sichtbar, obwohl `state.step` längst ein anderer ist | `render()`/`showPanel()` wurde nach der State-Änderung nicht erneut aufgerufen — `classList` wirkt nur im Moment des Aufrufs, nicht „automatisch" |
| `stepNumber === currentStep` ist immer `false`, obwohl die Zahlen gleich aussehen | `dataset.step` ist ein String (`"2"`), `currentStep` eine Zahl (`2`) — `Number(...)` beim Lesen aus `dataset` vergessen |
| Ein erwartetes Feld fehlt im `FormData`-Objekt | Checkbox/Radio war nicht angehakt (fehlt dann komplett, steht nicht auf `false`), oder das `<input>` hat kein `name`-Attribut |
| Bei mehreren gleich benannten Checkboxen kommt nur ein Wert an | `.get(name)` liefert nur den ersten Treffer — bei Mehrfachauswahl `.getAll(name)` nutzen oder, wie in AP3, direkt über `:checked` gehen |
| `console.log(state)` zeigt scheinbar den falschen Stand, obwohl der Code stimmt | Die Konsole verknüpft Objekte **live** — klappt man den Eintrag erst später auf, sieht man den *aktuellen*, nicht den *damaligen* Stand. Für eine Momentaufnahme `console.log(JSON.stringify(state, null, 2))` verwenden (siehe [`ap2_state-stepper.md`](../../aufgabenstellungen/arbeitspakete_geleitet/ap2_state-stepper.md), AP2 Schritt 8) |

## 4. Der Kreislauf an einem Beispiel

Ein Klick auf „Zurück":

```javascript
document.querySelectorAll("[data-back-to]").forEach((button) => {
  button.addEventListener("click", () => {
    state.step = Number(button.dataset.backTo);   // 1. nur den State ändern
    render();                                        // 2. Oberfläche daraus ableiten
  });
});

function render() {
  showPanel("step-" + state.step);   // 3. classList.toggle("d-none", …) je Panel
  updateStepper(state.step);         // 4. is-active/is-done je Stepper-Eintrag
}
```

**Warum eckige Klammern?** `"[data-back-to]"` ist ein CSS-**Attributselektor** —
dieselbe Selektor-Familie wie eine Klasse (`.app-panel`) oder eine `id`
(`#stepper`), nur dass hier nach einem **Attribut** gesucht wird, nicht nach
Klasse oder `id`:

- `[data-back-to]` — **ohne** Wert hinter den Klammern: findet **jedes** Element,
  das dieses Attribut überhaupt **besitzt**, egal welchen Wert es trägt. Hier
  also alle „Zurück"-Buttons auf einmal, ob ihr `data-back-to` nun `"1"`, `"2"`
  oder `"3"` ist — den tatsächlichen Wert liest erst `dataset.backTo` danach aus.
- `[name="document_ids"]` (aus der Stolperstellen-Tabelle oben) — **mit** Wert:
  verlangt zusätzlich, dass das Attribut **genau** diesen Wert trägt. Kombiniert
  mit `:checked` (`input[name="document_ids"]:checked`) ergibt das „alle
  angehakten Checkboxen mit diesem Namen".

Dasselbe Klammer-Prinzip steckt auch hinter der `querySelector('[data-…]')`-Zeile
in der Hook-Definition aus Abschnitt 2 — ein Attributselektor, nur ohne
festgelegten Wert.

Beide Richtungen aus Abschnitt 3 stehen hier direkt nacheinander: Zeile 1 ist
**Oberfläche → State** (`dataset.backTo` liest einen fest hinterlegten Wert und
schreibt ihn in `state.step`), Zeile 2 kehrt die Richtung um — `render()` leitet
daraus **State → Oberfläche** ab, umgesetzt über `classList` in `showPanel()`.

Keine Stelle in diesem Ablauf greift ein Panel „von außen" an — jede Änderung läuft
über `state`. Deshalb lässt sich ein weiterer Zustand später ergänzen, ohne jede
bisherige Klick-Stelle anzufassen: nur `render()` muss ihn kennen.

## 5. Wie das State-Objekt von Schritt zu Schritt wächst

> **Vergleichsmaßstab, kein Vorab-Spoiler:** Dieser Abschnitt ist für **nach** dem
> eigenen Protokoll gedacht ([`ap2_state-stepper.md`](../../aufgabenstellungen/arbeitspakete_geleitet/ap2_state-stepper.md),
> AP2 Schritt 8) — lesen Sie erst weiter,
> wenn Sie Ihren eigenen `state` schon selbst geloggt haben, sonst nehmen Sie sich die
> Entdeckung vorweg.

`state` wird nie vollständig im Voraus deklariert — jedes Arbeitspaket ergänzt
genau dann eine neue Eigenschaft, wenn der nächste Schritt sie zum ersten Mal
braucht. Der komplette Weg durch AP2–AP4, mit Angabe, welches AP welche
Eigenschaft einführt:

**Start (AP2):**

```javascript
state = {
  step: "catalog-loading", // AP2 — Startwert, bevor der Katalog da ist
  documents: [],           // AP2 — Platzhalter, noch leer
  selectedDocumentIds: [],
  delivery: null,
};
```

**1. Katalog geladen (AP3, `ladeDokumentkatalog()`):**

```javascript
state.documents = dokumente; // AP3 — befüllt, was AP2 nur vorgesehen hatte
state.step = 1;              // AP3 — jetzt sichtbar: Schritt 1
```

`documents` ist die erste Eigenschaft, die ihren echten Wert bekommt, ohne dass
die Nutzerin/der Nutzer etwas getan hätte — reine Serverantwort.

**2. Schritt 1 abgeschickt** (TODO aus AP1, gelöst in AP3):

```javascript
state.selectedDocumentIds = ausgewaehlt.map((cb) => Number(cb.value));
state.step = 2;
```

Jetzt weiß der State, **was** ausgewählt wurde — vorher war das Feld nur ein
leeres Array als Platzhalter.

**3. Schritt 2 abgeschickt** (AP2, Schritt 6):

```javascript
state.delivery = new FormData(stepTwoForm).get("delivery"); // "download" | "mail"

if (state.delivery === "download") {
  state.step = 4; // Verzweigung!
} else {
  state.step = 3;
}
```

Hier verzweigt der weitere Wachstumspfad zum ersten Mal: Beim Download gibt es
keine Adresse, `state.address` wird nie existieren. Beim Postweg geht es weiter
zu Schritt 3.

**4. Nur beim Postweg — Schritt 3 abgeschickt** (AP2, Schritt 6):

```javascript
state.address = Object.fromEntries(new FormData(stepThreeForm)); // neue Eigenschaft
state.step = 4;
```

`address` existiert ausschließlich auf diesem Zweig. Das ist der Grund, warum
`erstelleBestellung()` in AP4 vor dem Zugriff erst `if (state.delivery ===
"mail")` prüft — bei Download wäre `state.address` schlicht nie gesetzt worden.

**5. Schritt 4 erfolgreich abgeschickt** (AP4, TODO „Bestätigung rendern"):

```javascript
state.lastOrder = await response.json(); // so löst es die Musterlösung
state.step = "confirmation";
```

Letzter Wachstumsschritt: die Server-Antwort (Bestellnummer, Dokumente bzw.
Downloadlinks) landet als neue Eigenschaft im State, damit `renderBestaetigung()`
sie beim nächsten `render()` anzeigen kann.

> **Zwei Regeln, die dabei immer gelten:** Erstens wächst `state` nur
> **vorwärts** — „Zurück" ändert ausschließlich `state.step`, nie die bereits
> gesammelten Daten (daraus folgt die „kein Datenverlust"-Eigenschaft aus
> AP2/E4). Zweitens entsteht jede neue Eigenschaft **genau dort**, wo ihr Wert
> zum ersten Mal feststeht — nicht vorher „auf Verdacht" als `null`/`undefined`
> angelegt, außer dort, wo sie wie `documents`/`selectedDocumentIds` von Anfang
> an einen sauberen Leerwert braucht, damit `render()` nie gegen `undefined`
> arbeitet.

## 6. Zum Nachschlagen

Wie `getElementById`/`querySelectorAll` die Elemente überhaupt finden, mit denen
`showPanel()`/`updateStepper()` arbeiten, und wie neue Elemente erzeugt werden:
[`info_dom_zugriff.md`](info_dom_zugriff.md). In welchem
Event-Handler `state`-Änderungen meist ausgelöst werden:
[`info_ereignisverarbeitung.md`](info_ereignisverarbeitung.md).

Welche Klasse bzw. welches Attribut in `index.html` wozu dient — eigene Klassen,
Bootstrap, `id`-/`data-*`-Hooks:
[`../hilfestellungen/referenz_selektoren-startgeruest.md`](../hilfestellungen/referenz_selektoren-startgeruest.md).

Zur Validierungsoptik im Speziellen (`was-validated`, `.invalid-feedback`):
[`info_bootstrap_validierung.md`](info_bootstrap_validierung.md).

> **Freiwillige Vertiefung.** Repository `LS10.3-Vertiefung-State-Rendering`: dieselbe
> Kernaussage (ein State-Objekt + `render()` statt direkter DOM-Umschaltung) an einem
> winzigen Zwei-Schritte-Formular, als Code-Vergleich mit vier Varianten — klassisch
> ohne State-Objekt, das hier gelehrte Vorgehen, dasselbe Prinzip per `Proxy`
> automatisiert, und eine Vue-Fassung. Beantwortet auch, warum diese Einheit **nicht**
> mit `Proxy` arbeitet.
