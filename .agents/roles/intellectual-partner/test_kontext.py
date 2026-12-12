import unittest

from kontext import ROOT, check, load, select


class MemoryTest(unittest.TestCase):
    def setUp(self):
        self.nodes = load(ROOT / "gedaechtnis")

    def test_routing(self):
        for query, key in [("Muskelaufbau", "weltmodell"), ("Zyklus", "passung"),
                           ("Stipendium", "architekt"), ("müde", "wahrnehmung"),
                           ("Selbstoptimierung", "lebensbereiche"),
                           ("Freunde auf der Terrasse", "passung"),
                           ("Basketball", "erfolg"), ("Kapazitaet", "passung"),
                           ("Kirschbaum", "kirschbaum"), ("Nähe", "zugehoerigkeit"),
                           ("Wozu eigentlich Automatisierung?", "offene-tuer"),
                           ("Architekt", "architekt"), ("Wer darf gehen? Macht", "macht"), ("Areté", "arete"),
                           ("Fog of War", "evolution"), ("Sommer", "sommer"),
                           ("Wie war das mit der Lücke?", "arete")]:
            with self.subTest(query=query):
                result = select(self.nodes, query, 1)
                self.assertEqual([x["id"] for x in result], [key])
        self.assertIn("korrektur", select(self.nodes, "Basketball", 1)[0])
        self.assertEqual(select(self.nodes, "Was ist ein Quasar?", 1), [])

    def test_graph(self):
        seen = set()
        todo = ["wahrnehmung"]
        while todo:
            key = todo.pop()
            if key not in seen:
                seen.add(key)
                todo.extend(self.nodes[key]["verweise"])
        self.assertEqual(seen, set(self.nodes))

    def test_broken_link(self):
        self.nodes["arete"]["verweise"]["fehlt"] = "Test"
        with self.assertRaisesRegex(ValueError, "fehlt"):
            check(self.nodes, ROOT)
