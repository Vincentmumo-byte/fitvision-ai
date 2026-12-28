"""MediaPipe Tasks API wrapper and squat knee-angle extraction."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import mediapipe as mp

from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision

from fitvision.geometry import calculate_angle


# MediaPipe's 33 landmark indices.
LEFT_HIP, RIGHT_HIP = 23, 24
LEFT_KNEE, RIGHT_KNEE = 25, 26
LEFT_ANKLE, RIGHT_ANKLE = 27, 28


class PoseEstimator:
    """Owns a MediaPipe PoseLandmarker in VIDEO mode."""

    def __init__(self, model_path: str | Path) -> None:

        model_path = Path(model_path).expanduser().resolve()

        if not model_path.is_file():
            raise FileNotFoundError(
                f"Pose model does not exist: {model_path}"
            )

        base_options = mp_python.BaseOptions(
            model_asset_path=str(model_path)
        )

        options = vision.PoseLandmarkerOptions(
            base_options=base_options,
            running_mode=vision.RunningMode.VIDEO,
            num_poses=1,
            min_pose_detection_confidence=0.5,
            min_pose_presence_confidence=0.5,
            min_tracking_confidence=0.5,
        )

        self._landmarker = (
            vision.PoseLandmarker.create_from_options(options)
        )

    def detect(
        self,
        rgb_frame: Any,
        timestamp_ms: int
    ) -> Any:

        """Run pose estimation for one RGB video frame."""

        image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        return self._landmarker.detect_for_video(
            image,
            timestamp_ms
        )

    def close(self) -> None:
        self._landmarker.close()

    def __enter__(self) -> "PoseEstimator":
        return self

    def __exit__(
        self,
        exc_type: Any,
        exc_value: Any,
        traceback: Any
    ) -> None:

        self.close()


def _visibility(landmark: Any) -> float:

    """Return landmark visibility safely."""

    value = getattr(landmark, "visibility", None)

    return float(value) if value is not None else 1.0


def select_knee_angle(
    landmarks: list[Any],
    frame_width: int,
    frame_height: int,
    visibility_threshold: float = 0.5
) -> tuple[float, str] | None:

    """Calculate the clearest visible knee angle."""

    candidates = [
        ("left", LEFT_HIP, LEFT_KNEE, LEFT_ANKLE),
        ("right", RIGHT_HIP, RIGHT_KNEE, RIGHT_ANKLE),
    ]

    valid = []

    for side_name, hip_index, knee_index, ankle_index in candidates:

        try:
            hip = landmarks[hip_index]
            knee = landmarks[knee_index]
            ankle = landmarks[ankle_index]

        except (IndexError, TypeError):
            continue

        confidence = min(
            _visibility(hip),
            _visibility(knee),
            _visibility(ankle)
        )

        if confidence < visibility_threshold:
            continue

        point_a = (
            hip.x * frame_width,
            hip.y * frame_height
        )

        point_b = (
            knee.x * frame_width,
            knee.y * frame_height
        )

        point_c = (
            ankle.x * frame_width,
            ankle.y * frame_height
        )

        try:
            angle = calculate_angle(
                point_a,
                point_b,
                point_c
            )

        except ValueError:
            continue

        valid.append((
            confidence,
            angle,
            side_name
        ))

    if not valid:
        return None

    _confidence, angle, side_name = max(
        valid,
        key=lambda item: item[0]
    )

    return angle, side_name