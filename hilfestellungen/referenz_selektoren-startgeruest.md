# Selektoren-Referenz — `startgeruest/index.html`

> **Nachschlagewerk** zu [`../docs/info_dom_zugriff.md`](../docs/infodokumente/info_dom_zugriff.md),
> [`../docs/info_state_rendering.md`](../docs/infodokumente/info_state_rendering.md)
> und [`../docs/info_bootstrap_validierung.md`](../docs/infodokumente/info_bootstrap_validierung.md):
> jede Klasse und jedes `id`-/`data-*`-Attribut aus `startgeruest/index.html` einmal
> vollständig zugeordnet — wer sie anfasst (JavaScript, CSS oder beides) und wozu sie
> da ist. Die Begriffe *Selektor*, *Marker*, *Hook* und *Modifier* sind in
> `info_state_rendering.md` erklärt. Zeilenangaben beziehen sich auf den Stand von
> `startgeruest/index.html` vom 2026-11-13 — bei größeren Änderungen am Gerüst neu
> abgleichen.
>
> **Gliederung:** erst, was JavaScript tatsächlich anfasst (1–2), dann reine Optik
> (3–4) — Bootstrap zuletzt, weil dort nichts Neues passiert, das nicht auch in der
> offiziellen Bootstrap-Dokumentation steht.

## 1. Zugriffspunkte für JavaScript

### 1.1 Marker-Klasse

Eine Klasse **ohne eigene CSS-Regel**, die nur als Erkennungszeichen dient:

| Klasse | Fundstelle(n) | Aufgabe / Ziel |
|---|---|---|
| `app-panel` | 35, 47, 55, 70, 113, 155, 195 (alle elf Zustände) | Ansatzpunkt für `document.querySelectorAll(".app-panel")` in `showPanel()` (AP2) — genau eines ohne `d-none` |

### 1.2 `id`-Hooks (`getElementById`)

Jede `id` ist pro Seite eindeutig — anders als eine Klasse, die auf vielen Elementen
gleichzeitig sitzen kann. Das macht `id` zum Standard-Hook für **einzelne** Elemente.

| `id` | Element | Fundstelle(n) | Aufgabe / Ziel |
|---|---|---|---|
| `stepper` | `<ol>` | 19 | Basis für `document.querySelectorAll("#stepper .stepper-step")` in `updateStepper()` (AP2) |
| `document-list` | `<div>` | 62 | Container, den `renderDokumentliste()` leert und neu befüllt (AP3) |
| `retry-catalog-button` | `<button>` | 51 | löst beim Klick erneut `ladeDokumentkatalog()` aus (AP3) |
| `document-selection-error` | `<div>` | 58 | Fehlermeldung „mindestens ein Dokument" — Sichtbarkeit über `classList.toggle("d-none", …)` (AP3) |
| `form-step-1`, `form-step-2`, `form-step-3`, `form-step-4` | `<form>` | 55, 70, 113, 155 | je ein eigenständiges Formular — Basis der vier `submit`-Handler (`stepOneForm` … `stepFourForm`, AP1–AP4) |
| `membership-yes`, `membership-no` | `<input type="radio">` | 95, 99 | Radio-Paar „Mitgliedschaft"; Verknüpfung zum Label über `<label for="…">`, nicht über JS |
| `member-id-field` | `<input type="hidden">` | 104 | Platzhalter für `member_id` — Erweiterung E1, bisher ungenutzt |
| `first-name-field`, `last-name-field`, `street-address-field`, `postal-code-field`, `city-field` | `<input>` | 119, 124, 129, 135, 140 | die fünf Adressfelder in Schritt 3 — einzeln über `element.value` (z. B. `postalCodeField` in AP1) oder gemeinsam über `FormData`/`Object.fromEntries` gelesen (AP2) |
| `summary-documents`, `summary-delivery` | `<ul>`, `<p>` | 162, 169 | Zusammenfassung in Schritt 4 — aus dem State gerendert (AP2) |
| `privacy-area` | `<div>` | 178 | Datenschutz-Fläche — Inhalt und Bedingung vor dem Absenden sind Ihr Auftrag (A3), bewusst **ohne** Hook auf ein konkretes Eingabeelement |
| `sending-notice`, `submit-error` | `<div>` | 185, 186 | Status- bzw. Fehlermeldung beim Senden (AP4) |
| `submit-order-button` | `<button>` | 190 | wird während des Sendens über `submitButton.disabled = true` gesperrt — Schutz gegen Doppelversand (AP4) |
| `confirmation-order-number`, `confirmation-documents-heading`, `confirmation-documents` | `<p>`, `<h2>`, `<ul>` | 200, 206, 207 | werden erst nach einer erfolgreichen Bestellung (201) befüllt (AP4) |
| `new-order-button` | `<button>` | 210 | startet eine neue Bestellung — setzt den State zurück und rendert wieder Schritt 1 (AP4) |

### 1.3 `data-*`-Hooks

