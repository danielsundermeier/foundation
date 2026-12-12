# Lesestand am 12. Dezember 2026

Die größeren Sammlungen wurden maschinell durchlaufen. Für die Deutungen
wurden ausgewählte Originalstellen im Zusammenhang verglichen. Die Zahlen
beschreiben Dateien, keine unabhängigen Belege oder gelesenen Gespräche.

| Bestand | Git | Dateien | Abgrenzung |
| --- | --- | ---: | --- |
| Blog | ed4ab64 | 544 | 534 bis einschließlich 12.12., 10 spätere Datierungen |
| Blog | ed4ab64 | 31 | 22 Zukunftsentwürfe, 9 Guide-Dateien |
| Blog | ed4ab64 | 35 | ältere Tweet-Exporte |
| X | 904c233 | 267 | 134 Markdown-Fassungen, 101 Post- und 32 Thread-Exporte |
| d15r | 25a19e4 | 25 | Bücher, Gliederungen, Integration und Website |
| d15r | 25a19e4 | 36 | Tweet-Dateien |
| Knowledge | 8564a9e | 304 | Markdown, darunter technische Notizen und fremde Gedanken |
| **Summe** | | **1.242** | einschließlich zweier leerer Notizen |

## Wie ich den Bestand lese

`python3 archiv.py` zählt den jeweiligen HEAD. `python3 archiv.py --karte`
liefert pro Datei bis zu drei Suchspuren mit Rohwerten. Ein Treffer im
Text zählt einmal, ein passender Dateiname zusätzlich vier. Die 36 Gruppen
von Wortstämmen in spuren.json sind Suchhilfen. Ein Wort wie „Versuch“ kann
auch in anderem Sinn vorkommen. Länge, Medium und wiederverwendete Passagen
beeinflussen Häufigkeiten. Keine Aussagen über die Stärke einer Überzeugung
aus Trefferzahlen ableiten.

Im ersten Lauf lieferten 1.163 Dateien mindestens eine Spur, darunter alle
544 datierten Blogdateien. Von den 79 übrigen liegen 75 in Knowledge.
Die übrigen vier sind Let's Play, die Startnotizen zu Hof und Blog und der
Spickzettel zur Antifragilität. Keine inhaltliche Zuordnung erzwingen.
Auch ohne Treffer bleiben die Dateien per Textsuche erreichbar.

Ausgeschlossen sind uncommittete Änderungen, Medien, Programmcode,
administrative README- und AGENTS-Dateien, technische Schemas, Rollenarchive
und private Gesprächsverläufe. Bei Markdown wird einleitendes Frontmatter
ausgelassen, bei Exporten nur der Nachrichtentext gelesen. Ein Buchentwurf,
Artikel und Tweets zum selben Gespräch bleiben eine Quellenlinie.
Eine spätere Datierung belegt keine Veröffentlichung oder spätere Erfahrung.
Lesefrüchte aus Knowledge zuerst zuordnen.

## Wo das Gespräch weitergehen kann

- **Kirschbaum.** 2022-10-04 → 2026-09-18 → 2026-09-27.
  Im ersten Text wird selbst Abfall zur Nahrung. Später darf freie Energie
  ohne Verwendung bleiben. Ein System kann Reste nutzbar machen, ohne jeden
  freien Moment des Menschen zum Rohstoff zu erklären.
- **Offene Tür.** 2022-01-13 → 2025-02-20 → 2026-11-17.
  Im mittleren Text stehen Treffpunkt, freie Zeit und Automatisierung bereits
  zusammen. Den früheren Gastgeber konnte die Gruppe zeitweise entbehren.
  Welche laufende Arbeit ein scheinbar müheloser Treffpunkt braucht, bleibt offen.
- **Stipendium.** 2022-07-09 → 2026-08-28 → 2026-09-02.
  Vom Finanzierungsentwurf zur Frage, was unverplante Zeit beim ersten
  Teilnehmer verändert. Ob eine zweite Person dieselben Bedingungen braucht,
  bleibt ungeprüft.
- **Erinnern.** 2025-04-06 → 2026-08-03 → 2026-12-10.
  Ein Gedächtnis, dessen Pflege bei Überforderung ausfällt, verfehlt gerade
  den gewünschten Moment. Sein Test ist die nächste Antwort auf ein bekanntes
  Thema. Eine größere Zahl von Dateien belegt noch keine Verbesserung.
