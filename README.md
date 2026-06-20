# GUESS THE NUMBER 2 – gra w Pythonie

Konsolowy sequel gry „Zgadnij liczbę". Gracz odgaduje wylosowaną liczbę,
a gra dorzuca tryb **Nowej gry plus**, dwujęzyczny interfejs (PL/EN),
ekran ustawień, pomiar czasu rozgrywki oraz **Hall of Fame** z wyróżnieniem
najlepszych wyników.

Projekt jest kontynuacją wersji w C++ – napisany obiektowo, z zasadą
**jedna klasa = jeden plik**.

---

## Uruchomienie

Wymagany **Python 3.7+** (tylko biblioteka standardowa, brak zależności).

```bash
python main.py
```

Po starcie pojawi się logo, a następnie ekran powitalny.

---

## Sterowanie

Sterowanie odbywa się przez wpisywanie numeru opcji i naciśnięcie **Enter**.

### Ekran powitalny

1. **Nowa gra** – wybór trybu, poziomu trudności i (opcjonalnie) zakładu.
2. **Hall of Fame** – lista najlepszych wyników (widoczna dopiero po
   rozegraniu pierwszej gry).
3. **Ustawienia** – język, czyszczenie wyników, pytanie o tryb zakładu.
4. **Wyjście** – zamyka grę.

### Podczas gry

- Wpisz liczbę i naciśnij Enter.
- Po nietrafieniu dostajesz **losowy komunikat** (min. 5 wariantów na sytuację),
  czy liczba jest za mała, czy za duża.
- Zawsze widoczny jest aktualny numer próby.
- Po trafieniu podajesz nick, a wynik (wraz z czasem) trafia do Hall of Fame.

---

## Tryby gry

- **Gra standardowa** – klasyczne „Zgadnij liczbę 1", z opcjonalnym trybem zakładu.
- **Nowa gra plus** – ukryta liczba jest **przelosowywana** co stałą liczbę
  strzałów zależną od poziomu (Łatwy: 6, Średni: 7, Trudny: 8). W tym trybie
  tryb zakładu jest niedostępny, a wpisy są **wyróżniane** na liście Hall of Fame.

## Poziomy trudności

- **Łatwy:** 1–50
- **Średni:** 1–100
- **Trudny:** 1–250

## Tryb zakładu

Dostępny w grze standardowej (jeśli włączony w ustawieniach). Gracz podaje
maksymalną liczbę prób – po jej wyczerpaniu gra kończy się przegraną.

---

## Ustawienia

Na ekranie ustawień widoczny jest aktualny stan opcji. Można:

- **zmienić język** gry (PL / EN),
- **wyczyścić Hall of Fame** (z potwierdzeniem),
- **przełączyć**, czy gra pyta o tryb zakładu (domyślnie pyta).

Ustawienia są zapisywane do pliku `settings.json`.

---

## Hall of Fame

- Wyniki zapisywane są w pliku CSV `hall_of_fame.csv`.
- Dla każdego poziomu trudności wyświetlane jest **TOP 5**: nick, liczba prób,
  czas rozgrywki oraz oznaczenie trybu.
- Sortowanie: rosnąco po liczbie prób, a przy remisie wygrywa **krótszy czas**.
- Wpisy z trybu **Nowa gra plus** są dodatkowo wyróżnione na liście.
- Poziomy trudności można przełączać bezpośrednio na ekranie wyników.

---

## Struktura projektu

| Plik | Klasa | Odpowiedzialność |
|------|-------|------------------|
| `main.py` | – | Punkt wejścia, konfiguracja konsoli |
| `menu.py` | `Menu` | Ekran powitalny i nawigacja |
| `game.py` | `Game` | Logika rozgrywki (standard + NG+) |
| `hall_of_fame.py` | `HallOfFame` | Zapis/odczyt i prezentacja wyników |
| `score_entry.py` | `ScoreEntry` | Pojedynczy wpis wyniku |
| `settings.py` | `Settings` | Ustawienia z zapisem do JSON |
| `localization.py` | `Localization` | Teksty i komunikaty PL/EN |
| `ascii_art.py` | `AsciiArt` | Logo i elementy „GUI" |
| `difficulty.py` | `Difficulty` | Poziomy trudności |
| `game_mode.py` | `GameMode` | Tryby gry |
