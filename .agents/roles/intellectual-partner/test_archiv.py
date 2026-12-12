import unittest
from archiv import extract, find, topics


class ArchiveTest(unittest.TestCase):
    def test_only_text(self):
        self.assertEqual(extract('a.md', '---\nziel: X\n---\nText'), 'Text')
        self.assertEqual(extract('x.json', '{"posts":[{"message":"Tür"}]}'), 'Tür')
        self.assertEqual(extract('x.json', '[{"message":"Baum"}]'), 'Baum')

    def test_matching(self):
        docs = [('1.md', 'Tür\nZuhause'), ('2.md', 'Tür')]
        self.assertEqual([p for _, p, _ in find(docs, ['tuer', 'zuhause'], 4)], ['1.md'])
        scores = dict(topics(docs, {'haus': 'zuhause'}))
        self.assertIn('haus', scores['1.md'])
        self.assertFalse(scores['2.md'])
