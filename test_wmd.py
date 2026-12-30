import unittest
from io import StringIO
from wmd import rank


def sample(rows):
    return StringIO("project,budget,hours,fee_pct\n" + rows)


class RankingTests(unittest.TestCase):
    def test_sort_after_fees(self):
        rows = sample("A,100,2,50\nB,90,3,0")
        self.assertEqual(rank(rows), [("B", 90, 30), ("A", 50, 25)])

    def test_invalid_rows(self):
        for row in ["A,10,0,0", "B,-1,2,0", "C,1,1,101", "D,NaN,1,1", "E,1"]:
            with self.subTest(row=row), self.assertRaisesRegex(ValueError, "line 2"):
                rank(sample(row))

    def test_header(self):
        with self.assertRaises(ValueError):
            rank(StringIO("name,price"))
