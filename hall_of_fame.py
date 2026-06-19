"""Hall of Fame - zapis, odczyt i prezentacja najlepszych wynikow."""
import csv
import os

from difficulty import Difficulty
from game_mode import GameMode
from score_entry import ScoreEntry

# Kody ANSI do wyrozniania wpisow z trybu Nowa gra plus.
_YELLOW = "\033[93m"
_RESET = "\033[0m"

_HEADER = ["nick", "difficulty", "attempts", "time", "mode", "bet_mode"]


class HallOfFame:
    """Operuje na pliku CSV z wynikami i wypisuje TOP 5 na poziom."""

    TOP_N = 5

    def __init__(self, localization, path: str = "hall_of_fame.csv"):
        self.loc = localization
        self.path = path
        if not os.path.exists(self.path):
            self._write_all([])

    # --- operacje na pliku -------------------------------------------------
    def _write_all(self, entries) -> None:
        with open(self.path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(_HEADER)
            for e in entries:
                writer.writerow([
                    e.nick,
                    e.difficulty.name,
                    e.attempts,
                    f"{e.time_seconds:.1f}",
                    e.game_mode.name,
                    1 if e.bet_mode else 0,
                ])

    def _load_all(self):
        entries = []
        if not os.path.exists(self.path):
            return entries
        try:
            with open(self.path, "r", newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    try:
                        entries.append(ScoreEntry(
                            nick=row["nick"],
                            difficulty=Difficulty[row["difficulty"]],
                            attempts=int(row["attempts"]),
                            time_seconds=float(row["time"]),
                            game_mode=GameMode[row["mode"]],
                            bet_mode=row["bet_mode"] == "1",
                        ))
                    except (KeyError, ValueError):
                        # Pomijamy uszkodzony wiersz.
                        continue
        except OSError:
            pass
        return entries

    # --- API --------------------------------------------------------------
    def has_any_scores(self) -> bool:
        return len(self._load_all()) > 0

    def add(self, entry: ScoreEntry) -> None:
        entries = self._load_all()
        entries.append(entry)
        self._write_all(entries)

    def clear(self) -> None:
        self._write_all([])

    def top_for_difficulty(self, difficulty: Difficulty):
        scores = [e for e in self._load_all() if e.difficulty == difficulty]
        scores.sort(key=lambda e: e.sort_key)
        return scores[: self.TOP_N]

    # --- prezentacja ------------------------------------------------------
    def print_scores(self, difficulty: Difficulty) -> None:
        diff_name = self.loc.t(f"diff_{difficulty.name}")
        print(self.loc.t("hof_header", difficulty=diff_name))
        print()

        top = self.top_for_difficulty(difficulty)
        if not top:
            print("  " + self.loc.t("hof_no_scores"))
            return

        header = "  {:<4}{:<16}{:<8}{:<10}{}".format(
            self.loc.t("hof_col_rank"),
            self.loc.t("hof_col_nick"),
            self.loc.t("hof_col_attempts"),
            self.loc.t("hof_col_time"),
            self.loc.t("hof_col_mode"),
        )
        print(header)
        print("  " + "-" * 46)

        for rank, e in enumerate(top, start=1):
            is_ngplus = e.game_mode == GameMode.NEW_GAME_PLUS
            mode_label = self.loc.t("ngplus_badge") if is_ngplus else "-"
            row = "  {:<4}{:<16}{:<8}{:<10}{}".format(
                rank, e.nick, e.attempts, f"{e.time_seconds:.1f}", mode_label
            )
            # Wpisy z Nowej gry plus dodatkowo wyrozniamy na liscie.
            if is_ngplus:
                print(f"{_YELLOW}{row}{_RESET}")
            else:
                print(row)
