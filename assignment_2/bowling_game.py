"""
Bowling Game Implementation
A module for calculating bowling game scores.
"""

class BowlingGame:
    """Represents a bowling game and calculates the total score."""

    def __init__(self):
        """Initialize a new bowling game."""
        self.rolls = []
        self.current_roll = 0

    def roll(self, pins):
        """Record the number of pins knocked down in a roll."""
        self.rolls.append(pins)
        self.current_roll += 1

    def score(self):
        """Calculate and return the total score for the game."""
        score = 0
        frame_index = 0

        for frame in range(10):
            if self._is_strike(frame_index):
                score += 10 + self._strike_bonus(frame_index)
                frame_index += 1
            elif self._is_spare(frame_index):
                score += 10 + self._spare_bonus(frame_index)
                frame_index += 2
            else:
                score += self.rolls[frame_index] + self.rolls[frame_index + 1]
                frame_index += 2

        return score

    def _is_strike(self, frame_index):
        """Check if the current roll is a strike."""
        return self.rolls[frame_index] == 10

    def _is_spare(self, frame_index):
        """Check if the current frame is a spare."""
        return self.rolls[frame_index] + self.rolls[frame_index + 1] == 10

    def _strike_bonus(self, frame_index):
        """Return the bonus score for a strike."""
        return self.rolls[frame_index + 1] + self.rolls[frame_index + 2]

    def _spare_bonus(self, frame_index):
        """Return the bonus score for a spare."""
        return self.rolls[frame_index + 2]