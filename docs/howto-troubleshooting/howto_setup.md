# Howto: Setup — Arbeitsumgebung für LS10.3

> **Ziel:** in unter 15 Minuten arbeitsfähig. Kein npm, kein Build-Schritt — die
> Dateien laufen direkt im Browser.

## 1. Was Sie brauchen

- **Einen modernen Browser** mit DevTools (Konsole **und** Network-Tab).
- **VS Code** mit der Erweiterung **Live Server** (Autor Ritwick Dey,
  Erweiterungs-ID `ritwickdey.LiveServer`) — oder Python für den eingebauten
  Webserver.
- **git** (optional) zum Holen des Materials.
- **Python 3** für den lokalen Backend-Server (FastAPI) — Installation und Start:
  [`howto_backend.md`](howto_backend.md).

## 2. Das Material holen

Sie bekommen einen **bereinigten Schülerstand** (erzeugt aus dem Arbeits-Repo der
Lehrkraft über `scripts/make-schuelerstand` — keine Lehrer-only-Dateien darin), auf
einem der beiden folgenden Wege:

- **Git-Repository klonen** (empfohlen, wenn Sie mit `git` vertraut sind):

  ```bash
  git clone https://github.com/gso-fe/LS10.3-Versicherte-eV.git
  ```

- **ZIP herunterladen:** Auf der Repo-Seite **Code → Download ZIP**, anschließend
  entpacken.

Beide Wege liefern denselben Ordner mit der Struktur aus diesem Howto
(`startgeruest/`, `aufgabenstellungen/`, `docs/`, `modelle/`, `server/`, …).

## 3. Lokalen Webserver starten — und warum

Ein **Doppelklick auf die HTML-Datei** öffnet sie als `file://`. Das genügt für reines
HTML und CSS, **nicht aber, sobald Daten von der Schnittstelle geladen werden**: Der
Browser meldet für `file://` die Herkunft `null`, und die Schnittstelle gibt nur Seiten
von `http://localhost` und `http://127.0.0.1` frei. Die Anfrage scheitert dann mit einer
Meldung über **CORS** — sie sieht aus wie ein Fehler in Ihrem Code, ist aber keiner.
Was CORS ist, steht in der [API-Spezifikation](../api_spezifikation.md#cors).

**Mit VS Code (Erweiterung Live Server):** Rechtsklick auf `startgeruest/index.html`
im Explorer → **„Open with Live Server"** — oder, sobald eine `.html`-Datei geöffnet
ist, der Button **„Go Live"** unten rechts in der Statusleiste. Live Server öffnet die
Seite automatisch im Browser, **Standardport 5500** — deshalb nennen die Beispiele in
diesem Material durchgängig `:5500` fürs Frontend.

**Mit Python:**

```bash
python -m http.server 8000
```

Danach im Browser `http://localhost:8000/…` öffnen — **nicht** die Datei doppelklicken.

> **Verwechslungsgefahr beim Port:** `python -m http.server 8000` belegt denselben
> Port, auf dem standardmäßig auch der Backend-Server läuft ([`howto_backend.md`](howto_backend.md)).
> Nutzen Sie für das Frontend einen anderen Port, z. B. `python -m http.server 5500`.

## 4. Bootstrap

Liegt bereits **vendored** in `startgeruest/vendor/` (Fassung 5.3.8, Paket „Compiled
CSS and JS") — nichts herunterladen, nichts selbst ablegen. `index.html` bindet die
Dateien direkt relativ ein.

## 5. DevTools

Öffnen: `F12` oder Rechtsklick auf die Seite → **„Untersuchen"**.

- **Konsole:** zeigt Fehlermeldungen (rot) und eigene `console.log(...)`-Ausgaben.
- **Network-Tab:** das **wichtigste Werkzeug dieser Einheit** — jede `fetch`-Anfrage
  erscheint hier als Zeile. Anklicken zeigt **Request** (Methode, Header, bei `POST`
  der Body), **Response** (Statuscode, Header, Body) und **Timing**. Bei vielen Zeilen
  hilft der Filter **„Fetch/XHR"**.

Der gemeinsame Einstieg ([`info_fetch_api.md`](../infodokumente/info_fetch_api.md)) führt den
Network-Tab an einem Beispiel vor — hier nur zum Nachschlagen.

## 6. Wenn nichts geht

| Symptom | Wahrscheinliche Ursache |
|---|---|
| Seite ungestylt | `startgeruest/` nicht vollständig kopiert — `vendor/css/bootstrap.min.css` fehlt oder liegt am falschen Pfad |
| „blocked by CORS policy", „origin 'null'" | Seite per Doppelklick als `file://` geöffnet — über den lokalen Webserver öffnen (Abschnitt 3) |
| „blocked by CORS policy", aber Adresse beginnt mit `http://` | Seite läuft nicht unter `localhost` oder `127.0.0.1` — die Adresse im Browser prüfen |
| Anfrage bleibt hängen / „Failed to fetch" | Backend-Server läuft nicht — siehe [`howto_backend.md`](howto_backend.md), Abschnitt „Wenn nichts geht" |
| 422 statt 201 | Pflichtfeld fehlt, falsch benannt oder (beim Download) zusätzlich mitgeschickt — Response-Body im Network-Tab ansehen: `detail` ist eine Liste, `loc` nennt das betroffene Feld (Details: [`api_spezifikation.md`](../api_spezifikation.md#post-subscribers)) |
