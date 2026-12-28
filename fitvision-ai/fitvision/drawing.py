"""OpenCV drawing functions for the pose skeleton and status panel."""

from __future__ import annotations

from typing import Any

import cv2


POSE_CONNECTIONS = (
    (11, 12),
    (11, 13), (13, 15),
    (12, 14), (14, 16),
    (11, 23), (12, 24), (23, 24),
    (23, 25), (25, 27),
    (24, 26), (26, 28),
    (27, 29), (29, 31),
    (28, 30), (30, 32),
)


def _visible(
    landmark: Any,
    threshold: float
) -> bool:

    confidence = getattr(
        landmark,
        "visibility",
        1.0
    )

    return (
        confidence is None
        or float(confidence) >= threshold
    )


def draw_pose(
    frame: Any,
    landmarks: list[Any],
    visibility_threshold: float = 0.5
) -> None:

    """Draw body joints and skeleton connections."""

    height, width = frame.shape[:2]

    for start_index, end_index in POSE_CONNECTIONS:

        if end_index >= len(landmarks):
            continue

        start = landmarks[start_index]
        end = landmarks[end_index]

        if not (
            _visible(start, visibility_threshold)
            and _visible(end, visibility_threshold)
        ):
            continue

        start_point = (
            int(start.x * width),
            int(start.y * height)
        )

        end_point = (
            int(end.x * width),
            int(end.y * height)
        )

        cv2.line(
            frame,
            start_point,
            end_point,
            (70, 220, 120),
            3,
            cv2.LINE_AA
        )

    for landmark in landmarks:

        if not _visible(landmark, visibility_threshold):
            continue

        x = int(landmark.x * width)
        y = int(landmark.y * height)

        if 0 <= x < width and 0 <= y < height:

            cv2.circle(
                frame,
                (x, y),
                4,
                (30, 90, 255),
                -1,
                cv2.LINE_AA
            )


def draw_status_panel(
    frame: Any,
    reps: int,
    knee_angle: float | None,
    feedback: str,
    elapsed_seconds: float
) -> None:

    """Draw live workout information."""

    height, width = frame.shape[:2]

    panel_width = min(
        430,
        max(330, width - 20)
    )

    panel_height = 154

    overlay = frame.copy()

    cv2.rectangle(
        overlay,
        (10, 10),
        (10 + panel_width, 10 + panel_height),
        (20, 25, 32),
        -1
    )

    cv2.addWeighted(
        overlay,
        0.78,
        frame,
        0.22,
        0,
        frame
    )

    angle_text = (
        "--"
        if knee_angle is None
        else f"{knee_angle:.0f} deg"
    )

    minutes = int(elapsed_seconds // 60)
    seconds = int(elapsed_seconds % 60)

    cv2.putText(
        frame,
        "FITVISION AI | SQUAT TRACKER",
        (22, 38),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.62,
        (245, 245, 245),
        2,
        cv2.LINE_AA
    )

    cv2.putText(
        frame,
        f"REPS: {reps}",
        (22, 76),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.95,
        (80, 235, 140),
        2,
        cv2.LINE_AA
    )

    cv2.putText(
        frame,
        f"KNEE ANGLE: {angle_text}",
        (190, 76),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.58,
        (245, 245, 245),
        2,
        cv2.LINE_AA
    )

    cv2.putText(
        frame,
        f"TIME: {minutes:02d}:{seconds:02d}",
        (22, 108),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.58,
        (220, 220, 220),
        2,
        cv2.LINE_AA
    )

    cv2.putText(
        frame,
        feedback[:48],
        (22, 140),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.53,
        (80, 220, 245),
        2,
        cv2.LINE_AA
    )

    help_text = "Q: quit   R: reset reps"

    cv2.putText(
        frame,
        help_text,
        (max(10, width - 220), height - 16),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.48,
        (245, 245, 245),
        1,
        cv2.LINE_AA
    )