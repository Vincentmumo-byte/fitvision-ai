from __future__ import annotations

import json
import math

from pathlib import Path
from typing import Any

import cv2


def pixels_per_cm_from_reference(
    point_a: tuple[float, float],
    point_b: tuple[float, float],
    reference_length_cm: float
) -> float:

    if reference_length_cm <= 0:
        raise ValueError("Reference length must be positive.")

    pixel_distance = math.dist(point_a, point_b)

    if pixel_distance <= 1:
        raise ValueError("Calibration points are too close.")

    return pixel_distance / reference_length_cm


class ScaleCalibration:

    def __init__(
        self,
        reference_length_cm: float,
        save_path: str | Path
    ) -> None:

        if reference_length_cm <= 0:
            raise ValueError("Reference length must be positive.")

        self.reference_length_cm = float(reference_length_cm)
        self.save_path = Path(save_path)

        self.points: list[tuple[int, int]] = []
        self.active = False
        self.pixels_per_cm: float | None = None

        self.message = "Not calibrated - press C"

        self._load()

    @property
    def is_calibrated(self) -> bool:
        return self.pixels_per_cm is not None

    def _load(self) -> None:

        if not self.save_path.is_file():
            return

        try:
            data = json.loads(
                self.save_path.read_text(encoding="utf-8")
            )

            saved_length = float(data["reference_length_cm"])
            scale = float(data["pixels_per_cm"])

            if (
                math.isclose(
                    saved_length,
                    self.reference_length_cm
                )
                and scale > 0
            ):
                self.pixels_per_cm = scale

                self.message = (
                    f"Calibrated: {scale:.2f} pixels/cm"
                )

        except (
            OSError,
            ValueError,
            TypeError,
            KeyError,
            json.JSONDecodeError
        ):
            self.message = "Calibration unreadable - press C"

    def start(self) -> None:

        self.points = []
        self.active = True

        self.message = (
            f"Click both ends of your "
            f"{self.reference_length_cm:g} cm reference"
        )

    def handle_mouse(
        self,
        event: int,
        x: int,
        y: int,
        flags: int,
        userdata: Any = None
    ) -> None:

        del flags, userdata

        if (
            not self.active
            or event != cv2.EVENT_LBUTTONDOWN
        ):
            return

        self.points.append((int(x), int(y)))

        if len(self.points) == 1:
            self.message = "First point saved - click the other end"
            return

        try:
            self.pixels_per_cm = pixels_per_cm_from_reference(
                self.points[0],
                self.points[1],
                self.reference_length_cm
            )

            self.save_path.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            payload = {
                "reference_length_cm": self.reference_length_cm,
                "pixels_per_cm": self.pixels_per_cm
            }

            self.save_path.write_text(
                json.dumps(payload, indent=2),
                encoding="utf-8"
            )

            self.message = (
                f"Calibration saved: "
                f"{self.pixels_per_cm:.2f} pixels/cm"
            )

        except (OSError, ValueError) as exc:
            self.pixels_per_cm = None
            self.message = f"Calibration failed: {exc}"

        finally:
            self.active = False

    def draw(self, frame: Any) -> None:

        for point in self.points:
            cv2.circle(
                frame,
                point,
                7,
                (0, 200, 255),
                -1
            )

        if len(self.points) == 2:
            cv2.line(
                frame,
                self.points[0],
                self.points[1],
                (0, 200, 255),
                2
            )

        cv2.rectangle(
            frame,
            (8, 165),
            (frame.shape[1] - 8, 205),
            (25, 30, 38),
            -1
        )

        cv2.putText(
            frame,
            self.message[:90],
            (18, 191),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.48,
            (255, 255, 255),
            1,
            cv2.LINE_AA
        )