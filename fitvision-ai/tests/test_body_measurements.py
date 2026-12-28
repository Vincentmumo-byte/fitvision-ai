import unittest

from types import SimpleNamespace

import numpy as np

from fitvision.body_measurements import (
    estimate_body_measurements
)


def make_landmarks():

    points = [
        SimpleNamespace(
            x=0.5,
            y=0.5,
            visibility=1.0,
            presence=1.0
        )
        for _ in range(33)
    ]

    coordinates = {

        11: (0.35, 0.30),
        12: (0.65, 0.30),

        13: (0.20, 0.30),
        14: (0.80, 0.30),

        15: (0.08, 0.30),
        16: (0.92, 0.30),

        19: (0.05, 0.30),
        20: (0.95, 0.30),

        23: (0.42, 0.55),
        24: (0.58, 0.55),

        25: (0.42, 0.75),
        26: (0.58, 0.75),

        27: (0.42, 0.95),
        28: (0.58, 0.95)
    }

    for index, (x, y) in coordinates.items():
        points[index].x = x
        points[index].y = y

    return points


class BodyMeasurementTests(unittest.TestCase):

    def test_calibrated_measurements(self):

        mask = np.zeros(
            (100, 100),
            dtype=np.float32
        )

        mask[5:96, 20:81] = 1.0

        result = estimate_body_measurements(
            make_landmarks(),
            mask,
            100,
            100,
            pixels_per_cm=2.0
        )

        self.assertAlmostEqual(
            result.height_cm,
            45.5
        )

        self.assertAlmostEqual(
            result.arm_span_cm,
            45.0
        )

        self.assertIsNotNone(
            result.shoulder_width_cm
        )

        self.assertIsNotNone(
            result.person_box
        )

    def test_measurements_require_calibration(self):

        mask = np.ones(
            (100, 100),
            dtype=np.float32
        )

        result = estimate_body_measurements(
            make_landmarks(),
            mask,
            100,
            100,
            pixels_per_cm=None
        )

        self.assertIsNone(
            result.height_cm
        )

        self.assertIsNotNone(
            result.person_box
        )


if __name__ == "__main__":
    unittest.main()