# API-Spezifikation — Service-API vdv.NRW

> **Der verbindliche Vertrag** zwischen Ihrem Frontend und der Schnittstelle des
> Vereins. Feldnamen und Statuscodes gelten genau so, wie sie hier stehen.
>
> Die vollständige, jederzeit aktuelle Beschreibung liefert die Schnittstelle selbst
> unter **`/docs`** (Swagger/OpenAPI).

**Basis-URL:** `http://127.0.0.1:8000` · **Format:** JSON · **Zeichensatz:** UTF-8

> **Die Schnittstelle läuft lokal.** Jede Gruppe startet ihren eigenen Server auf dem
> eigenen Rechner (Setup: [`howto_backend.md`](howto-troubleshooting/howto_backend.md)). Die Basis-URL ist
> deshalb immer `http://127.0.0.1:8000`, **solange Sie den Standardport verwenden** —
> starten Sie den Server auf einem anderen Port, ändert sich die Basis-URL entsprechend
> (z. B. `http://127.0.0.1:8001`).

## Überblick

| Methode | Pfad | Zweck | gebraucht für |
|---|---|---|---|
| `GET` | `/documents/` | Katalog der bestellbaren Dokumente | Grundniveau (AP3) |
| `GET` | `/documents/{document_id}` | ein einzelnes Dokument | optional |
| `GET` | `/members/{member_id}` | Stammdaten eines Mitglieds | Erweitert |
| `POST` | `/subscribers/` | Bestellung aufgeben | Grundniveau (AP4) |
| `GET` | `/members/` | alle Mitglieder | nur zum Ausprobieren |
| `GET` | `/subscribers/` | alle Bestellungen | nur zum Prüfen im Unterricht |

---

## GET /documents/

Liefert den vollständigen Katalog. Gefiltert und sortiert wird **im Frontend**.

**Antwort 200** — eine Liste von Dokumenten:

```json
[
  {
    "id": 1,
    "title": "Pflegeversicherung — Leistungen im Überblick",
    "category": "Broschüre",
    "description": "Welche Leistungen die Pflegeversicherung in welchem Pflegegrad übernimmt.",
    "pages": 24,
    "download_url": "https://www.vdv-nrw.example/dokumente/pflegeversicherung-leistungen.pdf"
  }
]
```

| Feld | Typ | Bedeutung |
|---|---|---|
| `id` | ganze Zahl | Identität des Dokuments — genau diese Zahl wandert in die Bestellung |
| `title` | Text | Titel, wie er angezeigt wird |
| `category` | Text | `Broschüre`, `Antragsformular`, `Merkblatt` oder `Hinweisblatt` |
| `description` | Text | ein Satz zum Inhalt |
| `pages` | ganze Zahl | Seitenzahl |
| `download_url` | Text | Adresse der PDF-Datei (für den Download-Pfad) |

## GET /documents/{document_id}

**Antwort 200:** ein einzelnes Dokument (Felder wie oben).
**Antwort 404:** die ID gibt es nicht — `{"detail": "Document not found"}`.

## GET /members/{member_id}

Stammdaten eines Mitglieds, um beim Postversand die Anschrift **vorzubefüllen**.

> Eine Anmeldung gibt es in diesem Prototyp nicht: Der eingeloggte Zustand wird
> **simuliert** (feste Mitgliedsnummer, z. B. über `?mitglied=11112` in der Adresszeile).

**Antwort 200:**

```json
{
  "id": 11112,
  "first_name": "Vanessa",
  "last_name": "Wienert",
  "birthdate": "1991-12-20",
  "street_address": "Erich-Kaestner-Str. 22",
  "postal_code": "51105",
  "city": "Koeln"
}
```

**Antwort 404:** die Mitgliedsnummer gibt es nicht — `{"detail": "Member not found"}`.

**Vorhandene Mitgliedsnummern zum Ausprobieren:** `11112`, `11113`, `11114`.

