import msvcrt
import os

def clear():
    os.system("cls")


def menu(options):
    current = 0

    while True:
        clear()

        # display menu
        for i, option in enumerate(options):
            if i == current:
                print(f"\033[7m> {option}\033[0m")  # highlighted
            else:
                print(f"  {option}")

        key = msvcrt.getch()

        # arrow keys are two-character sequences
        if key == b'\xe0':
            key = msvcrt.getch()

            if key == b'H':  # up arrow
                current = (current - 1) % len(options)
            elif key == b'P':  # down arrow
                current = (current + 1) % len(options)

        elif key == b'\r':  # Enter key
            return current