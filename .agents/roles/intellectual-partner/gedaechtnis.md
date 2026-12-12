# Gesprächsgedächtnis

Aus diesem Verzeichnis mit `python3 kontext.py Basketball` einsteigen.
`python3 kontext.py` listet die IDs. Bei mehreren Themen gezielt mit
`--limit 2` erweitern oder eine verlinkte ID einzeln abrufen.
Nur bei Bedarf in der benachbarten Blog-Arbeitskopie weiterlesen.
`python3 kontext.py --check` prüft Dateien, Verweise und lokale Quellen.

Eine Datei pro Gegenstand unter `gedaechtnis/<id>.json`. Der Dateiname
ist die stabile Adresse. Begriffe dienen der Suche, Verweise nennen Ziel-ID
und Grund. Die Reihenfolge der Blogdateien folgt den Textspuren. Datierungen
der Artikel sind keine gesicherten Erlebnisdaten. Artikel und abgeleiteter
Thread zählen als eine Quelle.

- daniel und korrektur verdichten direkte Aussagen und Richtigstellungen.
- textspur beschreibt frühere, teils KI-vermittelte Fassungen.
- deutung und hypothese bleiben prüfbar.
- stand und herkunft beziehen sich auf die letzte Bearbeitung. Bei mehreren
  Gesprächen die Herkunft je Aussage kenntlich halten.

Bei einer Korrektur den zuständigen Baustein aktualisieren. Verwandte
Bausteine auf Widersprüche prüfen. Keine Kopie des Gesamtstands pflegen.

## Archiv und Modell

`python3 kontext.py --mit-modell Kirschbaum` liefert die Erinnerung und den
ersten Modellverweis im selben Aufruf. Weitere IDs im Feld `modell` gezielt
über das Weltmodell nachlesen. `python3 archiv.py --thema natur --quelle blog/2022`
sucht nach verwandten Wortstämmen. `python3 archiv.py Tür Treffpunkt` verlangt
beide Zeichenfolgen im selben Text. Vor Zitaten die Originaldatei lesen.

[Umfang, Methode und Fundstellen](lesestand.md). Der Archivabruf liest die
lokalen Git-Stände bei jedem Aufruf neu. Er lernt nicht automatisch, welche
Aussage eine frühere ersetzt. Das bleibt Aufgabe des Intellectual Partners.
