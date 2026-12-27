import unittest
from captions import render, stamp


class TestCaption(unittest.TestCase):
    def test_long_video(self):
        self.assertEqual(stamp(360123), "1:00:01.23")

    def test_overlap(self):
        with self.assertRaises(ValueError):
            render([[0, 1, "a", 600], [.9, 2, "b", 600]])

    def test_word(self):
        self.assertIn("árvíz", render([[0, .2, "árvíz", 750]]))