## POST /subscribers/

Gibt eine Bestellung auf. Kopfzeile: `Content-Type: application/json`.

**Body:**

| Feld | Typ | Pflicht? |
|---|---|---|
| `document_ids` | Liste ganzer Zahlen | **ja**, mindestens ein Eintrag |
| `delivery` | Text: `"download"` **oder** `"mail"` | **ja** |
| `member_id` | ganze Zahl | nein — nur, wenn als Mitglied bestellt wird |
| `first_name` | Text | bei `"mail"` **Pflicht**, bei `"download"` **nicht erlaubt** |
| `last_name` | Text | bei `"mail"` **Pflicht**, bei `"download"` **nicht erlaubt** |
| `street_address` | Text | bei `"mail"` **Pflicht**, bei `"download"` **nicht erlaubt** |
| `postal_code` | Text | bei `"mail"` **Pflicht**, bei `"download"` **nicht erlaubt** |
| `city` | Text | bei `"mail"` **Pflicht**, bei `"download"` **nicht erlaubt** |
| `birthdate` | Datum `JJJJ-MM-TT` | nein — **freiwillige Angabe** |
| `noticed` | Text, mindestens 10 Zeichen | nein — **freiwillige Angabe** |

Beispiel (Download — beachten Sie, welche Felder **fehlen**):

```json
{ "document_ids": [1, 4], "delivery": "download" }
```

Beispiel (Postversand):

```json
{
  "document_ids": [1, 4],
  "delivery": "mail",
  "first_name": "Martha",
  "last_name": "Muster",
  "street_address": "Musterstraße 1",
  "postal_code": "99999",
  "city": "Musterhausen"
}
```

**Antwort 201** — die Bestätigung, inklusive der Dokumente mit ihren Downloadlinks:

```json
{
  "order_number": "B-2026-0001",
  "delivery": "download",
  "created_at": "2026-09-20",
  "documents": [ { "id": 1, "title": "…", "download_url": "…" } ]
}
```

| Feld | Typ | Bedeutung |
|---|---|---|
| `order_number` | Text | Bestellnummer, z. B. `B-2026-0001` — gehört in die Bestätigung |
| `delivery` | Text | die bestätigte Bereitstellungsart |
| `created_at` | Datum `JJJJ-MM-TT` | Tag der Bestellung |
| `documents` | Liste | die bestellten Dokumente mit allen Feldern aus `/documents/` — beim Download-Pfad die Quelle für die **Downloadlinks** |

**Antwort 422** — die Bestellung wurde **nicht** angenommen. `detail` ist **immer eine
Liste**, ein Eintrag je beanstandetem Feld. Das Feld steht in `loc` an zweiter Stelle:

```json
{
  "detail": [
    { "type": "missing", "loc": ["body", "postal_code"], "msg": "Für den Postversand erforderlich" },
    { "type": "missing", "loc": ["body", "city"], "msg": "Für den Postversand erforderlich" }
  ]
}
```

| Fall | Feld in `loc` |
|---|---|
| Pflichtfeld fehlt, hat den falschen Typ oder ist zu kurz | das betroffene Feld, z. B. `"document_ids"` oder `"birthdate"` |
| `delivery` ist `"mail"`, aber Angaben zur Anschrift fehlen | je fehlendem Feld ein Eintrag: `"first_name"`, `"last_name"`, `"street_address"`, `"postal_code"`, `"city"` |
| `delivery` ist `"download"`, aber Name oder Anschrift sind mitgeschickt | je mitgeschicktem Feld ein Eintrag (`"type": "not_needed"`) |
| eine `document_id` gibt es nicht | `"document_ids"` |

> **Die Schnittstelle nimmt nur, was sie braucht.** Beim Download sind Name und Anschrift
> nicht nötig — schickt Ihre Oberfläche sie trotzdem, wird die Bestellung abgelehnt.

