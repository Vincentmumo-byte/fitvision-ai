"""Download the MediaPipe Pose Landmarker Full model bundle."""

from __future__ import annotations

import sys

from pathlib import Path

from urllib.error import URLError
from urllib.request import Request, urlopen


PROJECT_ROOT = Path(__file__).resolve().parents[1]

MODEL_DIR = PROJECT_ROOT / "models"

MODEL_PATH = MODEL_DIR / "pose_landmarker_full.task"

MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/pose_landmarker/"
    "pose_landmarker_full/float16/1/pose_landmarker_full.task"
)


def main() -> int:

    MODEL_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    if (
        MODEL_PATH.exists()
        and MODEL_PATH.stat().st_size > 1_000_000
    ):

        print(f"Model already exists: {MODEL_PATH}")
        return 0

    request = Request(
        MODEL_URL,
        headers={
            "User-Agent": "FitVision-AI/0.1"
        }
    )

    temporary_path = MODEL_PATH.with_suffix(
        ".task.download"
    )

    try:

        print(
            "Downloading MediaPipe Pose Landmarker Full model..."
        )

        with (
            urlopen(request, timeout=60) as response,
            temporary_path.open("wb") as output
        ):

            total = response.headers.get("Content-Length")

            total_bytes = (
                int(total)
                if total and total.isdigit()
                else None
            )

            downloaded = 0

            while True:

                chunk = response.read(1024 * 1024)

                if not chunk:
                    break

                output.write(chunk)

                downloaded += len(chunk)

                if total_bytes:

                    percent = (
                        downloaded * 100 / total_bytes
                    )

                    print(
                        f"\rDownloaded {percent:5.1f}%",
                        end="",
                        flush=True
                    )

        print()

        if temporary_path.stat().st_size < 1_000_000:
            raise RuntimeError(
                "The downloaded model file is unexpectedly small."
            )

        temporary_path.replace(MODEL_PATH)

        print(f"Model saved to: {MODEL_PATH}")

        return 0

    except (OSError, URLError, RuntimeError) as exc:

        temporary_path.unlink(missing_ok=True)

        print(
            f"Model download failed: {exc}",
            file=sys.stderr
        )

        print(
            f"You can download it manually from: {MODEL_URL}",
            file=sys.stderr
        )

        return 1


if __name__ == "__main__":
    raise SystemExit(main())