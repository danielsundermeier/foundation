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

## Einstieg und Rückmeldung

`python3 -B einstieg.py --dialog` liest ein JSON-Objekt von stdin.
Beispiel mit erfundenem Wortlaut

    {"vorher":"Es geht um den Kiosk.","aktuell":"Wie läuft der Zahlungswechsel?"}

Ohne --dialog genügt der aktuelle Text auf stdin. Kein automatischer Zugriff
auf alte Chats. Die Rolle wählt den relevanten Ausschnitt. Bei Themenwechsel
vorher leer lassen. Ein bloßer Worttreffer begründet keine Entscheidung.

Optional enthält ein Baustein unter entscheidungen eine Liste. signal enthält
alternative Wörter für den aktuellen Anlass. Aus jeder Gruppe in kontext muss
mindestens ein Wort vorkommen. Bis zwölf unterschiedliche Wörter zählen als
kurze Anschlussfrage und dürfen Kontext vom Vorgänger übernehmen. folgerung
und pruefung sind Vorschläge des Partners zum Ereignis aus herkunft. stand
datiert die Ableitung. Bei Fehlern erst die Ursache am Beispiel untersuchen,
dann die kleinste passende Änderung prüfen. Keine Regel pro Nachricht anlegen.

Für einen lokalen Vergleich `python3 -B einstieg.py --vergleich` mit einem
JSON-Objekt pro Zeile auf stdin benutzen. Vor dem Versuch pro Fall aktuell,
vorher und ziel (erwartete Gedächtnis-ID) festlegen. Ausgabe enthält nur
Trefferzahlen für Rang eins und die ersten drei. alt verwendet select mit
aktuell, alt_mit_verlauf beide Beiträge, neu den Einstieg. Beim Vergleich
gleiche Erinnerungen verwenden. Für spätere Generationen auch neue Fälle
zurückhalten. Zusätzlich an den Originalstellen prüfen, ob der Vorschlag
zur Situation passt und die tatsächliche Entscheidung verbessert.
