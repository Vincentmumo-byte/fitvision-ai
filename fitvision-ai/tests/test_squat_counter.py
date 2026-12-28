import unittest

from fitvision.squat_counter import SquatCounter


class SquatCounterTests(unittest.TestCase):

    def test_counts_only_after_standing_squat_standing_cycle(self):

        counter = SquatCounter(
            bottom_angle=105,
            top_angle=155
        )

        counter.update(170)

        counter.update(100)

        self.assertEqual(counter.reps, 0)

        counter.update(170)

        self.assertEqual(counter.reps, 1)

    def test_does_not_count_twice_without_another_squat(self):

        counter = SquatCounter()

        counter.update(170)
        counter.update(100)
        counter.update(170)
        counter.update(170)

        self.assertEqual(counter.reps, 1)

    def test_does_not_count_if_user_does_not_reach_depth(self):

        counter = SquatCounter()

        counter.update(170)
        counter.update(130)
        counter.update(170)

        self.assertEqual(counter.reps, 0)

    def test_reset(self):

        counter = SquatCounter()

        counter.update(170)
        counter.update(100)
        counter.update(170)

        counter.reset()

        self.assertEqual(counter.reps, 0)

        self.assertEqual(
            counter.phase,
            "WAITING"
        )

    def test_invalid_thresholds_raise(self):

        with self.assertRaises(ValueError):

            SquatCounter(
                bottom_angle=160,
                top_angle=100
            )


if __name__ == "__main__":
    unittest.main()