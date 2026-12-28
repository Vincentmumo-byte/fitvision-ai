import unittest

from fitvision.geometry import calculate_angle


class CalculateAngleTests(unittest.TestCase):

    def test_right_angle(self):

        self.assertAlmostEqual(
            calculate_angle(
                (1, 0),
                (0, 0),
                (0, 1)
            ),
            90.0
        )

    def test_straight_angle(self):

        self.assertAlmostEqual(
            calculate_angle(
                (-1, 0),
                (0, 0),
                (1, 0)
            ),
            180.0
        )

    def test_zero_length_vector_raises(self):

        with self.assertRaises(ValueError):

            calculate_angle(
                (0, 0),
                (0, 0),
                (1, 0)
            )


if __name__ == "__main__":
    unittest.main()