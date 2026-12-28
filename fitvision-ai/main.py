"""FitVision AI: real-time webcam squat counter."""

from __future__ import annotations

import argparse
import sys
import time

from pathlib import Path

import cv2

from fitvision.drawing import (
    draw_pose,
    draw_status_panel
)

from fitvision.pose_estimator import (
    PoseEstimator,
    select_knee_angle
)

from fitvision.session_logger import save_session
from fitvision.squat_counter import SquatCounter


PROJECT_ROOT = Path(__file__).resolve().parent

DEFAULT_MODEL = (
    PROJECT_ROOT / "models" / "pose_landmarker_full.task"
)

DEFAULT_LOG = (
    PROJECT_ROOT / "data" / "sessions" / "workouts.csv"
)


def parse_args() -> argparse.Namespace:

    parser = argparse.ArgumentParser(
        description=(
            "Track squat repetitions using your webcam "
            "and MediaPipe Pose Landmarker."
        )
    )

    parser.add_argument(
        "--camera",
        type=int,
        default=0,
        help="Webcam index (default: 0)."
    )

    parser.add_argument(
        "--model",
        type=Path,
        default=DEFAULT_MODEL,
        help=f"MediaPipe .task model path (default: {DEFAULT_MODEL})."
    )

    parser.add_argument(
        "--bottom-angle",
        type=float,
        default=105.0,
        help=(
            "Knee angle at or below which "
            "the squat's bottom position is reached."
        )
    )

    parser.add_argument(
        "--top-angle",
        type=float,
        default=155.0,
        help=(
            "Knee angle at or above which "
            "the standing position is reached."
        )
    )

    parser.add_argument(
        "--log-file",
        type=Path,
        default=DEFAULT_LOG,
        help=f"CSV session log path (default: {DEFAULT_LOG})."
    )

    return parser.parse_args()


def run() -> int:

    args = parse_args()

    if not args.model.is_file():

        print(
            "Pose model not found. Run: "
            "python scripts/download_model.py",
            file=sys.stderr
        )

        print(
            f"Expected model at: {args.model}",
            file=sys.stderr
        )

        return 1

    try:

        counter = SquatCounter(
            bottom_angle=args.bottom_angle,
            top_angle=args.top_angle
        )

    except ValueError as exc:

        print(
            f"Invalid squat thresholds: {exc}",
            file=sys.stderr
        )

        return 2

    camera = cv2.VideoCapture(args.camera)

    if not camera.isOpened():

        camera.release()

        print(
            f"Could not open camera {args.camera}. "
            "Check Windows camera permissions or try --camera 1.",
            file=sys.stderr
        )

        return 1

    # A modest resolution is friendlier to laptops.
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    session_started_at = time.time()

    start_monotonic = time.monotonic()

    previous_timestamp_ms = -1

    print(
        "FitVision AI is running. "
        "Press Q to quit or R to reset the rep counter."
    )

    print(
        "For better knee-angle estimates, "
        "stand side-on and keep your full body visible."
    )

    try:

        with PoseEstimator(args.model) as estimator:

            while True:

                success, frame = camera.read()

                if not success:

                    print(
                        "The camera did not return a frame; stopping."
                    )

                    break

                # Mirror the preview.
                frame = cv2.flip(frame, 1)

                frame_height, frame_width = frame.shape[:2]

                # Convert BGR to RGB.
                rgb_frame = cv2.cvtColor(
                    frame,
                    cv2.COLOR_BGR2RGB
                )

                # Generate timestamp.
                timestamp_ms = int(
                    (time.monotonic() - start_monotonic) * 1000
                )

                timestamp_ms = max(
                    timestamp_ms,
                    previous_timestamp_ms + 1
                )

                previous_timestamp_ms = timestamp_ms

                # Run pose estimation.
                result = estimator.detect(
                    rgb_frame,
                    timestamp_ms
                )

                landmarks = (
                    result.pose_landmarks[0]
                    if result.pose_landmarks
                    else None
                )

                knee_angle = None

                feedback = (
                    "Move back until your full body is visible"
                )

                if landmarks is not None:

                    # Draw the body skeleton.
                    draw_pose(
                        frame,
                        landmarks
                    )

                    # Calculate knee angle.
                    angle_data = select_knee_angle(
                        landmarks,
                        frame_width=frame_width,
                        frame_height=frame_height,
                        visibility_threshold=0.5
                    )

                    if angle_data is not None:

                        knee_angle, _selected_side = angle_data

                        # Update repetition counter.
                        feedback = counter.update(
                            knee_angle
                        )

                    else:

                        feedback = (
                            "Turn slightly sideways; "
                            "show hip, knee and ankle"
                        )

                # Calculate elapsed workout time.
                elapsed_seconds = (
                    time.monotonic() - start_monotonic
                )

                # Draw information on the screen.
                draw_status_panel(
                    frame,
                    reps=counter.reps,
                    knee_angle=knee_angle,
                    feedback=feedback,
                    elapsed_seconds=elapsed_seconds
                )

                # Display webcam.
                cv2.imshow(
                    "FitVision AI - Squat Tracker",
                    frame
                )

                key = cv2.waitKey(1) & 0xFF

                if key == ord("q"):
                    break

                if key == ord("r"):

                    counter.reset()

                    print("Rep counter reset.")

    except Exception as exc:

        print(
            f"FitVision AI stopped because of an error: {exc}",
            file=sys.stderr
        )

        return 1

    finally:

        camera.release()
        cv2.destroyAllWindows()

    # Save workout session.
    duration_seconds = max(
        0.0,
        time.time() - session_started_at
    )

    try:

        saved_to = save_session(
            log_path=args.log_file,
            reps=counter.reps,
            duration_seconds=duration_seconds,
            started_at=session_started_at
        )

        print(f"Session saved: {saved_to}")

        print(
            f"Completed squats: {counter.reps}"
        )

    except OSError as exc:

        print(
            f"Could not save the session log: {exc}",
            file=sys.stderr
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(run())