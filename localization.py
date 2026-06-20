"""Obsługa wielojęzyczności (PL / EN)."""

# Teksty interfejsu. Klucz -> tekst dla danego języka.
_TEXTS = {
    "PL": {
        # Menu główne
        "menu_new_game": "Nowa gra",
        "menu_hall_of_fame": "Hall of Fame",
        "menu_settings": "Ustawienia",
        "menu_exit": "Wyjście",
        "menu_prompt": "Wybierz opcję: ",
        "invalid_choice": "Niepoprawny wybór, spróbuj ponownie.",
        "press_enter": "Naciśnij Enter, aby kontynuować...",
        "goodbye": "Do zobaczenia!",

        # Wybór trybu gry
        "choose_game_title": "Wybierz tryb gry:",
        "mode_standard_opt": "1. Gra standardowa (Zgadnij liczbę 1)",
        "mode_ngplus_opt": "2. Nowa gra plus (liczba przelosowuje się co 6/7/8 strzałów wg poziomu)",
        "bet_unavailable_ngplus": "W Nowej grze plus tryb zakładu jest niedostępny.",

        # Wybór poziomu trudności
        "select_difficulty_title": "Wybierz poziom trudności:",
        "diff_easy_opt": "1. Łatwy (1-50)",
        "diff_medium_opt": "2. Średni (1-100)",
        "diff_hard_opt": "3. Trudny (1-250)",

        # Tryb zakładu
        "bet_ask": "Włączyć tryb zakładu?",
        "opt_no": "1. Nie",
        "opt_yes": "2. Tak",
        "bet_enter_tries": "Podaj maksymalną liczbę prób: ",
        "bet_invalid_tries": "Podaj poprawną liczbę większą od zera.",

        # Rozgrywka
        "guess_between": "Zgadnij liczbę między {low} a {high}.",
        "attempt": "Próba #{n}",
        "invalid_number": "To nie jest liczba! Spróbuj ponownie.",
        "reshuffle": ">>> Ukryta liczba została przelosowana! <<<",
        "bet_remaining": "Pozostałe próby (zakład): {n}",
        "bet_lost": "Przegrałeś zakład! Liczba to: {secret}",
        "game_won": "Zgadłeś w {attempts} próbach!",
        "game_duration": "Czas gry: {seconds} s",
        "win_enter_nick": "Podaj swój nick: ",

        # Hall of Fame
        "hof_header": "HALL OF FAME - {difficulty}",
        "hof_no_scores": "Brak wyników dla tego poziomu.",
        "hof_nav": "[1] Łatwy   [2] Średni   [3] Trudny   [0] Powrót",
        "hof_col_rank": "#",
        "hof_col_nick": "Nick",
        "hof_col_attempts": "Próby",
        "hof_col_time": "Czas[s]",
        "hof_col_mode": "Tryb",
        "ngplus_badge": "NG+",

        # Ustawienia
        "settings_header": "USTAWIENIA",
        "settings_current": "Aktualne ustawienia:",
        "settings_language_label": "Język",
        "settings_bet_label": "Pytanie o tryb zakładu",
        "state_on": "WŁ.",
        "state_off": "WYŁ.",
        "settings_opt_language": "1. Zmień język (PL/EN)",
        "settings_opt_clear": "2. Wyczyść Hall of Fame",
        "settings_opt_bet": "3. Przełącz pytanie o tryb zakładu",
        "settings_opt_back": "0. Powrót",
        "settings_confirm_clear": "Na pewno wyczyścić Hall of Fame? (t/n): ",
        "settings_cleared": "Hall of Fame zostało wyczyszczone.",
        "settings_clear_cancelled": "Anulowano.",
        "settings_language_changed": "Zmieniono język na {lang}.",

        # Nazwy poziomów / trybów do wyświetlania
        "diff_EASY": "Łatwy",
        "diff_MEDIUM": "Średni",
        "diff_HARD": "Trudny",
        "mode_STANDARD": "Standard",
        "mode_NEW_GAME_PLUS": "NG+",
    },
    "EN": {
        # Main menu
        "menu_new_game": "New game",
        "menu_hall_of_fame": "Hall of Fame",
        "menu_settings": "Settings",
        "menu_exit": "Exit",
        "menu_prompt": "Choose an option: ",
        "invalid_choice": "Invalid choice, try again.",
        "press_enter": "Press Enter to continue...",
        "goodbye": "See you!",

        # Game mode selection
        "choose_game_title": "Choose game mode:",
        "mode_standard_opt": "1. Standard game (Guess the Number 1)",
        "mode_ngplus_opt": "2. New game plus (number is reshuffled every 6/7/8 guesses by difficulty)",
        "bet_unavailable_ngplus": "Bet mode is not available in New game plus.",

        # Difficulty selection
        "select_difficulty_title": "Choose difficulty:",
        "diff_easy_opt": "1. Easy (1-50)",
        "diff_medium_opt": "2. Medium (1-100)",
        "diff_hard_opt": "3. Hard (1-250)",

        # Bet mode
        "bet_ask": "Enable bet mode?",
        "opt_no": "1. No",
        "opt_yes": "2. Yes",
        "bet_enter_tries": "Enter the maximum number of attempts: ",
        "bet_invalid_tries": "Enter a valid number greater than zero.",

        # Gameplay
        "guess_between": "Guess a number between {low} and {high}.",
        "attempt": "Attempt #{n}",
        "invalid_number": "That is not a number! Try again.",
        "reshuffle": ">>> The hidden number has been reshuffled! <<<",
        "bet_remaining": "Remaining attempts (bet): {n}",
        "bet_lost": "You lost the bet! The number was: {secret}",
        "game_won": "You guessed it in {attempts} attempts!",
        "game_duration": "Game time: {seconds} s",
        "win_enter_nick": "Enter your nickname: ",

        # Hall of Fame
        "hof_header": "HALL OF FAME - {difficulty}",
        "hof_no_scores": "No scores for this difficulty yet.",
        "hof_nav": "[1] Easy   [2] Medium   [3] Hard   [0] Back",
        "hof_col_rank": "#",
        "hof_col_nick": "Nick",
        "hof_col_attempts": "Tries",
        "hof_col_time": "Time[s]",
        "hof_col_mode": "Mode",
        "ngplus_badge": "NG+",

        # Settings
        "settings_header": "SETTINGS",
        "settings_current": "Current settings:",
        "settings_language_label": "Language",
        "settings_bet_label": "Ask about bet mode",
        "state_on": "ON",
        "state_off": "OFF",
        "settings_opt_language": "1. Change language (PL/EN)",
        "settings_opt_clear": "2. Clear Hall of Fame",
        "settings_opt_bet": "3. Toggle the bet mode question",
        "settings_opt_back": "0. Back",
        "settings_confirm_clear": "Really clear the Hall of Fame? (y/n): ",
        "settings_cleared": "Hall of Fame has been cleared.",
        "settings_clear_cancelled": "Cancelled.",
        "settings_language_changed": "Language changed to {lang}.",

        # Display names for difficulties / modes
        "diff_EASY": "Easy",
        "diff_MEDIUM": "Medium",
        "diff_HARD": "Hard",
        "mode_STANDARD": "Standard",
        "mode_NEW_GAME_PLUS": "NG+",
    },
}

