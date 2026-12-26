import unittest

from csvstats import column_numbers, summarize


class TestSummarize(unittest.TestCase):
    def test_empty(self):
        self.assertIsNone(summarize([]))

    def test_odd_median(self):
        s = summarize([3, 1, 2])
        self.assertEqual((s["count"], s["min"], s["max"], s["median"]), (3, 1, 3, 2))

    def test_even_median(self):
        s = summarize([4, 1, 3, 2])
        self.assertEqual(s["median"], 2.5)

    def test_non_numeric_skipped(self):
        rows = [{"v": "1"}, {"v": "x"}, {"v": "3"}, {"v": ""}]
        self.assertEqual(list(column_numbers(rows, "v")), [1.0, 3.0])


if __name__ == "__main__":
    unittest.main()
