from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import cv2
import numpy as np


# MediaPipe body landmark indexes

LEFT_SHOULDER = 11
RIGHT_SHOULDER = 12

LEFT_ELBOW = 13
RIGHT_ELBOW = 14

LEFT_WRIST = 15
RIGHT_WRIST = 16

LEFT_INDEX = 19
RIGHT_INDEX = 20

LEFT_HIP = 23
RIGHT_HIP = 24

LEFT_KNEE = 25
RIGHT_KNEE = 26

LEFT_ANKLE = 27
RIGHT_ANKLE = 28


@dataclass(frozen=True)
class BodyMeasurements:

    height_cm: float | None = None

    arm_span_cm: float | None = None

    shoulder_width_cm: float | None = None

    left_arm_length_cm: float | None = None

    right_arm_length_cm: float | None = None

    left_leg_length_cm: float | None = None

    right_leg_length_cm: float | None = None

    person_box: tuple[int, int, int, int] | None = None


def _visible_point(
    landmarks: list[Any],
    index: int,
    width: int,
    height: int,
    threshold: float
) -> tuple[float, float] | None:

    if index >= len(landmarks):
        return None

    landmark = landmarks[index]

    visibility = getattr(
        landmark,
        "visibility",
        None
    )

    presence = getattr(
        landmark,
        "presence",
        None
    )

    scores = [
        float(value)
        for value in (visibility, presence)
        if value is not None
    ]

    if scores and min(scores) < threshold:
        return None

    return (
        float(landmark.x) * width,
        float(landmark.y) * height
    )


def _distance_cm(
    first: tuple[float, float] | None,
    second: tuple[float, float] | None,
    pixels_per_cm: float
) -> float | None:

    if (
        first is None
        or second is None
        or pixels_per_cm <= 0
    ):
        return None

    distance = np.hypot(
        second[0] - first[0],
        second[1] - first[1]
    )

    return float(distance / pixels_per_cm)


def _path_length_cm(
    points: tuple,
    pixels_per_cm: float
) -> float | None:

    if any(point is None for point in points):
        return None

    pixels = sum(
        float(
            np.hypot(
                second[0] - first[0],
                second[1] - first[1]
            )
        )
        for first, second in zip(
            points,
            points[1:]
        )
    )

    return pixels / pixels_per_cm


def _largest_person_box(
    segmentation_mask: Any,
    frame_width: int,
    frame_height: int,
    threshold: float = 0.5
) -> tuple[int, int, int, int] | None:

    if segmentation_mask is None:
        return None

    mask = np.asarray(
        segmentation_mask,
        dtype=np.float32
    ).squeeze()

    if mask.ndim != 2 or mask.size == 0:
        return None

    if mask.shape != (frame_height, frame_width):
        mask = cv2.resize(
            mask,
            (frame_width, frame_height),
            interpolation=cv2.INTER_LINEAR
        )

    binary = (
        mask >= threshold
    ).astype(np.uint8)

    count, labels, stats, centroids = (
        cv2.connectedComponentsWithStats(
            binary,
            connectivity=8
        )
    )

    if count <= 1:
        return None

    areas = stats[1:, cv2.CC_STAT_AREA]

    largest_label = 1 + int(np.argmax(areas))

    x = int(stats[largest_label, cv2.CC_STAT_LEFT])
    y = int(stats[largest_label, cv2.CC_STAT_TOP])

    width = int(stats[largest_label, cv2.CC_STAT_WIDTH])
    height = int(stats[largest_label, cv2.CC_STAT_HEIGHT])

    if width < 5 or height < 5:
        return None

    return x, y, width, height


def estimate_body_measurements(
    landmarks: list[Any],
    segmentation_mask: Any,
    frame_width: int,
    frame_height: int,
    pixels_per_cm: float | None,
    visibility_threshold: float = 0.5
) -> BodyMeasurements:

    box = _largest_person_box(
        segmentation_mask,
        frame_width,
        frame_height
    )

    if pixels_per_cm is None or pixels_per_cm <= 0:
        return BodyMeasurements(person_box=box)

    def point(index: int):
        return _visible_point(
            landmarks,
            index,
            frame_width,
            frame_height,
            visibility_threshold
        )

    ls = point(LEFT_SHOULDER)
    rs = point(RIGHT_SHOULDER)

    le = point(LEFT_ELBOW)
    re = point(RIGHT_ELBOW)

    lw = point(LEFT_WRIST)
    rw = point(RIGHT_WRIST)

    li = point(LEFT_INDEX)
    ri = point(RIGHT_INDEX)

    lh = point(LEFT_HIP)
    rh = point(RIGHT_HIP)

    lk = point(LEFT_KNEE)
    rk = point(RIGHT_KNEE)

    la = point(LEFT_ANKLE)
    ra = point(RIGHT_ANKLE)

    height_cm = None

    if box is not None:
        _x, _y, _width, pixel_height = box
        height_cm = pixel_height / pixels_per_cm

    return BodyMeasurements(

        height_cm=height_cm,

        arm_span_cm=_distance_cm(
            li, ri, pixels_per_cm
        ),

        shoulder_width_cm=_distance_cm(
            ls, rs, pixels_per_cm
        ),

        left_arm_length_cm=_path_length_cm(
            (ls, le, lw),
            pixels_per_cm
        ),

        right_arm_length_cm=_path_length_cm(
            (rs, re, rw),
            pixels_per_cm
        ),

        left_leg_length_cm=_path_length_cm(
            (lh, lk, la),
            pixels_per_cm
        ),

        right_leg_length_cm=_path_length_cm(
            (rh, rk, ra),
            pixels_per_cm
        ),

        person_box=box
    )