"""
BUILD IT 1: Hangman (the game engine)

Run it:   python3 01_hangman.py
It prints which checks pass. The last line says OK only when ALL of them pass. Until then it is a to-do list.

YOUR JOB: write the ENGINE of the game as plain functions: no input(), no print(). Code like this is easy
to test, and it is how real programs are built (the "screen" part is a thin layer on top of the engine).

A game is a dictionary:  {"word": "python", "guessed": ["p", "o"], "misses": 1}

HOW TO WORK
  1. Read the docstring of the first function and the check that tests it (they are at the bottom).
  2. Replace `raise NotImplementedError(...)` with your code. Run the file. Read what the check says.
  3. Repeat for the next function. Stuck for 15 minutes? Read the hint, then the solutions/ file.
"""
MAX_MISSES = 6


def new_game(word):
    """A fresh game for `word` (store it in lowercase)."""
    return {"word": word.lower(), "guessed": [], "misses": 0}


def mask_word(game):
    """The word with unguessed letters hidden, separated by spaces: 'python' after guessing p and o -> 'p _ _ _ o _'."""
    return " ".join(ch if ch in game["guessed"] else "_" for ch in game["word"])


def guess(game, letter):
    """Apply one guess to the game (change the dict) and return what happened:
    'invalid' (not exactly one letter), 'repeat' (already guessed: no penalty), 'hit' or 'miss' (adds 1 to misses)."""
    letter = letter.lower()
    if len(letter) != 1 or not letter.isalpha():
        return "invalid"
    if letter in game["guessed"]:
        return "repeat"
    game["guessed"].append(letter)
    if letter in game["word"]:
        return "hit"
    game["misses"] += 1
    return "miss"


def status(game):
    """'won' when every letter of the word is guessed, 'lost' when misses reach MAX_MISSES, otherwise 'playing'."""
    if all(ch in game["guessed"] for ch in game["word"]):
        return "won"
    if game["misses"] >= MAX_MISSES:
        return "lost"
    return "playing"


def play(word, letters):
    """Feed the letters in order until the game ends (later letters are ignored). Return (status, misses)."""
    game = new_game(word)
    for letter in letters:
        if status(game) != "playing":
            break
        guess(game, letter)
    return status(game), game["misses"]


def check_new_game_and_mask():
    game = new_game("PyThon")
    assert game == {"word": "python", "guessed": [], "misses": 0}, "new_game should lowercase the word"
    assert mask_word(game) == "_ _ _ _ _ _", "all hidden at the start, single spaces between"
    game["guessed"] = ["p", "o"]
    assert mask_word(game) == "p _ _ _ o _"
    assert mask_word(new_game("aa")) == "_ _"


def check_hit_and_miss():
    game = new_game("python")
    assert guess(game, "p") == "hit" and guess(game, "z") == "miss"
    assert game["guessed"] == ["p", "z"] and game["misses"] == 1, "a miss adds one; a hit adds none"


def check_repeat_and_invalid():
    game = new_game("python")
    guess(game, "z")
    assert guess(game, "z") == "repeat" and game["misses"] == 1, "repeating a letter costs nothing"
    assert guess(game, "Z") == "repeat", "upper and lower case are the same letter"
    for bad in ["", "ab", "7", "!"]:
        assert guess(game, bad) == "invalid", "invalid input: " + repr(bad)
    assert game["misses"] == 1 and "7" not in game["guessed"], "invalid input must change nothing"


def check_status_won():
    game = new_game("aba")
    assert status(game) == "playing"
    guess(game, "a")
    assert status(game) == "playing"
    guess(game, "b")
    assert status(game) == "won"


def check_status_lost():
    game = new_game("a")
    for letter in "bcdef":
        guess(game, letter)
    assert status(game) == "playing" and game["misses"] == 5
    guess(game, "g")
    assert status(game) == "lost"


def check_play_wins_and_loses():
    assert play("cat", "cxat") == ("won", 1), "c hit, x miss, a hit, t hit: won with 1 miss"
    assert play("cat", "xyzqwvu") == ("lost", 6), "stops when the game is lost"


def check_play_ignores_letters_after_the_end():
    assert play("a", "aqzx") == ("won", 0), "the game was already won after the first letter"


def check_status_never_both():
    game = new_game("ab")
    for letter in "xyzqwv":
        guess(game, letter)
    guess(game, "a")
    guess(game, "b")
    assert status(game) == "won", "all letters guessed counts as a win, even with 6 misses"


CHECKS = [
    ("new_game and mask_word", check_new_game_and_mask),
    ("guess: hit and miss", check_hit_and_miss),
    ("guess: repeat and invalid", check_repeat_and_invalid),
    ("status: won", check_status_won),
    ("status: lost", check_status_lost),
    ("play: a full game", check_play_wins_and_loses),
    ("play: stops at the end", check_play_ignores_letters_after_the_end),
    ("status: winning on the last chance", check_status_never_both),
]


def run_checks(checks):
    passed = 0
    for name, check in checks:
        try:
            check()
            passed += 1
            print("  ok    " + name)
        except NotImplementedError as todo:
            print("  todo  " + name + "   -> " + str(todo))
        except AssertionError as failure:
            print("  FAIL  " + name + "   -> " + (str(failure) or "an assert failed"))
        except Exception as error:  # a bug in your code: show it, keep checking the rest
            print("  ERROR " + name + "   -> " + type(error).__name__ + ": " + str(error))
    print(str(passed) + " of " + str(len(checks)) + " checks pass")
    if passed == len(checks):
        print("OK")


if __name__ == "__main__":
    run_checks(CHECKS)
