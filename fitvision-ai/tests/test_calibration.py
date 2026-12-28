import tempfile
import unittest

from pathlib import Path

import cv2

from fitvision.calibration import (
    pixels_per_cm_from_reference,
    ScaleCalibration
)


class CalibrationTests(unittest.TestCase):

    def test_scale_from_known_reference(self):

        scale = pixels_per_cm_from_reference(
            (0, 0),
            (200, 0),
            100
        )

        self.assertAlmostEqual(
            scale,
            2.0
        )

    def test_invalid_reference_length(self):

        with self.assertRaises(ValueError):

            pixels_per_cm_from_reference(
                (0, 0),
                (200, 0),
                0
            )

    def test_scale_is_saved_and_loaded(self):

        with tempfile.TemporaryDirectory() as folder:

            path = Path(folder) / "calibration.json"

            calibration = ScaleCalibration(
                100,
                path
            )

            calibration.start()

            calibration.handle_mouse(
                cv2.EVENT_LBUTTONDOWN,
                10,
                10,
                0
            )

            calibration.handle_mouse(
                cv2.EVENT_LBUTTONDOWN,
                210,
                10,
                0
            )

            self.assertTrue(
                calibration.is_calibrated
            )

            loaded = ScaleCalibration(
                100,
                path
            )

            self.assertAlmostEqual(
                loaded.pixels_per_cm,
                2.0
            )


if __name__ == "__main__":
    unittest.main()