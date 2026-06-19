"""Pojedynczy wpis w Hall of Fame."""
from dataclasses import dataclass

from difficulty import Difficulty
from game_mode import GameMode


@dataclass
class ScoreEntry:
    """Wynik jednej rozgrywki zapisywany w Hall of Fame."""

    nick: str
    difficulty: Difficulty
    attempts: int
    time_seconds: float
    game_mode: GameMode
    bet_mode: bool

    @property
    def sort_key(self):
        """Lepszy wynik = mniej prób; przy remisie krótszy czas."""
        return (self.attempts, self.time_seconds)
