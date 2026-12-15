"""Offline checks for the geometric portion of Lab 4."""

import itertools
import math
import unittest

from labs.lab04_localization import LANDMARKS, grid_cell, trilaterate


class LocalizationTests(unittest.TestCase):
    def test_three_landmark_combinations(self):
        position = (-0.3048, 0.3048)
        for colors in itertools.combinations(LANDMARKS, 3):
            with self.subTest(colors=colors):
                distances = {
                    color: math.dist(position, LANDMARKS[color]) for color in colors
                }
                x, y = trilaterate(distances)
                self.assertAlmostEqual(x, position[0])
                self.assertAlmostEqual(y, position[1])
                self.assertEqual(grid_cell(x, y), 6)

    def test_outside_grid(self):
        self.assertIsNone(grid_cell(100, 0))

    def test_invalid_measurements(self):
        with self.assertRaises(ValueError):
            trilaterate({"yellow": 1.0, "red": 1.0, "green": -1.0})
        with self.assertRaises(ValueError):
            trilaterate({"yellow": 1.0})


if __name__ == "__main__":
    unittest.main()
