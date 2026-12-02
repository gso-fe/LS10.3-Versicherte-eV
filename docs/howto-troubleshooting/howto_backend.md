# Howto: Backend-Server lokal bereitstellen (FastAPI)

> **Ziel:** den vorbereiteten Service-Server in wenigen Minuten lokal zum Laufen
> bringen, damit Ihr Frontend eine echte Schnittstelle zum Reden hat.

Diese Einheit nutzt eine **fertig programmierte** REST-Schnittstelle (FastAPI, Python).
Sie **schreiben** diesen Code nicht — Backend-Programmierung gehört zur **Rot**-Stufe
der JS-Ampel (siehe [`arbeitspakete.md`](../../aufgabenstellungen/arbeitspakete_geleitet/arbeitspakete.md)). Sie **starten** den
Server nur, so wie Sie auch eine fertige Bibliothek einbinden, ohne ihren Quellcode zu
lesen. Was die Schnittstelle genau anbietet, steht in
[`api_spezifikation.md`](../api_spezifikation.md) und — sobald der Server läuft — unter
`/docs` (Swagger).

## 1. Was Sie brauchen

- **Python 3.10 oder neuer** (getestet mit 3.12). Prüfen in einem Terminal:

  ```bash
  python --version
  ```

  Meldet das Terminal den Befehl nicht (`'python' is not recognized…` bzw.
  `command not found`), ist Python nicht installiert oder nicht im `PATH`.
  Installation: <https://www.python.org/downloads/> — beim Windows-Installer den
  Haken **„Add python.exe to PATH"** setzen.
- **VS Code** mit der **Python-Erweiterung** (Microsoft, `ms-python.python`) —
  Extensions-Ansicht (`Strg`+`Umschalt`+`X`), danach nach „Python" suchen und
  installieren.
- Die Dateien `server/main.py` und `server/requirements.txt` aus dem Material.

## 2. Projektordner in VS Code öffnen

Öffnen Sie den Ordner `server/` (nicht nur die Datei `main.py`) über
**Datei → Ordner öffnen…**, damit VS Code das integrierte Terminal im richtigen
Verzeichnis startet.

## 3. Virtuelle Umgebung anlegen

Eine **virtuelle Umgebung** (`venv`) hält die Pakete dieses Projekts von anderen
Python-Projekten auf Ihrem Rechner getrennt. Im VS-Code-Terminal
(**Terminal → Neues Terminal**):

```bash
python -m venv .venv
```

**Aktivieren** — Windows (PowerShell, das Standard-Terminal in VS Code):

```powershell
.venv\Scripts\Activate.ps1
```

**Aktivieren** — Windows (`cmd.exe`):

```cmd
.venv\Scripts\activate.bat
```

**Aktivieren** — Linux/macOS:

```bash
source .venv/bin/activate
```

Aktiv ist die Umgebung, wenn der Prompt mit `(.venv)` beginnt. VS Code fragt nach dem
Anlegen meist von selbst, ob es diese Umgebung als **Interpreter** für den Ordner
verwenden soll — mit „Yes"/„Ja" bestätigen. Manuell geht das über die Befehlspalette
(`Strg`+`Umschalt`+`P`) → **„Python: Select Interpreter"** → den Eintrag mit `.venv`
wählen.

> **PowerShell blockiert das Aktivierungsskript?** Meldung „… cannot be loaded
> because running scripts is disabled…" → einmalig in diesem Terminal:
> `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned`, danach die
> Aktivierung wiederholen.

## 4. Pakete installieren

Mit **aktivierter** virtueller Umgebung:

```bash
pip install -r requirements.txt
```

Das installiert **FastAPI** (das Framework), **Uvicorn** (der Webserver, der FastAPI
ausführt) und **Pydantic** (Validierung der Daten) in genau der Version, die
`server/main.py` voraussetzt.

## 5. Server starten

```bash
uvicorn main:app --reload
```

- `main` ist der Dateiname `main.py` ohne Endung, `app` die `FastAPI`-Instanz darin.
- `--reload` startet den Server bei Codeänderungen neu — für diesen Server unkritisch,
  da Sie ihn nicht bearbeiten; schadet aber nicht.

Das Terminal zeigt etwas wie:

