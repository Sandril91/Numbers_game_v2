"""Poziomy trudności gry."""
from enum import Enum


class Difficulty(Enum):
    """Poziom trudności jako zakres losowanych liczb (dół, góra)."""

    EASY = (1, 50)
    MEDIUM = (1, 100)
    HARD = (1, 250)

    @property
    def low(self) -> int:
        return self.value[0]

    @property
    def high(self) -> int:
        return self.value[1]

    @staticmethod
    def from_choice(choice: str):
        """Zwraca poziom trudności na podstawie znaku z menu ('1'-'3')."""
        mapping = {
            "1": Difficulty.EASY,
            "2": Difficulty.MEDIUM,
            "3": Difficulty.HARD,
        }
        return mapping.get(choice)
