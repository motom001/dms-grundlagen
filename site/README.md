# site

Bau der Hilfeseite help.ablago.app: die Grundlagen aus diesem Repo, darunter die Handbücher aus [motom001/dms](https://github.com/motom001/dms). Wie das zusammenkommt, steht im [Konzept](KONZEPT.md).

| Datei | Wofür |
|---|---|
| `bauen.py` | stellt die Seiten der Bereiche nach `_bau/docs/` zusammen; Verweise auf Dateien, die nicht auf die Hilfeseite kommen, zeigen danach auf GitHub |
| `mkdocs.yml`, `mkdocs.en.yml`, `requirements.txt` | MkDocs mit Material, feste Versionen wie die Handbücher in dms; `mkdocs.en.yml` baut die englischen Seiten aus `en/` nach `/en/` |
| `links.py` | prüft einmal pro Woche alle Verweise zwischen ablago.app, help., catalog. und cdn.ablago.app (Workflow „Linkprüfung“) |
| `zusammenstellen.py` | Grundlagen, Handbücher, Startseite, Suche und Kurzadressen zu einer Seite |
| `start/` | Startseite, Seite „nicht gefunden“ und Suche über alles |
| `rahmen/` | gemeinsamer Kopf und Fuß aller Ablago-Seiten; `zusammenstellen.py` setzt ihn in jede Seite, auch in die Handbücher. Geschrieben von [motom001/dms-website](https://github.com/motom001/dms-website) (`werkzeuge/rahmen.py --bereich hilfe`), bitte nur dort ändern |
| `schriften/` | Source Sans 3 (SIL Open Font License 1.1) und die Überschriften aller Seiten der Hilfe, auch der Handbücher; `zusammenstellen.py` bindet sie ein |
| `docs-zusatz/` | Aussehen und Logo wie die Handbücher |

Lokal bauen:

```sh
pip install --require-hashes -r site/requirements.txt
python3 site/bauen.py && mkdocs build -f site/mkdocs.yml --strict && mkdocs build -f site/mkdocs.en.yml --strict
python3 site/zusammenstellen.py _bau/seite _bau/site   # ohne Handbücher
```
