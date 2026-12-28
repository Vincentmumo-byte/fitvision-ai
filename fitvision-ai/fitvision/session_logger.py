"""Append workout session summaries to a CSV file."""

from __future__ import annotations

import csv

from datetime import datetime
from pathlib import Path


FIELDNAMES = (
    "started_at",
    "reps",
    "duration_seconds"
)


def save_session(
    log_path: str | Path,
    reps: int,
    duration_seconds: float,
    started_at: float
) -> Path:

    """Append one session row and return the CSV path."""

    path = Path(log_path).expanduser()

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    needs_header = (
        not path.exists()
        or path.stat().st_size == 0
    )

    started = datetime.fromtimestamp(
        started_at
    ).astimezone().isoformat(timespec="seconds")

    with path.open(
        "a",
        newline="",
        encoding="utf-8"
    ) as csv_file:

        writer = csv.DictWriter(
            csv_file,
            fieldnames=FIELDNAMES
        )

        if needs_header:
            writer.writeheader()

        writer.writerow({
            "started_at": started,
            "reps": int(reps),
            "duration_seconds": round(
                float(duration_seconds), 1
            )
        })

    return path