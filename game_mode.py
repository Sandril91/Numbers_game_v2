"""Tryby rozgrywki."""
from enum import Enum


class GameMode(Enum):
    """Tryb gry: standardowy lub Nowa gra plus."""

    STANDARD = "standard"
    NEW_GAME_PLUS = "ngplus"
