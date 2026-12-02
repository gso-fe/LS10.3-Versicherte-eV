# AP3 – GET: Dokumentkatalog laden

**Ziel:** Den Katalog aus der API holen und anzeigen — mit Lade-, Leer- und
Fehlerzustand (/FA10/, `docs/api_spezifikation.md#get-documents`).

## Geleitete Fassung

**Vorher lesen:** [`docs/info_fetch_api.md`](../../docs/infodokumente/info_fetch_api.md) — `fetch`,
`async`/`await` und die Network-Tab-Demo, bevor Sie den ersten eigenen Aufruf
schreiben. Für Schritt 2 (Listeneinträge per `createElement` statt `innerHTML`
erzeugen): [`docs/info_dom_zugriff.md`](../../docs/infodokumente/info_dom_zugriff.md),
Abschnitt 3–5.

Vorher einmal im **Network-Tab** ansehen: `http://127.0.0.1:8000/documents/` im
Browser öffnen (Backend muss laufen, `howto_backend.md`), Request, Response,
Statuscode und Header anschauen.

### Schritt 1 — Katalog holen

Wichtig: **nicht** direkt `showPanel()` aufrufen — genau dafür kennt `state.step`
aus AP2 ja schon die Werte `"catalog-loading"`/`"catalog-error"` neben den Zahlen
1–4. Läuft der Ladezustand über `state`, bleibt `render()` die einzige Stelle, die
Panels tatsächlich umschaltet:

```javascript
async function ladeDokumentkatalog() {
  state.step = "catalog-loading";
  render();

  try {
    const response = await fetch("http://127.0.0.1:8000/documents/");

    if (!response.ok) {
      // response.ok PRÜFEN, bevor .json() folgt —
      state.step = "catalog-error"; // fetch wirft bei 4xx/5xx KEINE Ausnahme
      render();
      return;
    }

    const dokumente = await response.json();
    state.documents = dokumente; // für die Zusammenfassung in Schritt 4 (AP2)
    renderDokumentliste(dokumente);
    state.step = 1;
    render();
  } catch (fehler) {
    // TODO: Netz- oder CORS-Fehler (z. B. Backend läuft nicht) — derselbe
    // Fehlerzustand wie bei !response.ok (ebenfalls über state.step, nicht
    // showPanel direkt)
  }
}
```

Die Schaltfläche „Erneut versuchen" (`#retry-catalog-button`) ruft dieselbe Funktion
noch einmal auf — kein eigener zweiter Code-Pfad nötig. Rufen Sie `ladeDokumentkatalog()`
außerdem einmal beim Laden der Seite auf.

### Schritt 2 — Liste rendern

Transfer aus AP1/AP2 — Elemente per `createElement` erzeugen, nicht per `innerHTML`
mit Nutzer-/API-Daten zusammenbauen:

```javascript
function renderDokumentliste(dokumente) {
  const container = document.getElementById("document-list");
  container.innerHTML = "";

  // TODO: Leerzustand behandeln — if (dokumente.length === 0) { … eigener Hinweis
  // statt leerer Liste in `container`, dann return; } Hier und nicht in
  // ladeDokumentkatalog(): nur diese Funktion weiß, was aktuell in
  // #document-list steht.
  dokumente.forEach((dokument) => {
    // TODO: ein .list-group-item erzeugen mit Checkbox (name="document_ids",
    // value=dokument.id), Titel (dokument.title) und Kategorie (dokument.category,
    // z. B. als .tag/.badge) — an `container` anhängen
  });
}
```

### Schritt 3 — Die TODO-Lücke aus AP1 jetzt scharf schalten

Mit echten Checkboxen lässt sich „mindestens ein Dokument ausgewählt" prüfen — HTML
kann das nicht allein:

```javascript
const stepOneForm = document.getElementById("form-step-1");

stepOneForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const ausgewaehlt = document.querySelectorAll(
    'input[name="document_ids"]:checked',
  );

  document
    .getElementById("document-selection-error")
    .classList.toggle("d-none", ausgewaehlt.length > 0);
  if (ausgewaehlt.length === 0) {
    return;
  }
  // TODO: Auswahl in state.selectedDocumentIds übernehmen, state.step = 2, render()
});
```

> **Kontrollfrage:** Ein Mitschüler meldet: „Mein `catch`-Block fängt den
> Katalog-Fehler nicht ab, wenn ich den Backend-Server extra abschalte." Stimmt das —
> und wie müssten Sie stattdessen prüfen? (Tipp: Unterschied „Server antwortet mit
> Fehler" vs. „Server antwortet gar nicht".)

## Offene Fassung

Laden Sie den Katalog und zeigen Sie Lade-, Leer- und Fehlerzustand **code-getrieben**
(keine eigene HTML-Seite je Zustand — dieselbe Idee wie die UI-States aus LS10.2, jetzt
in JavaScript statt in separaten Screens). Denken Sie an `response.ok` **vor**
`.json()`. Die Lade-/Fehlerzustände laufen über `state.step`, nicht über direkte
`showPanel()`-Aufrufe (dieselbe Konsequenz aus AP2, jetzt auf `fetch` angewendet).
Behalten Sie den geladenen Katalog im State (z. B. `state.documents`) — Schritt 4
(AP2) braucht die Titel für die Zusammenfassung.

## Erwartetes Ergebnis (unabhängig von der Fassung)

Der Dokumentkatalog erscheint als Liste mit Checkbox je
Dokument (`name="document_ids"`); Lade-, Leer- und Fehlerzustand sind sichtbar
unterscheidbar, der Fehlerzustand ist über „Erneut versuchen" verlassbar. Schritt 1
lässt sich ohne Auswahl nicht verlassen.