Anders als `id` dürfen Daten-Attribute auf **mehreren** Elementen gleichzeitig stehen
und tragen selbst einen Wert, den JavaScript über `element.dataset.*` oder als
CSS-Attributselektor (`[data-panel="…"]`) auswertet.

| Attribut | Werte | Fundstelle(n) | Aufgabe / Ziel |
|---|---|---|---|
| `data-panel` | `catalog-loading`, `catalog-error`, `step-1`, `step-2`, `step-3`, `step-4`, `confirmation` | 35, 47, 55, 70, 113, 155, 195 | zusammen mit dem Marker `app-panel` das eigentliche Umschaltziel von `showPanel()` (AP2) — der Wert entscheidet, welches Panel sichtbar wird |
| `data-step` | `1`–`4` | 20, 23, 26, 29 | ordnet in der Schrittanzeige jedes `<li>` einem `state.step`-Wert zu (`updateStepper()`, AP2) |
| `data-back-to` | `1`–`3` | 107, 149, 189 | Zielschritt der jeweiligen „Zurück"-Schaltfläche, gelesen über `button.dataset.backTo` (AP2) |

> **Sonderfall `name`:** streng genommen **kein** Selektor für einzelne Elemente,
> sondern der Formular-**Feldname** für `FormData`/`Object.fromEntries` (`delivery`,
> `membership`, `member_id`, `first_name`, `last_name`, `street_address`,
> `postal_code`, `city` — identisch mit den Feldnamen aus `docs/api_spezifikation.md`).
> **Eine Ausnahme:** `document_ids` wird in AP3 zusätzlich als echter
> Attribut-Selektor genutzt (`input[name="document_ids"]:checked`) — die zugehörigen
> Checkboxen stehen noch nicht im statischen HTML, sie entstehen erst dynamisch beim
> Rendern des Katalogs.

## 2. Zur Laufzeit umgeschaltete Klassen

Klassen, die schon im statischen HTML eine Optik haben, aber **zusätzlich** von
JavaScript gesetzt oder entfernt werden — die Brücke zwischen Abschnitt 1 und reiner
Optik (Abschnitt 3–4).

| Klasse | Herkunft | Ausgelöst durch | Fundstelle(n) | Aufgabe / Ziel |
|---|---|---|---|---|
| `is-active` (Modifier) | eigen | `updateStepper()` (AP2) | 20 — statisch als Startzustand gesetzt (Schritt 1 aktiv), danach verschoben | markiert den gerade aktiven Schritt |
| `is-done` (Modifier) | eigen | `updateStepper()` (AP2) | **nicht im statischen HTML** — nur in `style.css` definiert | markiert einen bereits abgeschlossenen Schritt |
| `d-none` | Bootstrap | `showPanel()` bzw. die jeweilige `classList.toggle`-Stelle (AP2–AP4) | 47, 55, 58, 70, 113, 155, 185, 186, 195 | versteckt Panels/Meldungen, bis JavaScript sie einblendet |
| `was-validated` | Bootstrap | `classList.add("was-validated")` im `submit`-Handler (AP1) | **nicht im statischen HTML** | schaltet `:invalid`/`:valid` scharf und macht `.invalid-feedback` sichtbar (Details: [`info_bootstrap_validierung.md`](../docs/infodokumente/info_bootstrap_validierung.md)) |

## 3. Eigene Gestaltung (CSS, definiert in `startgeruest/css/style.css`)

Reine Optik, nie von JavaScript berührt — dafür hat Bootstrap keine eigene Komponente.

| Klasse | Fundstelle(n) | Aufgabe / Ziel |
|---|---|---|
| `stepper` | 19 (`<ol id="stepper">`) | Flex-Container für die vier Schrittanzeigen oben |
| `stepper-step` | 20, 23, 26, 29 (je ein `<li>`) | ein einzelner Schritt-Eintrag (Zahl + Beschriftung), Basis für die Modifier aus Abschnitt 2 |
| `stepper-number` | 21, 24, 27, 30 | die runde Zahl im Kreis je Schritt |
| `stepper-label` | 21, 24, 27, 30 | die Textbeschriftung unter der Zahl |

## 4. Bootstrap (gegeben)

Reine Optik, vollständig in der offiziellen Bootstrap-Dokumentation nachschlagbar —
hier nur der Bezug zu dieser Seite.

### 4.1 Layout, Abstand und Flexbox (Utilities)

