import unittest

from oxford import Oxford, ROOT, START


class OxfordTests(unittest.TestCase):
    def setUp(self):
        self.ox = Oxford(ROOT)

    def test_lookup(self):
        self.assertEqual(len(self.ox.levels), 2980)
        self.assertEqual([self.ox.level(w) for w in (' Street ', 'drop', 'spot')], ['A1', 'A2', 'B1'])
        self.assertEqual(self.ox.level('blocked'), self.ox.level('block'))
        self.assertIsNone(self.ox.level('side entrance'))
        self.assertEqual(self.ox.level('ice cream'), 'A1')

    def test_selection(self):
        check = self.ox.check
        self.assertFalse(check(['street', 'drop', 'pedestrian'], [], [], START))
        self.assertTrue(check(['street', 'pedestrian', 'side entrance'], [], [], START))
        self.assertTrue(check(['spot', 'abandon', 'absolutely'], [], [], START))
        self.assertTrue(check(['street', 'block', 'blocked'], [], [], START))
        self.assertTrue(check(['street', 'drop', 'spot'], [], ['SPOT'], START))
        prior = [{'word': 'block', 'dateAdded': '2026-12-14'}]
        self.assertTrue(check(['street', 'blocked', 'spot'], prior, [], START))


if __name__ == '__main__':
    unittest.main()