# Losowe komunikaty (minimum 5 na kategorię) dla obu języków.
_MESSAGES = {
    "PL": {
        "too_low_big": [
            "Zdecydowanie za mało!",
            "Bardzo zimno - celuj o wiele wyżej!",
            "Ta liczba jest stanowczo za mała.",
            "Lodowato. Spróbuj dużo większej.",
            "Mierzysz o wiele za nisko.",
        ],
        "too_low_small": [
            "Za mało, ale już blisko.",
            "Prawie - trochę wyżej!",
            "Tylko odrobinę za mało.",
            "Ciepło! Spróbuj nieco wyżej.",
            "Jesteś blisko - w górę!",
        ],
        "too_high_big": [
            "Zdecydowanie za dużo!",
            "Mocno przestrzelone.",
            "O wiele za dużo - znacznie obniż.",
            "Lodowato. Spróbuj dużo mniejszej.",
            "Ta liczba jest wysoko ponad celem.",
        ],
        "too_high_small": [
            "Za dużo, ale blisko!",
            "Prawie - trochę niżej.",
            "Tylko odrobinę za dużo.",
            "Jesteś bardzo blisko - spróbuj niżej.",
            "Ciepło! Obniż liczbę.",
        ],
        "win": [
            "Trafiłeś w dziesiątkę!",
            "Idealny strzał!",
            "W sam środek!",
            "To właśnie ta liczba - brawo!",
            "Prosto w punkt!",
        ],
    },
    "EN": {
        "too_low_big": [
            "Way too low!",
            "Not even close - go much higher!",
            "That number is far too small.",
            "Ice cold. Try something way bigger.",
            "You're aiming way too low.",
        ],
        "too_low_small": [
            "Too low, but you're getting closer.",
            "Almost there - a bit higher!",
            "Just slightly too small.",
            "Close! Try a little higher.",
            "You're warm - go up!",
        ],
        "too_high_big": [
            "Way too high!",
            "That's massively overshot.",
            "Far too big - lower it a lot.",
            "Ice cold. Try much smaller.",
            "That number is way above the target.",
        ],
        "too_high_small": [
            "Too high, but close!",
            "Almost - go a bit lower.",
            "Just slightly too big.",
            "You're very close - try lower.",
            "Warm! Lower the number.",
        ],
        "win": [
            "You nailed it!",
            "Perfect guess!",
            "Bullseye!",
            "That's the number - well done!",
            "Right in the spot!",
        ],
    },
}


class Localization:
    """Dostarcza teksty interfejsu w aktualnie wybranym języku."""

    AVAILABLE_LANGUAGES = ("PL", "EN")

    def __init__(self, language: str = "PL"):
        self.language = language if language in self.AVAILABLE_LANGUAGES else "PL"

    def set_language(self, language: str) -> None:
        if language in self.AVAILABLE_LANGUAGES:
            self.language = language

    def toggle_language(self) -> None:
        self.language = "EN" if self.language == "PL" else "PL"

    def t(self, key: str, **kwargs) -> str:
        """Zwraca tekst dla klucza, z opcjonalnym formatowaniem."""
        text = _TEXTS[self.language].get(key)
        if text is None:
            text = _TEXTS["EN"].get(key, key)
        return text.format(**kwargs) if kwargs else text

    def messages(self, category: str):
        """Zwraca listę losowych komunikatów danej kategorii."""
        return _MESSAGES[self.language][category]
