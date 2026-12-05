# Konzept: Hilfeseite aus dms-grundlagen

**Stand:** 05.12.2026 · Entwurf, noch nichts umgestellt.

## Heute

- help.ablago.app kommt aus [motom001/dms](https://github.com/motom001/dms): Der Workflow `handbuch.yml` baut vier Handbücher (Benutzer, Admin, Installieren, Entwickler) auf Deutsch und Englisch mit MkDocs, `veroeffentlichen.py` stellt sie mit der Startseite zusammen, und GitHub Pages veröffentlicht sie. Das passiert mit jedem Release (aus `image.yml`) oder von Hand.
- Online gibt es nur „aktuell“. Ältere Fassungen bringt jede Installation unter `/hilfe/` mit (offline gebaut im Image).
- Fest bleiben müssen: `/notfall/` und `/emergency/` (stehen auf dem gedruckten Notfallblatt), die Adressen `…/aktuell/…` der vier Handbücher (verlinkt aus der Oberfläche, aus Issues, aus Paketen) und die Seite „nicht gefunden“, die alte Adressen auf „aktuell“ umleitet.

## Ziel

Die Hilfeseite ist der Ort für alles rund um Ablago. Was keine Version hat, kommt aus diesem Repo; das Web-Handbuch hängt versioniert darunter.

```
help.ablago.app/
├─ index.html, en/, 404.html, suche.*   Startseite und Suche über alles   ← dms-grundlagen (site/)
├─ warum/ personas/ grundsaetze/ anwendungsfaelle/ elemente/ demodaten/ mitmachen/   ← dms-grundlagen
├─ notfall/, emergency/                 Kurzadressen vom Notfallblatt      ← dms-grundlagen (site/), Ziel unverändert
└─ benutzer/ admin/ installieren/ entwickler/  …/aktuell/ und …/aktuell/en/   ← unverändert aus dms, je Release
```

Alle heutigen Adressen bleiben gültig. Neu sind nur die Ordner der Grundlagen auf oberster Ebene.

## Wie die Teile zusammenkommen

1. **dms baut weiter die Handbücher** mit jedem Release, wie heute, veröffentlicht sie aber nicht mehr selbst. Stattdessen hängt `handbuch.yml` den fertigen Ordner als Datei an das Release (`handbuch.tar.gz`, ohne Startseite).
2. **dms-grundlagen baut die Seite:** Ein Workflow `site/` baut die Grundlagen mit MkDocs (gleiches Aussehen wie die Handbücher, gleiche Prüfungen auf tote Verweise), lädt `handbuch.tar.gz` aus dem neuesten Release von dms (öffentlich, ohne Token) und stellt beides mit Startseite, 404, Suche und Kurzadressen zusammen. Veröffentlicht wird über GitHub Pages dieses Repos.
3. **Wann neu gebaut wird:** bei jedem Merge auf `main` hier, von Hand, und wenn dms ein neues Release hat. Dafür prüft der Workflow stündlich, ob das neueste Release von dms schon veröffentlicht ist (kein Token nötig). Später kann dms das direkt anstoßen.
4. **Die eigene Adresse** help.ablago.app zieht in den Pages-Einstellungen von dms nach dms-grundlagen. DNS ändert sich nicht (beide Repos gehören zum selben Konto). Das muss der Maintainer selbst umstellen; dabei ist die Seite wenige Minuten nicht erreichbar.

## Umgezogene Seiten: Weiterleitungen

| Alte Adresse | Neue Adresse |
|---|---|
| `/entwickler/aktuell/personas/` | `/personas/` |
| `/entwickler/aktuell/grundsaetze/` | `/grundsaetze/grundsaetze/` |
| `/entwickler/aktuell/musterkatalog/` | `/grundsaetze/musterkatalog/` |
| `/entwickler/aktuell/erster-eindruck/` | `/mitmachen/erster-eindruck/` |
| `/benutzer/aktuell/wofuer/` | `/warum/wofuer/` |
| `/benutzer/aktuell/kann/` | `/warum/kann/` |

Die alten Seiten bleiben in dms als kurze Seite mit Verweis stehen, damit auch die Offline-Hilfe in jeder Installation weiterführt; online leitet eine Weiterleitung (Seite mit `meta refresh` und Anker) direkt weiter. Anker wie `#c5` im Musterkatalog bleiben gleich.

## Reihenfolge

1. Inhalte hierher (PRs je Bereich), in dms und dms-clients zunächst nur Verweise für Entwicklerseiten.
2. MkDocs-Bau der Grundlagen hier, nur bauen und prüfen (Workflow, `prüfen: Sicherheit`).
3. dms hängt `handbuch.tar.gz` an jedes Release (Workflow, `prüfen: Sicherheit`), veröffentlicht vorerst weiter selbst.
4. Zusammenstellen und Veröffentlichen hier, erst als Probe unter der Pages-Adresse des Repos.
5. Adresse umziehen, Veröffentlichen in dms abschalten, Weiterleitungen und Verweise in den Benutzerseiten setzen.

Englisch: Die Grundlagen sind zunächst nur Deutsch. Die englischen Fassungen von Personas, Grundsätzen und Musterkatalog bleiben bis dahin im englischen Entwicklerhandbuch.
