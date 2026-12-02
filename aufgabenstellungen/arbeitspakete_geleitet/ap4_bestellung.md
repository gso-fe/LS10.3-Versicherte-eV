# AP4 – POST: Bestellung absenden

**Ziel:** Bestellung als JSON senden, Antwort auswerten, Doppelversand verhindern
(/FA60/, /FA70/, `docs/api_spezifikation.md#post-subscribers`).

## Geleitete Fassung

### Schritt 1 — Body aus dem State zusammenbauen

Nur die Felder mitschicken, die die Schnittstelle für die gewählte
Bereitstellungsart erwartet (Datenminimierung: beim Download lehnt die API
Name/Anschrift mit 422 ab):

```javascript
function erstelleBestellung() {
  const bestellung = {
    document_ids: state.selectedDocumentIds,
    delivery: state.delivery,
  };

  if (state.delivery === "mail") {
    Object.assign(bestellung, state.address); // first_name, last_name, street_address, …
  }
  // TODO Erweiterung E1: member_id nur mitschicken, wenn als Mitglied bestellt wurde

  return bestellung;
}
```

### Schritt 2 — Senden, mit Sperre gegen Doppelversand

Erst `checkValidity()` — das ist der Haken zu Ihrer Datenschutz-Fläche aus A3: Ohne
diese Prüfung bliebe eine dort ergänzte Pflicht-Checkbox wirkungslos, das Formular
würde trotzdem senden.

```javascript
const stepFourForm = document.getElementById("form-step-4");
const submitButton = document.getElementById("submit-order-button");
const sendingNotice = document.getElementById("sending-notice");
const submitError = document.getElementById("submit-error");

stepFourForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  stepFourForm.classList.add("was-validated"); // auch Ihre Datenschutz-Fläche (A3)

  if (!stepFourForm.checkValidity()) {
    return; // z. B. Datenschutz-Checkbox noch nicht gesetzt
  }

  submitButton.disabled = true; // Schaltfläche sperren — verhindert Doppelversand
  sendingNotice.classList.remove("d-none");
  submitError.classList.add("d-none");

  try {
    const response = await fetch("http://127.0.0.1:8000/subscribers/", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(erstelleBestellung()),
    });

    if (response.ok) {
      // 201
      const bestaetigung = await response.json();
      // TODO: Bestätigung rendern (#confirmation-order-number, #confirmation-documents,
      // je nach bestaetigung.delivery die Überschrift in #confirmation-documents-heading
      // anpassen), dann state.step = "confirmation"; render();
      return;
    }

    if (response.status === 422) {
      const fehler = await response.json();
      // TODO: fehler.detail durchgehen (jeder Eintrag hat .loc und .msg), je loc[1]
      // eine EIGENE deutsche Meldung in submitError anzeigen — msg NICHT direkt
      // anzeigen (teils englisch, für Entwickler*innen gedacht)
      return;
    }

    // TODO: anderer Statuscode (z. B. 5xx) — gleiche Behandlung wie unten im catch
  } catch (fehler) {
    submitError.textContent =
      "Die Bestellung konnte nicht gesendet werden. Bitte versuchen Sie es erneut.";
    submitError.classList.remove("d-none");
  } finally {
    submitButton.disabled = false;
    sendingNotice.classList.add("d-none");
  }
});
```

> **Kontrollfrage:** Was passiert, wenn `submitButton.disabled = true` fehlt und
> jemand bei langsamer Verbindung zweimal auf „Bestellung absenden" klickt — welche
> zwei Zeilen erscheinen im Network-Tab, und was macht der Server daraus (siehe
> `server/main.py`, `SUBSCRIBERS`)?

### Schritt 3 — Neue Bestellung ermöglichen

`#new-order-button` auf der Bestätigungsseite hat noch keinen Handler — ohne ihn
bleibt die Seite nach der ersten Bestellung hängen. Am robustesten: die Seite neu
laden — das setzt `state`, alle Formularfelder und den Dokumentkatalog gleichermaßen
zurück, ohne dass Sie jedes Feld einzeln auflisten müssen:

```javascript
document.getElementById("new-order-button").addEventListener("click", () => {
  window.location.reload();
});
```

> **Alternative ohne Reload:** `state` von Hand zurücksetzen
> (`state.selectedDocumentIds = []`, `state.delivery = null`, `state.step = 1`,
> `render()`). Dann bleiben Formularfelder (Checkboxen, Adresse) auf ihrem zuletzt
> eingetragenen Wert im DOM stehen, wenn Sie sie nicht zusätzlich per
> `stepOneForm.reset()` usw. löschen. Beides ist zulässig.

## Offene Fassung

Senden Sie die Bestellung inklusive sauberer Unterscheidung der Statuscodes (201 /
422 / Netzwerkfehler) und Doppelversand-Schutz. Pflicht: Eine 422-Antwort darf die
Eingaben **nicht** verwerfen — die Nutzerin/der Nutzer korrigiert nur das gemeldete
Feld. Pflicht zusätzlich: „Neue Bestellung" ermöglicht eine weitere Bestellung, ohne
dass die Seite von Hand neu geöffnet werden muss.

## Erwartetes Ergebnis (unabhängig von der Fassung)

Eine gültige Bestellung erzeugt 201 und die
Bestätigungsansicht mit Bestellnummer (und bei Download den Downloadlinks); eine
422-Antwort zeigt eine verständliche, deutsche Meldung, ohne die Eingaben zu
verwerfen; die Schaltfläche ist während des Sendens gesperrt, sodass kein
Doppelversand möglich ist. Über „Neue Bestellung" lässt sich mit einem Klick eine
weitere Bestellung aufgeben.

> **Hintergrund — Datenschutz im Body:** Was gesendet wird, entscheidet die
> Rechtsgrundlage — die freiwilligen Angaben gehen **nur** mit Einwilligung mit. Im
> Network-Tab ist das sichtbar und prüfbar.