| Klasse | Fundstelle(n) | Aufgabe / Ziel |
|---|---|---|
| `container` | 17 | zentrierte, responsive Seitenbreite für `<main>` |
| `row` | 132 | Grid-Zeile für PLZ/Ort nebeneinander |
| `col-4` | 133 | Spaltenbreite PLZ (4 von 12) |
| `col-8` | 41 (Placeholder-Breite, **kein** Grid-Kontext), 138 (Spaltenbreite Ort, **im** Grid-Kontext) | dieselbe Klasse, zwei verschiedene Rollen |
| `col-7` / `col-5` | 39 (`col-7`), 40 (`col-5`) | Breite der Lade-Platzhalterbalken in Zwölfteln, kein Grid-Kontext |
| `d-flex` | 63, 106, 148, 188 | Buttons in der Fußzeile jeder Fassade nebeneinander anordnen |
| `justify-content-between` | 63, 106, 148, 188 | „Zurück" links, „Weiter"/„Absenden" rechts |
| `px-3`, `py-2` | 12 | Innenabstand des Kopfbereichs |
| `py-4` | 17 | vertikaler Außenabstand von `<main>` |
| `mb-0` | 162, 169, 200, 207 | kein Abstand nach unten (letztes Element in einer Card) |
| `mb-3` | 38, 62, 72, 91, 117, 122, 127, 132, 158, 165, 178, 197, 203 | Standard-Abstand nach unten zwischen Blöcken |
| `mb-4` | 19 | Abstand zwischen Stepper und erstem Panel |
| `me-2` | 74, 78 | Abstand rechts neben den Bereitstellungs-Radios |

### 4.2 Typografie (Utilities)

| Klasse | Fundstelle(n) | Aufgabe / Ziel |
|---|---|---|
| `h5` | 36, 56, 71, 114, 156, 196 | Überschriftengröße je Panel, ohne die `<h1>`–`<h6>`-Hierarchie zu erzwingen |
| `h6` | 93, 160, 167, 180, 199, 206 | kleinere Überschriftengröße innerhalb einer Card |
| `fw-semibold` | 13 | Schriftgewicht „vdv.NRW" im Kopfbereich |
| `text-muted` | 14, 57, 115, 144 | abgeschwächte Textfarbe für Nebeninformationen |
| `small` | 57, 115, 144 | kleinere Schriftgröße für Hinweistexte |

### 4.3 Komponenten: Card, Liste, Alert, Button

| Klasse | Fundstelle(n) | Aufgabe / Ziel |
|---|---|---|
| `card` | 91, 158, 165, 178, 197, 203 | gerahmter Kasten (Mitgliedschaft, Zusammenfassung, Datenschutz, Bestätigung) |
| `card-body` | 92, 159, 166, 179, 198, 204 | Innenabstand innerhalb der Card |
| `card-title` | 93, 160, 167, 180, 199, 206 | Titelzeile innerhalb der Card |
| `list-group` | 38, 62, 72 | Rahmen/Abstände für eine Liste gleichartiger Einträge |
| `list-group-item` | 39, 40, 41 (Platzhalter), 73, 77 (Bereitstellungs-Radios) | einzelner Listeneintrag |
| `list-unstyled` | 162, 207 | entfernt die Standard-Listenpunkte (Zusammenfassung, Bestätigung) |
| `placeholder-glow` | 37 | Shimmer-Animation während „Katalog wird geladen" |
| `placeholder` | 39, 40, 41 | einzelner Platzhalterbalken innerhalb des Shimmer-Effekts |
| `alert` | 48, 58, 185, 186 | Basis-Hinweisbox |
| `alert-danger` | 48, 58, 186 | rote Fehlerfarbe (Katalogfehler, fehlende Auswahl, Sendefehler) |
| `alert-info` | 185 | blaue Hinweisfarbe („Bestellung wird gesendet …") |
| `btn` | 51, 65, 107, 108, 149, 150, 189, 190, 210 | Basis-Button-Stil |
| `btn-primary` | 65, 108, 150, 190 | hervorgehobener Haupt-Button („Weiter", „Bestellung absenden") |
| `btn-outline-secondary` | 51, 107, 149, 189, 210 | zurückhaltender Button („Zurück", „Erneut versuchen", „Neue Bestellung") |
| `border-bottom` | 12 | untere Trennlinie unter dem Kopfbereich |
| `bg-light` | 12 | heller Hintergrund im Kopfbereich |

### 4.4 Formulare und Validierungsoptik

| Klasse | Fundstelle(n) | Aufgabe / Ziel |
|---|---|---|
| `form-label` | 118, 123, 128, 134, 139 | Beschriftung eines Eingabefelds |
| `form-control` | 119, 124, 129, 135, 140 | gestyltes Texteingabefeld — Basis, auf der die Validierungsoptik aufbaut (Ziel der `:invalid`-Pseudoklasse, siehe unten) |
| `form-check` | 94, 98 | Wrapper um Radio/Checkbox + zugehöriges Label |
| `form-check-input` | 74, 78, 95, 99 | gestyltes Radio-/Checkbox-Eingabeelement |
| `form-check-label` | 96, 100 | Label neben Radio/Checkbox |
| `invalid-feedback` | 120, 125, 130, 136, 141 | die rote Fehlermeldung am jeweiligen Feld — per Voreinstellung `display: none`, erst sichtbar in Kombination mit `was-validated` und `:invalid` (Abschnitt 2, [`info_bootstrap_validierung.md`](../docs/infodokumente/info_bootstrap_validierung.md)) |
