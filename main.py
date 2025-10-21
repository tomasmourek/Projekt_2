"""
Druhý projekt do Engeto Python Akademie
author: Tomáš Mourek
email: tomas.mourek@gmail.com
discord: snipe6141
"""
import random

LENGTH = 4
SEPARATOR = "-" * 47

def main():
    """
    uvodní text -> hra -> na konci možnost pokračování
    """
    random.seed()

    while True:
        start_text()
        play_game()
        if not play_again():
            break

def create_secret_num(length=LENGTH):
    """
    vytvořím kód pro tajné číslo s tím že nesmí začinat 0 a nesmí mít duplicity
    """
    digits = [str(digit) for digit in range(10)]
    first = random.choice(digits[1:])
    digits.remove(first)
    last = random.sample(digits, length - 1)
    return first + "".join(last)

def check_guess(guess, length=LENGTH):
    """
    zkontroluju tip a vrátím ať hráč ví, co napsal špatně
    """
    errors = []

    if len(guess) != length:
        errors.append(f"Číslo musí mít délku {length}.")
    if not guess.isdigit():
        errors.append("Povoleny jsou jen číslice (0–9).")
    if guess and guess[0] == "0":
        errors.append("Číslo nesmí začínat nulou.")
    if len(set(guess)) != len(guess):
        errors.append("Žádné duplicity, každá číslice jen jednou.")

    return (len(errors) == 0), errors

def score(secret, guess):
    """
    spočítám bulls a cows
    bulls = správná číslice na správném místě
    cows = správná číslice, ale jinde
    """
    bulls = sum(secret_num == guess_num for secret_num, guess_num in zip(secret, guess))
    hits = sum(characters in secret for characters in guess)
    cows = hits - bulls
    return bulls, cows

def add_s(n, one, many):
    """pomoc na jednotné/množné s na konci slova"""
    return f"{n} {one if n == 1 else many}"

def start_text():
    print("Hi there!")
    print(SEPARATOR)
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")
    print(SEPARATOR)
    print("Enter a number:")
    print(SEPARATOR)

def play_game():
    """
    generuju kód pro tajné číslo, nechám točit se v cyklu dokud neuhodne
    """
    secret = create_secret_num()
    # pro testování:
    # print(f"tajemné číslo: {secret}")
    tries = 0

    while True:
        raw = input(">>> ").strip()
        ok, errs = check_guess(raw)
        if not ok:
            for e in errs:
                print(f"- {e}")
            print(SEPARATOR)
            continue

        tries += 1
        bulls, cows = score(secret, raw)

        if bulls == LENGTH:
            print("Correct, you've guessed the right number")
            print(f"in {tries} {'guess' if tries == 1 else 'guesses'}!")
            print(SEPARATOR)
            print("That's amazing!")
            return

        print(f"{add_s(bulls, 'bull', 'bulls')}, {add_s(cows, 'cow', 'cows')}")
        print(SEPARATOR)

def play_again(prompt="Play again? [y/n]: "):
    return input(prompt).strip().lower() == "y"

if __name__ == "__main__":
    main()