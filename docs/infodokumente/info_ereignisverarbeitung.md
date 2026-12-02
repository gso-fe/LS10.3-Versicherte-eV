# Infodokument: Ereignisverarbeitung — der Browser ruft Ihren Code auf

> **Ziel:** verstehen, warum JavaScript-Code nicht einfach „von oben nach unten"
> abläuft, sondern auf Ereignisse **wartet** — und was dabei im Hintergrund passiert
> (Event Loop), bevor Sie in AP1 den ersten eigenen `submit`-Handler schreiben.

## 1. Inversion of Control: der Browser ruft Sie, nicht umgekehrt

In den meisten Programmen, die Sie bisher geschrieben haben, bestimmt Ihr Code den
Ablauf — Zeile für Zeile, von oben nach unten, bis zum Ende. In einer Weboberfläche ist
das anders: Ihr Code **registriert** nur, was passieren soll, wenn ein bestimmtes
Ereignis eintritt. **Wann** das Ereignis eintritt — ein Klick, eine Eingabe, eine
Serverantwort — bestimmt die Nutzerin oder der Nutzer, nicht Ihr Code.

```javascript
form.addEventListener("submit", (event) => {
  event.preventDefault();
  // … läuft erst, wenn jemand das Formular tatsächlich absendet
});
```

Diese Zeile **registriert** nur eine Funktion — sie läuft nicht beim Laden der Seite,
sondern irgendwann später, genau einmal pro `submit`.

## 2. Die Event Loop — warum JavaScript trotzdem nicht blockiert

> **Infobox: Event Loop.** JavaScript läuft in **einem einzigen Thread** — trotzdem
> blockiert ein wartendes `fetch` nicht die ganze Seite. Das funktioniert über einen
> festen Ablauf:
>
> 1. Ihr Code läuft Zeile für Zeile auf dem **Call Stack**, bis er fertig ist oder auf
>    etwas Asynchrones trifft (`fetch`, `setTimeout`, ein Event-Handler).
> 2. Asynchrone Aufgaben übergibt der Browser an eigene **Web APIs** (Netzwerk, Timer,
>    DOM) — die laufen **außerhalb** des Call Stacks, blockieren also nichts.
> 3. Ist eine solche Aufgabe fertig (Antwort da, Timer abgelaufen, Klick passiert),
>    landet der zugehörige Callback in einer **Warteschlange**.
> 4. Die **Event Loop** prüft laufend: Ist der Call Stack leer? Falls ja, holt sie den
>    nächsten Callback aus der Warteschlange und führt ihn aus.
>
> Praktisch bedeutet das: Ihr `submit`-Handler aus Abschnitt 1 läuft **nicht** sofort,
> sondern erst, wenn der Call Stack gerade frei ist — bei einer einzelnen Nutzerin oder
> einem einzelnen Nutzer in der Regel sofort spürbar, aber eben nie „mitten in"
> anderem Code.

## 3. Das Event-Objekt: was Sie beim Aufruf bekommen

Jeder Event-Handler bekommt automatisch ein **Event-Objekt** übergeben — zwei Felder
brauchen Sie in dieser Einheit durchgängig:

- **`event.preventDefault()`** — verhindert das Standardverhalten des Browsers (bei
  `submit`: die Seite neu laden und zum Server schicken). Ohne diesen Aufruf wäre jede
  eigene Validierung sinnlos, weil die Seite vorher ohnehin neu lädt.
- **`event.target`** — das Element, auf dem das Ereignis tatsächlich ausgelöst wurde.
  Nützlich, wenn mehrere Elemente denselben Handler teilen.

## 4. Tellerrand — Ereignisverarbeitung in anderen Sprachen

> **Tellerrand — JavaScript vs. Observer-Pattern (Java/C#):** Java und C# lösen
> dieselbe Grundidee oft über das **Observer-Pattern**: Ein Objekt meldet sich bei
> einem anderen als „Listener" an (`button.addActionListener(...)`, `button.Click +=
> handler`) — strukturell dasselbe wie `addEventListener`, nur mit einem Objekt/einer
> Methode statt einer Funktion als Wert. Python kennt in der Standardbibliothek
> **kein** eingebautes Event-System dieser Art — GUI-Bibliotheken wie Tkinter bringen
> eigene Listener-Mechanismen mit, sonst übernehmen **Callbacks** (Funktionen, die als
> Parameter übergeben werden) dieselbe Rolle. Gemeinsam ist allen Varianten dasselbe
> Prinzip: **Code wird registriert, nicht sofort ausgeführt** — nur die Syntax dafür
> unterscheidet sich.

## 5. Wo Events in dieser Einheit überall auftauchen

| Ereignis | Wo | Zweck |
|---|---|---|
| `submit` | jedes der vier Formulare (AP1, AP4) | Eingaben prüfen bzw. Bestellung absenden, statt die Seite neu zu laden |
| `input` | einzelne Felder, z. B. die Postleitzahl (AP1) | eigene Prüfregel bei jeder Eingabe neu bewerten (`setCustomValidity`) |
| `click` | „Zurück"-Schaltflächen (AP2), „Erneut versuchen" (AP3) | State ändern bzw. einen Ladevorgang wiederholen |

Jede Zeile in dieser Tabelle folgt demselben Muster aus Abschnitt 1 — nur das Ereignis
und die Reaktion ändern sich.

## 6. Zum Nachschlagen

Wie Sie das Element, auf dem Sie `addEventListener` aufrufen, überhaupt erst
gefunden haben: [`info_dom_zugriff.md`](info_dom_zugriff.md).
Was ein Event-Handler **auslöst**, sobald er läuft: ein State ändert sich, die
Oberfläche wird neu gerendert — [`info_state_rendering.md`](info_state_rendering.md).
Wie die **Prüfung** innerhalb eines `submit`-Handlers sichtbar gemacht wird:
[`info_bootstrap_validierung.md`](info_bootstrap_validierung.md).
