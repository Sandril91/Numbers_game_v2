"""Ekran powitalny i nawigacja po grze."""
import time

from ascii_art import AsciiArt
from difficulty import Difficulty
from game import Game
from game_mode import GameMode
from hall_of_fame import HallOfFame
from localization import Localization
from settings import Settings


class Menu:
    """Glowna petla aplikacji - laczy ustawienia, gre i Hall of Fame."""

    def __init__(self):
        self.settings = Settings()
        self.loc = Localization(self.settings.language)
        self.hof = HallOfFame(self.loc)

    # --- pomocnicze -------------------------------------------------------
    @staticmethod
    def _read_choice(prompt: str = "> ") -> str:
        return input(prompt).strip()

    def _pause(self) -> None:
        input(self.loc.t("press_enter"))

    # --- petla glowna -----------------------------------------------------
    def run(self) -> None:
        AsciiArt.print_game_logo()
        time.sleep(2)
        running = True
        while running:
            running = self._main_menu()

    def _main_menu(self) -> bool:
        AsciiArt.clear_screen()
        AsciiArt.banner("GUESS THE NUMBER 2")

        has_scores = self.hof.has_any_scores()
        print(f"1. {self.loc.t('menu_new_game')}")
        # Hall of Fame jest ukryte do pierwszej rozegranej gry.
        if has_scores:
            print(f"2. {self.loc.t('menu_hall_of_fame')}")
        print(f"3. {self.loc.t('menu_settings')}")
        print(f"4. {self.loc.t('menu_exit')}")
        print()

        choice = self._read_choice(self.loc.t("menu_prompt"))
        if choice == "1":
            self._new_game()
        elif choice == "2" and has_scores:
            self._hall_of_fame_screen()
        elif choice == "3":
            self._settings_screen()
        elif choice == "4":
            print(self.loc.t("goodbye"))
            time.sleep(1)
            return False
        elif choice == "0":
            AsciiArt.print_easter_egg()
            self._pause()
        else:
            print(self.loc.t("invalid_choice"))
            time.sleep(1)
        return True

    # --- nowa gra ---------------------------------------------------------
    def _new_game(self) -> None:
        game_mode = self._choose_game_mode()
        if game_mode is None:
            return
        difficulty = self._choose_difficulty()
        if difficulty is None:
            return

        bet_mode, bet_tries = False, 0
        if game_mode == GameMode.STANDARD and self.settings.ask_bet_mode:
            bet_mode, bet_tries = self._ask_bet_mode()

        game = Game(difficulty, game_mode, bet_mode, bet_tries, self.hof, self.loc)
        game.run()
        self._pause()

    def _choose_game_mode(self):
        AsciiArt.clear_screen()
        print(self.loc.t("choose_game_title"))
        print(self.loc.t("mode_standard_opt"))
        print(self.loc.t("mode_ngplus_opt"))
        while True:
            choice = self._read_choice()
            if choice == "1":
                return GameMode.STANDARD
            if choice == "2":
                print(self.loc.t("bet_unavailable_ngplus"))
                return GameMode.NEW_GAME_PLUS
            print(self.loc.t("invalid_choice"))

    def _choose_difficulty(self):
        print()
        print(self.loc.t("select_difficulty_title"))
        print(self.loc.t("diff_easy_opt"))
        print(self.loc.t("diff_medium_opt"))
        print(self.loc.t("diff_hard_opt"))
        while True:
            difficulty = Difficulty.from_choice(self._read_choice())
            if difficulty is not None:
                return difficulty
            print(self.loc.t("invalid_choice"))

    def _ask_bet_mode(self):
        print()
        print(self.loc.t("bet_ask"))
        print(self.loc.t("opt_no"))
        print(self.loc.t("opt_yes"))
        while True:
            choice = self._read_choice()
            if choice == "1":
                return False, 0
            if choice == "2":
                return True, self._ask_bet_tries()
            print(self.loc.t("invalid_choice"))

    def _ask_bet_tries(self) -> int:
        while True:
            raw = self._read_choice(self.loc.t("bet_enter_tries"))
            try:
                tries = int(raw)
                if tries > 0:
                    return tries
            except ValueError:
                pass
            print(self.loc.t("bet_invalid_tries"))

    # --- Hall of Fame -----------------------------------------------------
    def _hall_of_fame_screen(self) -> None:
        difficulty = Difficulty.EASY
        while True:
            AsciiArt.clear_screen()
            self.hof.print_scores(difficulty)
            print()
            print(self.loc.t("hof_nav"))

            choice = self._read_choice()
            if choice == "1":
                difficulty = Difficulty.EASY
            elif choice == "2":
                difficulty = Difficulty.MEDIUM
            elif choice == "3":
                difficulty = Difficulty.HARD
            elif choice == "0":
                return

    # --- ustawienia -------------------------------------------------------
    def _settings_screen(self) -> None:
        while True:
            AsciiArt.clear_screen()
            AsciiArt.banner(self.loc.t("settings_header"))

            bet_state = self.loc.t("state_on") if self.settings.ask_bet_mode \
                else self.loc.t("state_off")
            print(self.loc.t("settings_current"))
            print(f"  {self.loc.t('settings_language_label')}: {self.settings.language}")
            print(f"  {self.loc.t('settings_bet_label')}: {bet_state}")
            print()
            print(self.loc.t("settings_opt_language"))
            print(self.loc.t("settings_opt_clear"))
            print(self.loc.t("settings_opt_bet"))
            print(self.loc.t("settings_opt_back"))
            print()

            choice = self._read_choice(self.loc.t("menu_prompt"))
            if choice == "1":
                self._change_language()
            elif choice == "2":
                self._clear_hall_of_fame()
            elif choice == "3":
                self._toggle_bet_question()
            elif choice == "0":
                return
            else:
                print(self.loc.t("invalid_choice"))
                time.sleep(1)

    def _change_language(self) -> None:
        self.loc.toggle_language()
        self.settings.language = self.loc.language
        self.settings.save()
        print(self.loc.t("settings_language_changed", lang=self.loc.language))
        time.sleep(1)

    def _clear_hall_of_fame(self) -> None:
        answer = self._read_choice(self.loc.t("settings_confirm_clear")).lower()
        if answer in ("t", "tak", "y", "yes"):
            self.hof.clear()
            print(self.loc.t("settings_cleared"))
        else:
            print(self.loc.t("settings_clear_cancelled"))
        time.sleep(1)

    def _toggle_bet_question(self) -> None:
        self.settings.ask_bet_mode = not self.settings.ask_bet_mode
        self.settings.save()
