import random
import string
import time
import sys
import msvcrt  

keys = string.ascii_letters + string.digits + string.punctuation + " "

BAR_LENGTH = 30


def masked_input(prompt="Enter password (q/Q to quit): "):
    print(prompt, end="", flush=True)

    password = ""

    while True:
        char = msvcrt.getch().decode("utf-8")

        # Enter key
        if char == "\r":
            print()
            break

        # Backspace support
        if char == "\b":
            if len(password) > 0:
                password = password[:-1]
                sys.stdout.write("\b \b")
                sys.stdout.flush()
            continue

        password += char
        sys.stdout.write("*")
        sys.stdout.flush()

    return password


def draw_bar(progress):
    filled = int(BAR_LENGTH * progress)
    bar = "█" * filled + "-" * (BAR_LENGTH - filled)
    percent = int(progress * 100)
    return f"[{bar}] {percent:3d}%"


def print_header():
    print("\n" + " Password Cracking Simulator (Educational Mode)")
    print(" Lightweight Simulation Tool for Learning Concepts")
    print("-" * 60)


def print_result(password, attempts, duration):
    print("\n" + "-" * 60)
    print(" RESULT: SUCCESS")
    print("-" * 60)
    print(f"Recovered Password : {password}")
    print(f"Total Attempts     : {attempts}")
    print(f"Time Taken         : {duration:.2f} seconds")
    print("-" * 60)


while True:

    print_header()

    password = masked_input()

    if password.lower() == "q":
        print("\nProgram stopped.")
        break

    guess = ""
    attempts = 0

    print("\nStatus: Running simulation...\n")

    start = time.time()
    total_chars = len(password)

    for _, target_char in enumerate(password):

        while True:

            attempts += 1
            candidate = random.choice(keys)

            if candidate == target_char:
                guess += candidate
                break

        # progress update
        progress = len(guess) / total_chars

        sys.stdout.write("\rProgress: " + draw_bar(progress))
        sys.stdout.flush()

    end = time.time()

    print_result(guess, attempts, end - start)