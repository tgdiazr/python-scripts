# Student Name: Tania Diaz
# Date: 04/12/2026
# Description: This program reads random numbers from a file created by the
#              RandomNumberFileWriter program. It displays each number read,
#              then outputs the total sum and the count of numbers read.
# Time Spent: 2
#
# Honor Code: I pledge that this program represents our own program code.
# I received help from (no one) in designing and debugging my program.


# ─────────────────────────────────────────────
# RandomNumberFileReader.py
# Reads integers from "random_numbers.txt",
# displays them, and reports their sum and count.
# ─────────────────────────────────────────────


def readNumbersFromFile(filename):
    """
    Opens the given file and reads one integer per line.

    Parameters:
        filename (str): Path to the file containing random numbers.

    Returns:
        list[int]: A list of integers read from the file,
                   or an empty list if the file cannot be opened.
    """
    numbers = []  # will hold every integer we successfully read

    try:
        with open(filename, "r") as inFile:
            for line in inFile:
                strippedLine = line.strip()          # remove whitespace / newline
                if strippedLine:                     # skip blank lines
                    numbers.append(int(strippedLine))
    except FileNotFoundError:
        print(f"Error: '{filename}' was not found.")
        print("Please run RandomNumberFileWriter.py first to create the file.")

    return numbers


def displayResults(numbers):
    """
    Displays each number, then prints the total and count.

    Parameters:
        numbers (list[int]): The list of numbers to display.
    """
    # ── local accumulators ──────────────────────
    counter = 0   # number of values read
    total   = 0   # running sum

    print("\n--- Numbers read from file ---")

    for number in numbers:          # iterate through every value
        print(number)               # display the current number
        total   += number           # add to running total
        counter += 1                # increment count

    # ── summary output ───────────────────────────
    print("-" * 30)
    print(f"Count of numbers : {counter}")
    print(f"Total of numbers : {total}")


def main():
    """Entry point – coordinates reading and displaying the file data."""

    FILENAME = "random_numbers.txt"   # constant: name of the data file

    numbers = readNumbersFromFile(FILENAME)

    if numbers:                        # only display if we actually read something
        displayResults(numbers)
    else:
        print("No numbers were loaded. Nothing to display.")


# ── program entry point ──────────────────────
if __name__ == "__main__":
    main()
