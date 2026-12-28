"""Small geometry helpers used by the movement analyser."""

from __future__ import annotations

import math
from typing import Sequence

Point2D = Sequence[float]


def calculate_angle(
    point_a: Point2D,
    point_b: Point2D,
    point_c: Point2D
) -> float:

    """Return angle ABC in degrees."""

    vector_ba = (
        float(point_a[0]) - float(point_b[0]),
        float(point_a[1]) - float(point_b[1])
    )

    vector_bc = (
        float(point_c[0]) - float(point_b[0]),
        float(point_c[1]) - float(point_b[1])
    )

    length_ba = math.hypot(*vector_ba)
    length_bc = math.hypot(*vector_bc)

    if length_ba == 0 or length_bc == 0:
        raise ValueError(
            "Cannot calculate an angle when two points are identical."
        )

    dot_product = (
        vector_ba[0] * vector_bc[0]
        + vector_ba[1] * vector_bc[1]
    )

    cosine = dot_product / (length_ba * length_bc)

    cosine = max(-1.0, min(1.0, cosine))

    return math.degrees(math.acos(cosine))