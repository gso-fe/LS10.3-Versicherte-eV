# AP2 – State und Stepper

**Ziel:** Ein Objekt hält Schritt und Auswahl; die Oberfläche **folgt** dem State,
statt dass Klicks direkt im DOM herumschalten — der Leitgedanke aus LS10.2 wörtlich:
UI-States entstehen jetzt durch Code.

## Geleitete Fassung

**Vorher lesen:** [`docs/info_state_rendering.md`](../../docs/infodokumente/info_state_rendering.md),
Abschnitt 1–4 — warum ein State-Objekt, und mit welchen drei Werkzeugen (`classList`,
`dataset`, `FormData`) JavaScript die Oberfläche daraus steuert. Abschnitt 5 dort ist
der Vergleichsmaßstab für Schritt 8 weiter unten — der kommt erst, nachdem Sie selbst
geloggt haben. Für Schritt 7 (eigene `<li>`-Elemente erzeugen):
[`docs/info_dom_zugriff.md`](../../docs/infodokumente/info_dom_zugriff.md), Abschnitt 4–5.

**Bauplan:** `modelle/zustand/bestellprozess.uxf` — Pfeil = Event-Handler, Fach im
Zustand = Code, der dort läuft, `[eckige Klammern]` = Bedingung.

### Schritt 1 — State-Objekt anlegen

Startpunkt — `address` und weitere Felder kommen weiter unten dazu, sobald Schritt 3
und AP4 sie brauchen:

```javascript
let state = {
  step: 1, // 1–4, oder "catalog-loading" / "catalog-error" / "confirmation"
  documents: [], // WICHTIG: schon jetzt leer anlegen — sonst wirft Schritt 7
  // (Zusammenfassung) weiter unten einen Fehler, bevor AP3 den Katalog füllt
  selectedDocumentIds: [],
  delivery: null, // "download" | "mail"
};
```

### Schritt 2 — Rendern aus dem State

Jeder Zustand in `index.html` trägt bereits
`class="app-panel"` und `data-panel="…"` — genau eines soll sichtbar sein:

```javascript
const panels = document.querySelectorAll(".app-panel");

function showPanel(name) {
  panels.forEach((panel) => {
    panel.classList.toggle("d-none", panel.dataset.panel !== name);
  });
}
```

### Schritt 3 — Die Schrittanzeige

`#stepper` folgt denselben Prinzipien — das übernehmen **Sie**, analog zu
`showPanel`:

```javascript
function updateStepper(currentStep) {
  document.querySelectorAll("#stepper .stepper-step").forEach((item) => {
    const stepNumber = Number(item.dataset.step);
    // TODO: item bekommt die Klasse "is-active", wenn stepNumber === currentStep,
    // und "is-done", wenn stepNumber < currentStep (siehe css/style.css)
  });
}
```

### Schritt 4 — Alles zusammenführen

```javascript
function render() {
  if (typeof state.step === "number") {
    showPanel("step-" + state.step);
    updateStepper(state.step);
  } else {
    showPanel(state.step); // "catalog-loading" | "catalog-error" | "confirmation"
  }
}
```

### Schritt 5 — „Zurück"-Schaltflächen

Tragen bereits `data-back-to` im HTML:

```javascript
document.querySelectorAll("[data-back-to]").forEach((button) => {
  button.addEventListener("click", () => {
    let zielSchritt = Number(button.dataset.backTo);

    // TODO: Sonderfall abfangen — data-back-to="3" steht in Schritt 4 fest im HTML,
    // ist aber falsch, wenn state.delivery === "download" war (dort gab es nie ein
    // Schritt 3, siehe modelle/zustand/bestellprozess.uxf). Prüfen Sie
    // button.closest(".app-panel").dataset.panel === "step-4" zusammen mit
    // state.delivery === "download" und setzen Sie zielSchritt in diesem Fall auf 2.

    state.step = zielSchritt;
    render();
  });
});
```

> **Hintergrund — data-back-to:** `data-back-to="3"` ist ein fester Wert im Markup —
> das HTML kennt `state.delivery` nicht und kann die Verzweigung nicht selbst
> abbilden. Deshalb muss die Ausnahme in der Logik oben stehen, nicht im
> `data-*`-Attribut.

### Schritt 6 — Die TODO-Lücke aus AP1 schließen

