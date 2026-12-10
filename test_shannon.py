import unittest
import shannon as m

class T(unittest.TestCase):
    def test_fair_bit(self):
        self.assertAlmostEqual(m.shannon([0.5, 0.5]), 1.0)

    def test_certain(self):
        self.assertAlmostEqual(m.shannon([1.0, 0.0]), 0.0)

    def test_bad(self):
        with self.assertRaises(ValueError):
            m.shannon([0.2, 0.2])


if __name__ == "__main__":
    unittest.main()
