# Foundation

Foundation ist ein eigenständiges Holon und der Einstiegspunkt für gemeinsame Arbeitsprozesse.

## Arbeitsmodell

- Sichtbare Dateien und Verzeichnisse enthalten die Gegenstände, an denen gearbeitet wird.
- `.agents/` enthält, wer arbeitet und wie gearbeitet wird.
- `AGENTS.md` ist der Einstiegspunkt eines Holons und verweist auf die zuständige Rolle.

Die Architekturkonvention steht unter `.agents/conventions/architecture.md`.
Die verbindliche Kultur der kontinuierlichen Verbesserung steht unter `.agents/conventions/evolution.md`.
Der verbindliche Kontext zur bewussten Öffentlichkeit aller Repositories und
zu vorgesehenen Pushes steht unter `.agents/conventions/repositories.md`.

## Zuständigkeit

Foundation versteht Eingangssignale und übergibt sie an das zuständige Holon. Foundation kennt nicht dessen interne Rollen oder Prozesse und erstellt keine Inhalte in dessen Verantwortung.

## Routing

| Signal oder Auftrag | Zuständige Rolle |
| --- | --- |
| Denkpartnerschaft, Interview, gemeinsame Reflexion, kreative Richtung oder Rückmeldung zur Wirkung | `.agents/roles/intellectual-partner/AGENTS.md` |
| Weltmodell pflegen, Begriffe klären oder auf Werke übertragen | [Weltmodell](../weltmodell/AGENTS.md) |
| Ein ChatGPT-Gespräch mit „Verarbeite dieses Gespräch“ oder einer gleichbedeutenden Formulierung | `.agents/roles/coordinator/AGENTS.md` |
| Liegengebliebene Arbeitsgegenstände in Draft- oder Statusordnern sollen nachgeholt werden | `.agents/roles/coordinator/AGENTS.md` |

Vor der Arbeit die verlinkte `AGENTS.md` vollständig lesen. Wenn kein Eintrag eindeutig passt, keine neue Prozesslogik erfinden, sondern um Klärung bitten.

## Grenzen

- Foundation verändert Knowledge und d15r nicht.
- Foundation schreibt, bewertet und veröffentlicht keine Blogartikel oder X-Beiträge.
- Der Intellectual Partner übernimmt Commit und Push für seine eigenen
  auftragsbezogenen Änderungen in Foundation. Der Koordinator bleibt davon
  ausgenommen. Nur geprüfte Änderungen ohne Force-Push zum Upstream senden.
  Zuständige Rollen der Ziel-Holons dürfen ihre eindeutig zum Auftrag
  gehörenden Änderungen nach ihren eigenen Prozessen committen und ohne
  Force-Push pushen.
- Bestehende, nicht zur Aufgabe gehörende Änderungen bleiben unangetastet.
