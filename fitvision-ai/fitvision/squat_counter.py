"""State-machine logic for counting complete squat repetitions."""

from __future__ import annotations


class SquatCounter:

    """Count a rep after a standing -> squat -> standing cycle."""

    def __init__(
        self,
        bottom_angle: float = 105.0,
        top_angle: float = 155.0
    ) -> None:

        if not 0 < bottom_angle < top_angle <= 180:
            raise ValueError(
                "Angles must satisfy 0 < bottom_angle < top_angle <= 180."
            )

        self.bottom_angle = float(bottom_angle)
        self.top_angle = float(top_angle)

        self.reps = 0
        self.phase = "WAITING"

    def reset(self) -> None:

        """Reset the repetition count."""

        self.reps = 0
        self.phase = "WAITING"

    def update(self, knee_angle: float) -> str:

        """Update the counter using the current knee angle."""

        angle = float(knee_angle)

        if not 0 <= angle <= 180:
            return "Angle unavailable"

        if self.phase == "WAITING":

            if angle >= self.top_angle:
                self.phase = "UP"
                return "Ready - squat down"

            return "Stand upright to begin"

        if self.phase == "UP":

            if angle <= self.bottom_angle:
                self.phase = "DOWN"
                return "Good depth - stand up"

            return "Squat down"

        if angle >= self.top_angle:

            self.reps += 1
            self.phase = "UP"

            return "Rep completed!"

        if angle <= self.bottom_angle:
            return "Push up"

        return "Keep standing up"