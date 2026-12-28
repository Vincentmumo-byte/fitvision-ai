from __future__ import annotations

import csv

from datetime import datetime
from pathlib import Path

from fitvision.body_measurements import BodyMeasurements


FIELDNAMES = [
    "recorded_at",
    "height_cm",
    "arm_span_cm",
    "shoulder_width_cm",
    "left_arm_length_cm",
    "right_arm_length_cm",
    "left_leg_length_cm",
    "right_leg_length_cm"
]


def save_measurements(
    log_path: str | Path,
    measurements: BodyMeasurements
) -> Path:

    path = Path(log_path).expanduser()

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    needs_header = (
        not path.exists()
        or path.stat().st_size == 0
    )

    def formatted(value: float | None) -> str:
        return "" if value is None else f"{value:.1f}"

    row = {

        "recorded_at":
            datetime.now().astimezone().isoformat(
                timespec="seconds"
            ),

        "height_cm":
            formatted(measurements.height_cm),

        "arm_span_cm":
            formatted(measurements.arm_span_cm),

        "shoulder_width_cm":
            formatted(measurements.shoulder_width_cm),

        "left_arm_length_cm":
            formatted(measurements.left_arm_length_cm),

        "right_arm_length_cm":
            formatted(measurements.right_arm_length_cm),

        "left_leg_length_cm":
            formatted(measurements.left_leg_length_cm),

        "right_leg_length_cm":
            formatted(measurements.right_leg_length_cm)
    }

    with path.open(
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=FIELDNAMES
        )

        if needs_header:
            writer.writeheader()

        writer.writerow(row)

    return path