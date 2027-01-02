import unittest

from einstieg import compare, context, rank
from kontext import ROOT, load


class EinstiegTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.nodes = load(ROOT / "gedaechtnis")

    def test_followup(self):
        result = context(self.nodes, "Dazu gibt es schon Texte.", "Schalter Wahrnehmung")
        self.assertEqual(result["kontext"][0]["id"], "wahrnehmung")

    def test_change(self):
        self.assertEqual(rank(self.nodes, "Basketball", "Creator Hypersigil Influencer")[0], "erfolg")
        self.assertEqual(context(self.nodes, "Quasar")["kontext"], [])

    def test_transfer(self):
        cases = [
            ("Beim Programmieren muss ich das erneut erklären.", "", "erzaehlen", "Ausprobieren"),
            ("Ich möchte das Feedback sehen.", "Sicherheit und Kapazität", "passung", "Erwartung"),
            ("Welche Zukunft zeigt der Creator?", "", "creator", "Fortsetzung"),
            ("Ich spüre Druck.", "", "wahrnehmung", "Bemerkens"),
        ]
        for q, p, key, expected in cases:
            with self.subTest(q=q):
                hints = {v["id"]: v for v in context(self.nodes, q, p)["entscheidungen"]}
                self.assertIn(expected, hints[key]["folgerung"])
        self.assertFalse(context(self.nodes, "Wie geht es weiter?", "Influencer")["entscheidungen"])

    def test_incidental_reference(self):
        for q in ["Der Creator gefällt mir. Heute geht es um Wahrnehmung.",
                  "Wir wollen erklären wie gute Bedingungen im Alltag dazu führen dass mehr Kapazität für Freunde entsteht."]:
            self.assertFalse(context(self.nodes, q, "Software")["entscheidungen"])

    def test_play_and_creator(self):
        for topic, expected in [("Play", "Büchern"), ("Influencer", "Versuch")]:
            hints = context(self.nodes, topic)["entscheidungen"]
            self.assertEqual(len(hints), 1)
            self.assertIn(expected, hints[0]["folgerung"])

    def test_model(self):
        item = context(self.nodes, "Zahlungswechsel am Kiosk")["kontext"][0]
        self.assertEqual(item["modell"]["id"], "holon")
        self.assertIn("Zahlungswechsel", item["umsetzung"])

    def test_comparison(self):
        scores = compare(self.nodes, [{"aktuell": "Dazu?", "vorher": "Basketball", "ziel": "erfolg"}])
        self.assertEqual((scores["alt_1"], scores["neu_1"]), (0, 1))
