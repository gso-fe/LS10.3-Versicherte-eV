# Infodokument: Kommunikation mit der API — REST, `fetch` und Statuscodes

> **Ziel:** verstehen, was beim Senden einer Anfrage tatsächlich passiert —
> Methode, Statuscode, Request-/Response-Body — bevor Sie in AP3/AP4 die ersten
> eigenen `fetch`-Aufrufe schreiben.

## 1. JavaScript wartet, ohne zu blockieren

Python-Code, den Sie bisher kennen, läuft von oben nach unten durch — jede Zeile
wartet auf die vorherige. Im Browser wäre das für Netzwerk-Anfragen unpraktisch:
Die Seite müsste stillstehen, bis die Antwort da ist. `fetch(...)` liefert deshalb
**sofort** ein Promise zurück; das eigentliche Ergebnis kommt **später** an.
`await` lässt Ihren Code darauf warten, ohne die Seite zu blockieren:

```javascript
const response = await fetch("http://127.0.0.1:8000/documents/");
// … läuft erst weiter, wenn die Antwort da ist — die Seite bleibt bedienbar
```

> **Tellerrand — `fetch` vs. Python `requests`:** `requests.get(url)` blockiert das
> Python-Programm, bis die Antwort da ist — genau das soll der Browser vermeiden.
> `async`/`await` ist die JavaScript-Syntax dafür, trotzdem wie gewohnt Zeile für
> Zeile zu lesen und zu schreiben, ohne die Seite einfrieren zu lassen.

## 2. HTTP live am Network-Tab

Gemeinsam live — Backend-Server läuft bereits (`docs/howto-troubleshooting/howto_backend.md`), DevTools
offen, **Network-Tab** sichtbar. Das Frontend aus `startgeruest/` wird hier **noch
nicht** gebraucht; die drei Schritte laufen über den Browser selbst und über Swagger.

**1. Eine `GET`-Anfrage lesen.** `http://127.0.0.1:8000/documents/` in die Adresszeile
eingeben — die Seite zeigt den Dokumentkatalog als JSON. Im Network-Tab die
entstandene Zeile anklicken:

- **Headers:** Methode `GET`, Statuscode `200`, Response-Header
  `content-type: application/json`.
- **Response:** derselbe Inhalt, jetzt lesbar aufbereitet.

**2. Eine `POST`-Anfrage lesen.** `http://127.0.0.1:8000/docs` öffnen (Swagger) →
`POST /subscribers/` aufklappen → **„Try it out"** → das vorgegebene Beispiel
unverändert mit **„Execute"** senden. Im Network-Tab die neue Zeile (`subscribers/`,
Methode `POST`) anklicken:

- **Request:** Header `content-type: application/json`, darunter der
  **Request-Body** — genau das, was Swagger gesendet hat.
- **Response:** Statuscode `201`, Response-Body mit Bestellnummer.

**3. Einen Fehler absichtlich erzeugen.** Im selben Swagger-Formular `document_ids`
auf `[]` setzen und erneut **„Execute"**. Statuscode jetzt `422`, `detail` im
Response-Body eine **Liste** — genau die Form, die `docs/api_spezifikation.md`
beschreibt und die die Arbeitspakete später auswerten.

## 3. Begriffe, die dabei fallen

| Begriff | Bedeutung hier |
|---|---|
| Ressource | was eine URL adressiert, z. B. „die Dokumente" (`/documents/`) |
| Methode | was mit der Ressource geschehen soll — `GET` lesen, `POST` anlegen |
| Statuscode | Kurzantwort, ob/wie es geklappt hat (`200`, `201`, `422`, …) |
| JSON | das Datenformat von Request- und Response-Body |
| REST | der Architekturstil dieser Schnittstelle: Ressourcen über URLs, Methoden als Verben |
| Swagger / OpenAPI | die interaktive Dokumentation, die `server/main.py` automatisch erzeugt (`/docs`) |

## 4. `fetch` wirft bei 4xx/5xx nichts

Die größte Falle beim eigenen Code: Ein `404` oder `422` erzeugt **keine**
Exception — `response.ok` bzw. `response.status` muss aktiv geprüft werden,
**bevor** `response.json()` gelesen wird. `catch` fängt nur Netz- und
CORS-Fehler, keine Fehlerstatuscodes.

```javascript
const response = await fetch(url, { method: "POST", body: JSON.stringify(data) });
if (!response.ok) {
  // 4xx/5xx auswerten — kein catch, keine Exception
}
```

CORS kommt hier **bewusst noch nicht vor** — das wird erst zum Thema, sobald das
eigene Frontend (anderer Origin) selbst `fetch`-Aufrufe macht
(`docs/howto-troubleshooting/howto_setup.md`, `docs/api_spezifikation.md#cors`).

> **HTTP ist in dieser Einheit Lerngegenstand**, nicht Voraussetzung.
> **In der Klausur kommt es nicht vor** — auch nicht als Theorie.

## 5. Wo das in dieser Einheit auftaucht

| Schritt | Wo | Zweck |
|---|---|---|
| `GET /documents/` | AP3 | Dokumentkatalog laden, Lade-/Leer-/Fehlerzustand |
| `POST /subscribers/` | AP4 | Bestellung absenden, Statuscodes auswerten |
| `response.ok`-Prüfung | AP3, AP4 | 4xx/5xx erkennen, bevor der Body gelesen wird |

## 6. Optionaler Exkurs: JS-Werkstatt

> **Freiwillig.** Wer den kompletten Rundlauf einmal an einer kleinen, fertigen
> Anwendung nachvollziehen möchte, bevor es in den Arbeitspaketen ernst wird — in
> Eigenarbeit, außerhalb der gemeinsamen Zeit.

Repository `LS10.3-JS-CaseStudy-Werkstatt`: eine **Besprechungsraum-Buchung** mit
echtem lokalem Server (Flask). Sie zeigt genau den Ablauf, den Sie später selbst
bauen — Formular, `submit`-Event, Validierung, `fetch` mit `GET` und `POST`,
Antwort auswerten, Rückmeldung im DOM —, an einem neutralen Szenario:

- **`HOWTO.md`** — Installation und Start (Python, `pip install -r requirements.txt`,
  `python server.py`), danach im Browser `http://127.0.0.1:5000/`.
- **`ablauf.md`** — geführter Lesefluss durch den gesamten Code, Schritt für
  Schritt entlang eines Sequenzdiagramms; jeder Codeausschnitt ist wörtlich aus der
  laufenden Anwendung kopiert.

Zwei Unterschiede zu dieser Einheit, damit nichts verwirrt: Die Werkstatt läuft auf
Port **5000** (stört den Backend-Server dieser Einheit auf Port 8000 nicht), und ihr
Fehlerformat ist einfacher (`{"error": …, "field": …}` statt `detail` als Liste).
Die Konzepte — `GET`/`POST`, `await`, `response.ok` selbst prüfen — sind dieselben.

## 7. Zum Nachschlagen

Der verbindliche Vertrag für Felder, Endpunkte und Statuscodes steht in
[`docs/api_spezifikation.md`](../api_spezifikation.md). Was ein `fetch`-Aufruf im
State ändert und wie daraus neues Markup wird:
[`info_state_rendering.md`](info_state_rendering.md). Wie aus der
Server-Antwort tatsächlich neue Elemente auf der Seite entstehen (`createElement`
statt `innerHTML`): [`info_dom_zugriff.md`](info_dom_zugriff.md).
