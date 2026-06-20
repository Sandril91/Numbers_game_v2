"""Logika pojedynczej rozgrywki."""
import random
import time

from ascii_art import AsciiArt
from difficulty import Difficulty
from game_mode import GameMode
from score_entry import ScoreEntry

# Roznica gracz-cel powyzej tej wartosci uznawana jest za "duza".
_BIG_GAP = 20
# Po ilu strzalach NG+ przelosowuje liczbe - zaleznie od poziomu trudnosci.
_RESHUFFLE_BY_DIFFICULTY = {
    Difficulty.EASY: 6,
    Difficulty.MEDIUM: 7,
    Difficulty.HARD: 8,
}


class Game:
    """Prowadzi jedna rozgrywke i zapisuje wynik do Hall of Fame."""

    def __init__(self, difficulty: Difficulty, game_mode: GameMode,
                 bet_mode: bool, bet_max_tries: int,
                 hall_of_fame, localization):
        self.difficulty = difficulty
        self.game_mode = game_mode
        # Tryb zakladu jest niedostepny w Nowej grze plus.
        self.bet_mode = bet_mode and game_mode == GameMode.STANDARD
        self.bet_max_tries = bet_max_tries
        self.hof = hall_of_fame
        self.loc = localization

        self.attempts = 0
        self.secret = self._draw_number()
        # Stala czestotliwosc przelosowania zalezna od poziomu (6/7/8).
        self._reshuffle_interval = _RESHUFFLE_BY_DIFFICULTY[difficulty]
        self._shots_left_to_reshuffle = (
            self._reshuffle_interval
            if game_mode == GameMode.NEW_GAME_PLUS else None
        )

    def _draw_number(self) -> int:
        return random.randint(self.difficulty.low, self.difficulty.high)

    def _read_guess(self):
        """Czyta liczbe od gracza; zwraca None przy bledzie."""
        raw = input("> ").strip()
        try:
            return int(raw)
        except ValueError:
            print(self.loc.t("invalid_number"))
            return None

    def _hint(self, guess: int) -> None:
        gap = abs(guess - self.secret)
        if guess < self.secret:
            category = "too_low_big" if gap > _BIG_GAP else "too_low_small"
        else:
            category = "too_high_big" if gap > _BIG_GAP else "too_high_small"
        print(random.choice(self.loc.messages(category)))

    def _maybe_reshuffle(self) -> None:
        """W NG+ co 6-8 strzalow losuje nowa ukryta liczbe."""
        if self._shots_left_to_reshuffle is None:
            return
        self._shots_left_to_reshuffle -= 1
        if self._shots_left_to_reshuffle <= 0:
            self.secret = self._draw_number()
            self._shots_left_to_reshuffle = self._reshuffle_interval
            print(self.loc.t("reshuffle"))

    def run(self) -> None:
        AsciiArt.clear_screen()
        print(self.loc.t("guess_between",
                         low=self.difficulty.low, high=self.difficulty.high))
        start = time.monotonic()

        while True:
            print()
            print(self.loc.t("attempt", n=self.attempts + 1))

            guess = self._read_guess()
            if guess is None:
                continue
            self.attempts += 1

            if guess == self.secret:
                self._handle_win(start)
                break

            self._hint(guess)
            self._maybe_reshuffle()

            if self.bet_mode:
                if self.attempts >= self.bet_max_tries:
                    print(self.loc.t("bet_lost", secret=self.secret))
                    time.sleep(2)
                    break
                print(self.loc.t("bet_remaining",
                                 n=self.bet_max_tries - self.attempts))

    def _handle_win(self, start_time: float) -> None:
        duration = time.monotonic() - start_time
        print(random.choice(self.loc.messages("win")))
        print(self.loc.t("game_won", attempts=self.attempts))
        print(self.loc.t("game_duration", seconds=f"{duration:.1f}"))

        nick = input(self.loc.t("win_enter_nick")).strip() or "???"
        entry = ScoreEntry(
            nick=nick,
            difficulty=self.difficulty,
            attempts=self.attempts,
            time_seconds=round(duration, 1),
            game_mode=self.game_mode,
            bet_mode=self.bet_mode,
        )
        self.hof.add(entry)
