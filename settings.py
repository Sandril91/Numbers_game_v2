"""Ustawienia gry z zapisem do pliku JSON."""
import json
import os


class Settings:
    """Przechowuje i utrwala ustawienia gry (jezyk, pytanie o zaklad)."""

    def __init__(self, path: str = "settings.json"):
        self.path = path
        self.language = "PL"
        self.ask_bet_mode = True
        self.load()

    def load(self) -> None:
        if not os.path.exists(self.path):
            return
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.language = data.get("language", self.language)
            self.ask_bet_mode = bool(data.get("ask_bet_mode", self.ask_bet_mode))
        except (json.JSONDecodeError, OSError):
            # Uszkodzony plik - zostajemy przy wartosciach domyslnych.
            pass

    def save(self) -> None:
        data = {"language": self.language, "ask_bet_mode": self.ask_bet_mode}
        try:
            with open(self.path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except OSError:
            pass