Jetzt kommt auch `FormData` ins Spiel: ein Objekt aus einem `<form>` bauen, ohne
jedes Feld einzeln über `element.value` zu lesen. Für Schritt 2 (Bereitstellung),
inklusive Verzweigung — beim Download gibt es keine Versandadresse, Schritt 3
entfällt (`modelle/zustand/bestellprozess.uxf`, Pfeil „«Weiter» [Download]"):

```javascript
// ersetzt die TODO-Zeile aus AP1 im submit-Handler von form-step-2
state.delivery = new FormData(stepTwoForm).get("delivery");

if (state.delivery === "download") {
  state.step = 4; // kein Schritt 3 nötig — keine Versandadresse beim Download
} else {
  state.step = 3;
}

render();
```

Und für Schritt 3 (Versandadresse) — die Feldnamen im HTML entsprechen bereits den
API-Feldnamen, deshalb liefert `Object.fromEntries` das passende Objekt direkt:

```javascript
// ersetzt die TODO-Zeile aus AP1 im submit-Handler von form-step-3
state.address = Object.fromEntries(new FormData(stepThreeForm));
state.step = 4;
render();
```

> **Kontrollfrage:** Warum reicht es nicht, beim Klick auf „Weiter" direkt das alte
> `.app-panel` zu verstecken und das neue zu zeigen, ohne ein State-Objekt zu führen —
> was ginge dabei verloren, sobald weitere Zustände (Laden, Fehler, Bestätigung)
> dazukommen?

### Schritt 7 — Zusammenfassung in Schritt 4 anzeigen

`index.html` hält dafür bereits `#summary-documents` und `#summary-delivery` bereit.
Die Dokumenttitel liefert erst der Katalog aus [AP3](ap3_dokumentkatalog.md)
(`state.documents`, oben deklariert) — bis der geladen ist, zeigt der Fallback
einfach die ID:

```javascript
function renderZusammenfassung() {
  const summaryList = document.getElementById("summary-documents");
  summaryList.innerHTML = "";

  state.selectedDocumentIds.forEach((id) => {
    // TODO: zu dieser id das passende Dokument aus state.documents suchen
    // (Array.find, Vergleich über d.id === Number(id) – ids aus Checkboxen
    // kommen als String), dann ein <li> per document.createElement erzeugen,
    // den Titel als textContent setzen und per appendChild an summaryList
    // anhängen. Solange der Katalog (AP3) noch nicht geladen ist, bleibt
    // state.documents leer ([]) — zeigen Sie dann ersatzweise den Text
    // `Dokument ${id}` statt des Titels.
  });

  const summaryDelivery = document.getElementById("summary-delivery");

  if (state.delivery === "download") {
    summaryDelivery.textContent = "Herunterladen";
  } else {
    summaryDelivery.textContent = "Per Post zusenden";
  }
}
```

> **Kontrollfrage:** Was liefert `Array.find()`, wenn kein Element passt — einen
> Fehler oder einen bestimmten Wert? Wie müssen Sie das abfragen, damit stattdessen
> der Fallback-Text `Dokument ${id}` erscheint?

**Testen, ohne auf AP3 zu warten:** Schritt 4 ist über Klicks noch nicht erreichbar —
dafür fehlen die Dokument-Checkboxen aus AP3. Springen Sie stattdessen über die
Konsole hin ([`docs/howto_schrittisolation.md`](../../docs/howto-troubleshooting/howto_schrittisolation.md),
Variante B) und belegen Sie die beiden Felder, die sonst erst AP3 füllt, einmal von
Hand:

```javascript
state.documents = [
  { id: 1, title: "Satzung" },
  { id: 2, title: "Beitragsordnung" },
];
state.selectedDocumentIds = [1, 2];
state.delivery = "mail";
state.step = 4;
render();
```

`#summary-documents` sollte jetzt die beiden Titel zeigen, `#summary-delivery` den
Text „Per Post zusenden". Setzen Sie `state.documents = []`, um stattdessen den
ID-Fallback zu sehen.

Ergänzen Sie in `render()` aus Schritt 4 den Aufruf, nur für Schritt 4 selbst:

```javascript
function render() {
  if (typeof state.step === "number") {
    showPanel("step-" + state.step);
    updateStepper(state.step);
    if (state.step === 4) {
      renderZusammenfassung(); // neu
    }
  } else {
    showPanel(state.step); // "catalog-loading" | "catalog-error" | "confirmation"
  }
}
```

### Schritt 8 — Protokoll: Wie der State wächst

Empfohlen, keine Pflicht — hilft aber beim Verständnis. Klicken Sie den Weg
Schritt 1→2→3→4 einmal komplett durch — nutzen Sie dafür ruhig den
Konsolen-Sprung aus Schritt 7 bzw.
[`docs/howto_schrittisolation.md`](../../docs/howto-troubleshooting/howto_schrittisolation.md), solange
AP3/AP4 noch nicht fertig sind. Loggen Sie nach jedem abgeschickten Formular den
aktuellen Stand:

```javascript
console.log(JSON.stringify(state, null, 2));
```

**Nicht** nur `console.log(state)` — die Konsole zeigt dort eine **live** verknüpfte
Ansicht; klappen Sie den Eintrag erst später auf, sehen Sie den *aktuellen*, nicht
den *damaligen* Stand. `JSON.stringify` friert die Werte im Moment des Aufrufs ein.

Vergleichen Sie Ihre Ausgabe **danach** mit
[`docs/info_state_rendering.md`](../../docs/infodokumente/info_state_rendering.md), Abschnitt 5 —
stimmen die Eigenschaften überein, die zu diesem Zeitpunkt schon gesetzt sein
sollten? Halten Sie in `dokumentationsvorlage.md` fest: An welcher Stelle wird
`state.address` zum ersten Mal gesetzt — und warum existiert es beim Download-Pfad
nie?

## Offene Fassung

Entwerfen Sie Ihr eigenes State-Objekt und eine `render()`-Funktion, die die Oberfläche
**ausschließlich** aus dem State ableitet (keine Klick-Handler, die direkt Klassen auf
Panels setzen). Bauplan: `modelle/zustand/bestellprozess.uxf`. Pflicht: Jeder Zustand
des Diagramms muss im State eindeutig unterscheidbar sein — **einschließlich** der
Lade-/Fehlerzustände aus AP3, die ebenfalls über `state.step` laufen müssen, nicht über
direkte `showPanel()`-Aufrufe. Pflicht zusätzlich: Schritt 4 zeigt die in Schritt 1 und
2 getroffene Auswahl (Dokumente, Bereitstellungsart) aus dem State an.

## Erwartetes Ergebnis (unabhängig von der Fassung)

Ein State-Objekt hält Schritt und Auswahl; die Oberfläche
zeigt zu jedem Zeitpunkt genau ein `.app-panel`, die Schrittanzeige stimmt mit
`state.step` überein. Vorwärts- und Rückwärtsnavigation ändern nur den State, nie
mehrere Panels gleichzeitig. Schritt 4 zeigt die gewählten Dokumente und die
Bereitstellungsart aus dem State, nicht nur ein leeres Gerüst.
