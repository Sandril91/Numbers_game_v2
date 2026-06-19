"""Punkt wejscia gry 'Zgadnij liczbe 2'."""
import os
import sys

from menu import Menu


def _setup_console() -> None:
    """Wlacza obsluge UTF-8 oraz kodow ANSI w konsoli Windows."""
    if os.name == "nt":
        os.system("")  # aktywuje sekwencje ANSI w terminalu Windows
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass


def main() -> None:
    _setup_console()
    Menu().run()


if __name__ == "__main__":
    main()
