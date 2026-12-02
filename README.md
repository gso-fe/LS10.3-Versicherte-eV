# Bestellprozess vdv.NRW (LF10a · LS10.3)

Ein mehrschrittiger, formular­gestützter Bestellprozess für Informationsmaterial,
umgesetzt mit **HTML, CSS und Vanilla-JavaScript** gegen eine REST-Schnittstelle.
Dazu: Datenschutz beim Absenden und die Wirtschaftlichkeit des digitalisierten
Geschäftsprozesses.

Eine Aufgabe für alle, **offene Rampe** (Grundniveau → Erweitert → Experten): Der
Sockel ist Pflicht, nach oben ist offen. Das Niveau ist ein **Ergebnis**, keine
Anmeldung.

## Fahrplan

| Phase | Ziel | Pflichtdokumente | Vertiefung / Nachschlagewerk |
|---|---|---|---|
| **Setup** | Material holen, lokalen Server starten | — | [`docs/howto-troubleshooting/howto_setup.md`](docs/howto-troubleshooting/howto_setup.md), [`docs/howto-troubleshooting/howto_backend.md`](docs/howto-troubleshooting/howto_backend.md) |
| **A — Einstieg** | HTTP am Network-Tab, `fetch` und Statuscodes | [`docs/infodokumente/info_fetch_api.md`](docs/infodokumente/info_fetch_api.md) | — |
| **B1 — Auftrag** | Kundenauftrag verstehen | [`aufgabenstellungen/kundenauftrag.md`](aufgabenstellungen/kundenauftrag.md), [`pflichtenheft.md`](aufgabenstellungen/pflichtenheft.md), `modelle/*.png` | — |
| **B2 — Wirtschaftlichkeit** | Ist/Soll vergleichen, Investition und Amortisation berechnen | [`aufgabenstellungen/zahlenblatt.md`](aufgabenstellungen/zahlenblatt.md) + `zahlenblatt_investition.xlsx` | `modelle/aktivitaet/*.png` |
| **B3 — AP1** Formular & Validierung | DOM-Zugriff, Ereignisverarbeitung, Validierung | [`aufgabenstellungen/arbeitspakete_geleitet/ap1_formular-validierung.md`](aufgabenstellungen/arbeitspakete_geleitet/ap1_formular-validierung.md), `startgeruest/` | `docs/infodokumente/info_dom_zugriff.md`, `docs/infodokumente/info_ereignisverarbeitung.md`, `docs/infodokumente/info_bootstrap_validierung.md`, `hilfestellungen/referenz_selektoren-startgeruest.md` |
| **B4 — AP2** State & Stepper | State und Rendern aus dem State | [`ap2_state-stepper.md`](aufgabenstellungen/arbeitspakete_geleitet/ap2_state-stepper.md) | `docs/infodokumente/info_state_rendering.md` |
| **B5 — AP3** GET Dokumentkatalog | Kommunikation mit der API | [`ap3_dokumentkatalog.md`](aufgabenstellungen/arbeitspakete_geleitet/ap3_dokumentkatalog.md) | `docs/api_spezifikation.md`, `docs/infodokumente/info_fetch_api.md` |
| **B6 — AP4** POST Bestellung | Kommunikation mit der API, Datenschutz | [`ap4_bestellung.md`](aufgabenstellungen/arbeitspakete_geleitet/ap4_bestellung.md) | `docs/api_spezifikation.md`, `docs/infodokumente/info_fetch_api.md` |
| **B7 — Qualitätssicherung** | Eigene Lösung testen | [`aufgabenstellungen/testfaelle.md`](aufgabenstellungen/testfaelle.md) | — |
| **C — Abschluss** | Dokumentation abgeben, Fachgespräch | [`docs/dokumentationsvorlage.md`](docs/dokumentationsvorlage.md) | — |

Warum ohne React/Vue entwickelt wird, klärt die Lehrkraft zu Beginn der Einheit im
Rahmen eines kurzen Impulses.

## Ordnerstruktur

```
aufgabenstellungen/   Kundenauftrag · Pflichtenheft · Zahlenblatt · Testfälle ·
                      arbeitspakete_geleitet/ (AP1–AP5)
modelle/              vorgegebene Modelle: Aktivitätsdiagramm Ist/Soll ·
                      Zustandsdiagramm · Wireframes (PNG)
startgeruest/         fertiges HTML/CSS ohne JavaScript — hier wird entwickelt
server/               lokale REST-Schnittstelle (FastAPI) — wird gestartet, nicht verändert
docs/                 API-Spezifikation · Dokumentationsvorlage · infodokumente/ ·
                      howto-troubleshooting/
hilfestellungen/      Nachschlagewerk zu den Selektoren im Startgerüst
docs/lehrer/, musterloesung/, scripts/   nur für die Lehrkraft — nicht Teil dieser Ausgabe
```

> **Die Modelle in `modelle/` sind Arbeitsgrundlage, keine Aufgabe.**
> Aktivitätsdiagramme, Zustandsdiagramm und Wireframes werden **gelesen und genutzt** —
> keine Aufgabe verlangt ein eigenes Diagramm oder Wireframe.

## Setup

Siehe [`docs/howto-troubleshooting/howto_setup.md`](docs/howto-troubleshooting/howto_setup.md) — Sie brauchen einen **lokalen
Webserver**; ein Doppelklick auf die HTML-Datei (`file://`) reicht nicht, sobald Daten
über das Netz geladen werden. Die REST-Schnittstelle starten Sie selbst lokal, siehe
[`docs/howto-troubleshooting/howto_backend.md`](docs/howto-troubleshooting/howto_backend.md).
