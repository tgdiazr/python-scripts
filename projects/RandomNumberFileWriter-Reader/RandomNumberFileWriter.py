# Student Name: Tania Diaz
# Date: 04/12/26
# Description: This program prompts the user for how many random numbers to generate,
#              then writes that many integers (each between 1 and 500) to a text file,
#              one number per line.
# Time Spent: 2 hours
#
# Honor Code: I pledge that this program represents our own program code.
# I received help from (no one) in designing and debugging my program.


# ─────────────────────────────────────────────
# RandomNumberFileWriter.py
# Writes user-specified count of random integers
# (1–500) to a file, one number per line.
# ─────────────────────────────────────────────

import random


# ── Constants ────────────────────────────────
RANGE_MIN = 1      # lowest possible random number
RANGE_MAX = 500    # highest possible random number


def getNumberOfRandoms():
    """
    Prompts the user to enter how many random numbers to generate.
    Validates that the input is a positive integer.

    Returns:
        int: The validated count of random numbers to write.
    """
    while True:
        try:
            numberOfRandoms = int(input("How many random numbers should the file contain? "))
            if numberOfRandoms > 0:
                return numberOfRandoms
            else:
                print("Please enter a number greater than zero.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def getFilename():
    """
    Prompts the user to enter a filename.
    Falls back to a default name if the user presses Enter without typing.

    Returns:
        str: The filename to write to.
    """
    DEFAULT_FILENAME = "random_numbers.txt"   # used when user skips input

    filename = input(f"Enter filename (press Enter for '{DEFAULT_FILENAME}'): ").strip()

    if not filename:          # user pressed Enter — use default
        filename = DEFAULT_FILENAME

    return filename


def writeRandomsToFile(filename, numberOfRandoms):
    """
    Generates random integers and writes them to the specified file,
    one number per line.

    Parameters:
        filename       (str): Path/name of the output file.
        numberOfRandoms (int): How many random numbers to write.

    Returns:
        bool: True if the file was written successfully, False otherwise.
    """
    try:
        with open(filename, "w") as outFile:

            for _ in range(numberOfRandoms):          # repeat numberOfRandoms times
                randomNumber = random.randint(RANGE_MIN, RANGE_MAX)  # generate number
                outFile.write(str(randomNumber) + "\n")              # write one per line

        return True

    except IOError as e:
        print(f"Error writing file: {e}")
        return False


def main():
    """Entry point – coordinates user input and file writing."""

    print("=== Random Number File Writer ===\n")

    filename        = getFilename()          # ask user for filename
    numberOfRandoms = getNumberOfRandoms()   # ask user for count

    success = writeRandomsToFile(filename, numberOfRandoms)

    if success:
        print(f"\nSuccess! {numberOfRandoms} random numbers written to '{filename}'.")
    else:
        print("\nFile was not written due to an error.")


# ── program entry point ──────────────────────
if __name__ == "__main__":
    main()

