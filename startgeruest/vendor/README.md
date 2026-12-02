# vendor/

Bootstrap **5.3.8**, Paket „Compiled CSS and JS" — **vendored, kein CDN, kein npm**.
Quelle: offizielles GitHub-Release
(`https://github.com/twbs/bootstrap/releases/download/v5.3.8/bootstrap-5.3.8-dist.zip`).

**Entscheidung 2026-11-10:** Die Dateien werden **ausgeliefert** (anders als in
LS10.2, wo die Schüler\*innen Bootstrap selbst abgelegt haben) — damit ist die
Gruppe ohne zusätzlichen Download-Schritt sofort arbeitsfähig.

```
vendor/
  css/bootstrap.min.css       css/bootstrap.min.css.map
  js/bootstrap.bundle.min.js  js/bootstrap.bundle.min.js.map   (inkl. Popper)
```

Nur die minifizierte Fassung plus Source-Maps liegt hier — Source-Maps, damit die
DevTools beim Lesen des Bootstrap-Codes lesbar bleiben, aber keine RTL-, Grid- oder
Reboot-Einzelpakete, da `index.html` nur das Hauptpaket referenziert.