```text
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

Der Server läuft jetzt — **das Terminal bleibt offen**, solange Sie ihn nutzen.
Beenden: `Strg`+`C`.

## 6. Prüfen, ob der Server läuft

Im Browser öffnen:

| Adresse | Zeigt |
|---|---|
| `http://127.0.0.1:8000/` | kurzer Hinweistext |
| `http://127.0.0.1:8000/docs` | **Swagger-Oberfläche** — alle Endpunkte, zum Ausprobieren direkt im Browser |
| `http://127.0.0.1:8000/redoc` | dieselbe Spezifikation, andere Darstellung |

Erscheint die Swagger-Seite mit den Endpunkten aus
[`api_spezifikation.md`](../api_spezifikation.md), ist der Server betriebsbereit.

## 7. Zusammenspiel mit Ihrem Frontend

Frontend und Backend laufen als **zwei getrennte lokale Server** gleichzeitig:

| | Port (Beispiel) | gestartet mit |
|---|---|---|
| Frontend (Ihr HTML/CSS/JS) | `5500` | Live Server bzw. `python -m http.server` (siehe [`howto_setup.md`](howto_setup.md)) |
| Backend (diese API) | `8000` | `uvicorn main:app --reload` (dieses Howto) |

In Ihrem JavaScript zeigt die Basis-URL der Fetch-Aufrufe auf `http://127.0.0.1:8000`
(siehe [`api_spezifikation.md`](../api_spezifikation.md)). Beide Server bleiben **die
ganze Arbeitssitzung über** offen — zwei Terminals in VS Code, oder zwei
Terminal-Fenster.

> **Warum ist das trotz „beides lokal" ein CORS-Thema?** Unterschiedliche Ports gelten
> für den Browser als unterschiedliche **Origins** — genauso wie unterschiedliche
> Domains. Die Schnittstelle gibt deshalb serverseitig `localhost`/`127.0.0.1` mit
> **beliebigem** Port frei (Details:
> [`api_spezifikation.md`, Abschnitt „CORS"](../api_spezifikation.md#cors)).

## 8. Am nächsten Tag weiterarbeiten

Die virtuelle Umgebung bleibt auf der Festplatte — nicht erneut anlegen, nur erneut
**aktivieren** (Schritt 3) und dann **starten** (Schritt 5). `pip install` ist nur
einmalig nach Schritt 3 nötig, nicht bei jedem Start.

## 9. Wenn nichts geht

| Symptom | Wahrscheinliche Ursache |
|---|---|
| `'python' is not recognized…` / `command not found: python` | Python nicht installiert oder nicht im `PATH` — Installation wiederholen, Haken „Add to PATH" setzen |
| `ModuleNotFoundError: No module named 'fastapi'` | virtuelle Umgebung nicht aktiviert oder `pip install -r requirements.txt` noch nicht ausgeführt |
| `ERROR: … address already in use` bzw. `[Errno 10048]` | Port `8000` ist belegt (z. B. ein zweiter `uvicorn`-Lauf) — anderen Port starten: `uvicorn main:app --reload --port 8001`; dann auch die Basis-URL im Frontend auf `:8001` ändern |
| Fetch im Frontend: „Failed to fetch" / Netzwerkfehler | der Server läuft nicht (Terminal geschlossen?) — Schritt 5 erneut ausführen |
| Fetch im Frontend: „blocked by CORS policy" | Frontend läuft nicht über einen lokalen Webserver, sondern als `file://` — siehe [`howto_setup.md`](howto_setup.md), Abschnitt 3 |
| `GET /members/11112` liefert 404 „Member not found" | Server wurde neu gestartet — die Beispieldaten liegen nur im Arbeitsspeicher und sind nach jedem Neustart wieder da (kein Datenverlust, aber auch keine Dauerhaftigkeit) |
| PowerShell: „… running scripts is disabled …" | siehe Hinweis in Schritt 3 (`Set-ExecutionPolicy`) |

## Weiterführende Dokumentation

- **FastAPI** (das Framework, in dem `main.py` geschrieben ist):
  <https://fastapi.tiangolo.com/> — insbesondere das Tutorial „First Steps"
  (<https://fastapi.tiangolo.com/tutorial/first-steps/>), falls Sie verstehen
  möchten, *wie* die Schnittstelle intern aufgebaut ist (freiwillig, keine Aufgabe
  dieser Einheit).
- **Uvicorn** (der Webserver, der FastAPI tatsächlich ausführt):
  <https://www.uvicorn.org/>
- **Interaktive Swagger-Dokumentation Ihres laufenden Servers:**
  `http://127.0.0.1:8000/docs`
