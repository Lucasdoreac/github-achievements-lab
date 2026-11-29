import unittest
from progress import progress


class ProgressTests(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(progress(0, 32), (32, 0.0))

    def test_halfway(self):
        self.assertEqual(progress(16, 32), (16, 50.0))

    def test_above_target(self):
        self.assertEqual(progress(40, 32), (0, 100.0))

    def test_invalid(self):
        for value, target in ((-1, 32), (0, 0)):
            with self.assertRaises(ValueError):
                progress(value, target)


if __name__ == "__main__":
    unittest.main()
