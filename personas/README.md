# Personas: für wen wir bauen

Ablago soll Menschen helfen, die Informationen ihres Lebens zu ordnen. Damit Begriffe, Voreinstellungen und neue Funktionen zusammenpassen, richten wir uns nach **neun Personas**: erfundene, aber typische Menschen, vom kleinen Haushalt bis zum Konzern. Die Namen sind nur Merkhilfen.

**Stand:** 03.11.2026 (Ablago 0.158). Der Fokus ist eine bewusste Entscheidung des Maintainers. Seit dem 03.11.2026 gehören Selbständige und kleine Betriebe dazu; der Fokus wird regelmäßig geprüft. Änderungen stehen unten unter [Fokus-Entscheidungen](#fokus-entscheidungen).

## Die Skala

![Skala von Stufe 1 (Einsteiger-Familie) bis Stufe 9 (Großunternehmen) mit Fokus-Markierung](grafiken/personas-skala.svg)

| Stufe | Persona | Größe | Wer administriert | Fokus Stand heute |
|---|---|---|---|---|
| 1 | Einsteiger-Familie (Lena) | 2–4 Personen | die Einsteigerin selbst | **Kernfokus** |
| 2 | Familienmitglied (Jonas) | – | wird administriert | **Kernfokus** |
| 3 | Haushalts-Admin (Markus) | 2–5 Personen | er selbst, gern | **Kernfokus** |
| 4 | Für die Eltern sorgen (Petra) | 3–6 Personen in mehreren Haushalten | eine Person aus der Familie | **Fokus** |
| 5 | Vermieter (Herr Özdemir) | 1–2 Personen, 2–6 Wohnungen | er selbst | **Fokus** |
| 6 | Selbständige (Katrin) | 1–3 Personen | sie selbst oder ein Bekannter | **Fokus** |
| 7 | Kleinbetrieb (Tischlerei Brandt) | 5–50 Personen | externer IT-Dienstleister oder Büroleitung | **Fokus** |
| 8 | Mittelstand (Steuerkanzlei-Verbund) | 50–250 Personen | eigene IT | unterstützt |
| 9 | Großunternehmen (Konzernbereich) | 250+ Personen | IT-Abteilung | nicht im Fokus |

**So ist das gemeint:**

- **Kernfokus:** Danach richten wir Begriffe, Voreinstellungen und Abläufe aus.
- **Fokus:** Diese Menschen sollen sich ohne Umwege gut zurechtfinden.
- **Unterstützt:** Funktionen dafür gibt es oder sind geplant, aber nur, wenn sie die Stufen 1–3 nicht komplizierter machen.
- **Nicht im Fokus:** Wir verhindern es nicht, gestalten aber nicht dafür.

**Warum dieser Schnitt?**

- Ablago ist als **Haushalts-DMS** entstanden: Mappen statt Ordner, Sicherung mit Notfallblatt, Installation über die App-Stores von Heimservern.
- Für Selbständige und kleine Betriebe ist schon viel da (Archivmodus, Verfahrensdokumentation, Rechte je Rolle, Postfächer, Vertretung, Zwei-Faktor, Anmeldung über einen Anbieter, Automatisierungen). Deshalb gehören sie seit dem 03.11.2026 zum **Fokus** – die Richtung für Stufe 1–3 bestimmen sie aber nicht.
- Den Mittelstand **unterstützen** wir: Was ohne Nachteil für Stufe 1–3 geht, darf rein. Konzerne setzen Dinge voraus, die Ablago heute nicht hat und die die Einrichtung für Stufe 1 schwerer machen würden.

## Die Entscheidungsregel

!!! tip "Im Zweifel gewinnen Stufe 1–3"
    Steht eine Funktion für größere Organisationen im Konflikt mit Einfachheit für Lena, Jonas und Markus, gewinnen Stufe 1–3. Fortgeschrittenes kommt in eine höhere **Stufe der Werkbank** (Einsteiger, Haushalt, Selbständig, Betrieb, Alles) oder bleibt aus, bis man es einschaltet.

    Ein Beispiel ist **Werkbank anpassen**: Neue Installationen starten bei privater Nutzung mit der Stufe „Einsteiger“ und zeigen nur die Bereiche, die man zum Einrichten und Sichern braucht. Weitere Bereiche blendet man mit einer höheren Stufe ein – für alle oder unter „Meine Leiste“ nur für sich.

Bei jeder neuen Idee, jedem Issue und jeder größeren Änderung fragen wir:

1. **Für wen** ist das (Stufe 1–9)?
2. **Geht es zu weit** für unseren Fokus? Macht es die Stufen 1–3 komplizierter?
3. **Müssen wir etwas zurückdrehen**, das schon gebaut ist?
4. **Passt es zum Fokus**, oder wollen wir den Fokus bewusst verschieben?

Daraus folgt außerdem:

- **Voreinstellungen** richten sich nach Lena. Markus darf alles ändern.
- **Begriffe** prüfen wir mit den Augen von Lena und Jonas.
- **Risiken** wägen wir je Persona ab. Was im Konzern selten und teuer ist, kann im Haushalt häufig und harmlos sein, und umgekehrt.

## Zielgruppen an Issues

Jedes Issue bekommt ein oder mehrere **Labels mit dem Namen der Zielgruppe**: `Einsteiger-Familie`, `Familienmitglied`, `Haushalts-Admin`, `Für die Eltern sorgen`, `Vermieter`, `Selbständige`, `Kleinbetrieb`, `Mittelstand`, `Großunternehmen`. Dazu kommt `Entwickler` für alles, was vor allem Entwicklerinnen und Entwickler betrifft (API, Paketformat, Mitarbeit am Projekt). Die Labels heißen in allen Repositories von Ablago gleich. Wenn du einen Wunsch einreichst, schreib dazu, für wen er ist. Die Labels setzt der Maintainer.

## Die Personas

Jede Persona hat eine eigene Seite: wer sie ist, was sie braucht, woran sie scheitert, dazu ihr Alltag in Papier aus dem [Demo-Satz](../demodaten/) und wie gut Ablago heute damit zurechtkommt.

| Stufe | Persona |
|---|---|
| 1 | [Einsteiger-Familie – Lena (Kernfokus)](1-lena.md) |
| 2 | [Familienmitglied – Jonas (Kernfokus)](2-jonas.md) |
| 3 | [Haushalts-Admin – Markus (Kernfokus)](3-markus.md) |
| 4 | [Für die Eltern sorgen – Petra und Geschwister (Fokus)](4-petra.md) |
| 5 | [Vermieter – Herr Özdemir (Fokus)](5-oezdemir.md) |
| 6 | [Selbständige – Katrin (Fokus)](6-katrin.md) |
| 7 | [Kleinbetrieb – Tischlerei Brandt (Fokus)](7-brandt.md) |
| 8 | [Mittelstand – Steuerkanzlei-Verbund (unterstützt)](8-mittelstand.md) |
| 9 | [Großunternehmen – Konzernbereich (nicht im Fokus)](9-konzern.md) |

Im Benutzerhandbuch steht eine Kurzform ([Wofür Ablago gedacht ist](https://help.ablago.app/benutzer/aktuell/wofuer/)). Maßgeblich ist diese Fassung.

## Fokus-Entscheidungen

| Datum | Entscheidung | Begründung |
|---|---|---|
| 31.10.2026 | Kernfokus Stufe 1–3, Fokus 4–5, unterstützt 6–7, nicht im Fokus 8–9 | Entstanden als Haushalts-DMS. Funktionen für Firmen nur, wenn sie Stufe 1–3 nicht komplizierter machen. |
| 31.10.2026 | Abgestufte Administratorrechte zurückgestellt ([#282](https://github.com/motom001/dms/issues/282)) | betrifft Stufe 7–9, erst wenn Kleinbetriebe in den Fokus rücken |
| 31.10.2026 | Zielgruppen als Labels an den Issues | alle, die mitentwickeln, arbeiten mit demselben Fokus |
| 31.10.2026 | Werkbank anpassen: neue Installationen starten mit der Vorlage „Haushalt“ ([#281](https://github.com/motom001/dms/issues/281)) | Stufe 1–3 sehen nur, was sie brauchen; bestehende Installationen zeigen weiter alles |
| 03.11.2026 | Kernfokus Stufe 1–3, **Fokus 4–7** (Selbständige und Kleinbetrieb neu), **unterstützt 8**, nicht im Fokus 9 | (1) Die Funktionen sind schon da: Archivmodus, Verfahrensdokumentation, Rechte je Rolle, Postfächer, Vertretung, Anmeldung über einen Anbieter und Automatisierungen helfen genau Selbständigen und kleinen Betrieben. (2) Die Lasttests haben es gezeigt: Nach der Optimierung verkraftet Ablago deutlich größere Installationen ([Was Ablago verkraftet](https://help.ablago.app/admin/aktuell/verkraftet/), [#576](https://github.com/motom001/dms/issues/576)). (3) Deshalb öffnen wir den Bereich bewusst und treiben die Leistung weiter voran. Im Zweifel gewinnt weiter die Einfachheit für Stufe 1–3. |
| 04.11.2026 | Die Installation heißt neutral „Ablage“ statt „Haushalt“ ([#700](https://github.com/motom001/dms/issues/700)) | passt für zu Hause wie für Betriebe; „Haushalt“ und „Betrieb“ bleiben die Namen der Werkbank-Vorlagen |

Die Grafiken entstehen in [motom001/dms](https://github.com/motom001/dms) mit `docs/handbuch/werkzeuge/personas_grafiken.py` und liegen hier als Kopie unter `grafiken/`. Wer eine Persona ändert, ändert dort die Karte mit und kopiert sie hierher.