> **`msg` nicht direkt anzeigen.** Die Texte sind teils englisch (`"Field required"`)
> und für Entwickler\*innen gedacht. Ihre Oberfläche liest das Feld aus `loc` und zeigt
> **ihre eigene** Meldung an genau diesem Feld.

## Statuscodes und was die Oberfläche damit tut

| Code | Bedeutung | Erwartetes Verhalten der Oberfläche |
|---|---|---|
| 200 | Anfrage erfolgreich | Daten anzeigen; bei leerer Liste den **Leerzustand** zeigen |
| 201 | Bestellung angelegt | **Bestätigung** mit Bestellnummer anzeigen, beim Download die Links |
| 404 | Ressource gibt es nicht | sachliche Meldung, kein Absturz; beim Mitglied: Adresse von Hand eingeben lassen |
| 422 | Eingaben nicht verwertbar | Fehler **am betroffenen Feld** anzeigen, Eingaben **nicht** verwerfen |
| 5xx / keine Verbindung | Server- oder Netzproblem | **Fehlerzustand** mit Wiederholmöglichkeit |

> **`fetch` wirft bei 4xx und 5xx keine Ausnahme.** Ein 404 oder 422 landet **nicht**
> im `catch` — Sie müssen `response.ok` bzw. `response.status` selbst prüfen. `catch`
> fängt nur Netz- und CORS-Fehler.

## CORS

Ihre Seite und die Schnittstelle liegen auf verschiedenen Servern. Der Browser fragt
deshalb bei jeder Anfrage nach, ob Ihre Seite die Antwort lesen darf: Er schickt die
Herkunft Ihrer Seite im Header `Origin` mit, und die Schnittstelle antwortet mit
`Access-Control-Allow-Origin`. Das nennt sich **CORS**. Freigegeben ist es
**serverseitig** — Sie müssen dafür nichts programmieren.

In dieser Einheit laufen **beide** Server lokal auf Ihrem Rechner, aber auf
unterschiedlichen Ports (Frontend z. B. `:5500`, Backend `:8000`) — für den Browser
sind das trotzdem **unterschiedliche Origins**, genauso wie unterschiedliche Domains.

Freigegeben sind Seiten von **`http://localhost`** und **`http://127.0.0.1`** mit
beliebigem Port, also genau das, was ein lokaler Webserver liefert (siehe
[`howto_setup.md`](howto-troubleshooting/howto_setup.md)).

**Nicht** freigegeben ist eine Seite, die Sie per Doppelklick als `file://` öffnen. Der
Browser meldet dann die Herkunft `null`, und in der Konsole steht:

```text
Access to fetch at '…/documents/' from origin 'null' has been blocked by CORS policy:
No 'Access-Control-Allow-Origin' header is present on the requested resource.
```

Das sieht aus wie ein Fehler in Ihrem Code, ist aber keiner — öffnen Sie die Seite über
den lokalen Webserver.

Vor jedem `POST` sehen Sie im **Network-Tab** zusätzlich eine Anfrage mit der Methode
**`OPTIONS`**. Das ist die Vorabanfrage des Browsers („darf ich JSON schicken?"), kein
Fehler. Erst wenn sie mit 200 beantwortet ist, folgt der eigentliche `POST`.

## Was die Schnittstelle **nicht** verlangt

Es gibt **kein Feld für eine Datenschutz-Bestätigung**. Ob die Datenschutzhinweise
bestätigt werden müssen, in welcher Form und mit welcher Beschriftung — das ist Ihre
Aufgabe und wird im Auftrag geklärt, nicht hier vorgegeben.

Sichtbar wird Ihre Entscheidung im **Request-Body**: Die freiwilligen Angaben
(`birthdate`, `noticed`) gehören nur dann hinein, wenn dafür eingewilligt wurde. Im
**Network-Tab** lässt sich das nachsehen — auch von außen.
