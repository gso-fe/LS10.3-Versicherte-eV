# Howto: Schrittisolation — einen Formularschritt isoliert entwickeln und testen

> **Ziel:** während der Entwicklung gezielt z. B. Schritt 3 sehen und testen können,
> ohne vorher Schritt 1 und 2 jedes Mal auszufüllen — **ohne** dabei das Prinzip aus
> [`info_state_rendering.md`](../infodokumente/info_state_rendering.md) zu verletzen: die Oberfläche
> folgt dem `state`, kein Code schaltet Panels direkt um.

## 1. Welche Variante passt zu Ihrem Stand?

[`ap1_formular-validierung.md`](../../aufgabenstellungen/arbeitspakete_geleitet/ap1_formular-validierung.md)
(AP1) erlaubt ausdrücklich, Schritt 2 und 3 **vor** AP2 zu bearbeiten: „beide stehen
im `startgeruest/` bereits vollständig, ohne dass AP2 … schon fertig sein müssen." Nur: Ohne AP2 gibt es noch kein `state`-Objekt und keine
`render()`-Funktion — die beiden Panels sind im statischen HTML per `d-none`
versteckt, bis JavaScript sie einblendet (siehe
[`referenz_selektoren-startgeruest.md`](../hilfestellungen/referenz_selektoren-startgeruest.md)).
Für genau diese Lage gibt es **Variante A**. Sobald AP2 steht, sind **Variante B**
und **C** die bessere Wahl — sie laufen über den tatsächlichen State, nicht am
Code vorbei.

## 2. Variante A: `d-none` manuell entfernen (funktioniert schon vor AP2)

Noch kein `state`, keine `render()`-Funktion? Dann bleibt nur, das Panel von Hand
sichtbar zu machen:

- **DevTools, Reiter „Elements"** (`F12`): das gewünschte Panel suchen (z. B.
  `<form … data-panel="step-3">`) und die Klasse `d-none` im Attribut-Editor
  entfernen — bei Bedarf bei `step-1` wieder hinzufügen, damit nicht zwei Panels
  gleichzeitig sichtbar sind. Wirkt nur bis zum nächsten Reload, hinterlässt also
  keine Spur im Code.
- **Oder kurz im HTML selbst:** in `index.html` am betroffenen `<form>` das Wort
  `d-none` aus dem `class`-Attribut löschen, speichern, testen — danach wieder
  einfügen (ein Blick auf `git diff` vor dem Commit zeigt zuverlässig, ob das
  Rückgängigmachen vergessen wurde).

**Wichtige Einschränkung:** `state.step` bleibt dabei auf seinem Startwert (`1`)
stehen — `#stepper` zeigt weiterhin Schritt 1 als aktiv, und sobald irgendein
Handler später `render()` aufruft, schaltet der die Klasse wieder nach dem
tatsächlichen `state` um, nicht nach Ihrer manuellen Änderung. Variante A testet
also nur die Optik und die Event-Handler **innerhalb** des sichtbar gemachten
Formulars (z. B. die Validierung aus AP1) — nicht die Navigation selbst. Sobald
AP2 existiert, auf B oder C umsteigen.

## 3. Voraussetzung für Variante B und C

`app.js` ist wie in den Arbeitspaketen (AP2) gezeigt eingebunden — `let state =
{...}` und `function render() {...}` stehen als **klassisches** `<script>` (kein
`type="module"`, keine umschließende Funktion/IIFE). Nur dann sind `state` und
`render` von außen (Konsole oder ein weiteres `<script>`) unter ihrem Namen
erreichbar.

## 4. Variante B: über die Browser-Konsole springen

Seite normal öffnen (über den lokalen Webserver, siehe
[`howto_setup.md`](howto_setup.md)), DevTools mit `F12`, Reiter **Konsole**, dann:

```javascript
state.step = 3;
render();
```

Schritt 3 ist sofort sichtbar, mit den vorhandenen Werkzeugen (Netzwerk-Tab, Konsole)
weiter nutzbar. Lädt die Seite neu, ist wieder der echte Startzustand (`step: 1`) da —
es bleibt **keine Spur im Code**. Anders als Variante A läuft das über den
tatsächlichen State — `#stepper` zeigt also korrekt Schritt 3 an.

## 5. Variante C: Startwert im State-Objekt vorübergehend ändern

Für eine Arbeitssitzung mit vielen Reloads ist es bequemer, den Startwert direkt zu
setzen:

```javascript
let state = {
  step: 3, // TEMPORÄR zum Testen von Schritt 3 — vor Abgabe zurück auf 1
  selectedDocumentIds: [],
  delivery: null,
};
```

**Risiko:** leicht zu vergessen. Der Kommentar `// TEMPORÄR …` ist hier keine
Kosmetik, sondern die Erinnerung, die Zeile vor dem nächsten vollständigen
Durchlauf (Schritt 1→2→3→4) wieder zurückzusetzen.

## 6. Welche Variante wann?

| Situation | Variante |
|---|---|
| AP2 (`state`/`render`) existiert noch nicht | A (`d-none` manuell) |
| AP2 existiert, schnell einmal nachsehen, ob eine Änderung wirkt | B (Konsole) |
| AP2 existiert, längere Sitzung mit vielen Reloads an genau einem Schritt | C (Startwert) |
| Danach: Gesamtfluss prüfen (z. B. weil `state.delivery` aus Schritt 2 das Verhalten von Schritt 4 beeinflusst) | immer einmal **ohne** A/B/C, den echten Weg 1→2→3→4 durchklicken |

## 7. Wenn nichts geht

| Symptom | Wahrscheinliche Ursache |
|---|---|
| Konsole meldet `state is not defined` | `app.js` noch nicht eingebunden/leer (dann: Variante A nutzen), oder `state`/`render` stecken in einer Funktion/IIFE statt im Top-Level-Scope |
| `render()` ändert sichtbar nichts | `showPanel`/`render` arbeiten mit `panel.dataset.panel`, das Zielmuster muss exakt `"step-" + state.step` ergeben — Tippfehler im Panel-Namen prüfen |
| Nach Reload ist wieder Schritt 1 da, obwohl Variante C genutzt wurde | Browser hat eine alte, gecachte Version von `app.js` geladen — Hard-Reload (`Strg`+`F5`) |
| Nach Reload ist die Variante-A-Änderung weg | Erwartetes Verhalten bei der DevTools-Variante (Elements-Tab) — nicht bei der HTML-Variante; dort `index.html` erneut prüfen |

## 8. Verweise

- Warum ein State-Objekt und wie `render()` daraus die Oberfläche ableitet:
  [`info_state_rendering.md`](../infodokumente/info_state_rendering.md).
- [`ap1_formular-validierung.md`](../../aufgabenstellungen/arbeitspakete_geleitet/ap1_formular-validierung.md),
  AP1: Schritt 2 und 3 dürfen ausdrücklich **vor** Schritt 1 bearbeitet werden — beide
  sind im Startgerüst bereits vollständig und unabhängig von AP2/AP3.
