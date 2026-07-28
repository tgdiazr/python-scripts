# Student Name: Tania Diaz
# Date: 04/12/2016
# Description: This program reads random numbers from a file created by the
#              RandomNumberFileWriter program. It displays each number read,
#              then outputs the total sum and the count of numbers read.
#              MODIFIED: Now handles IOError exceptions raised when opening/
#              reading the file, and ValueError exceptions raised when
#              converting each line to an integer.
# Time Spent: 2 hours
#
# Honor Code: I pledge that this program represents our own program code.
# I received help from (no one) in designing and debugging my program.


# ─────────────────────────────────────────────
# RandomNumberFileReader.py
# Reads integers from "random_numbers.txt",
# displays them, and reports their sum and count.
# Handles IOError and ValueError exceptions.
# ─────────────────────────────────────────────


def readNumbersFromFile(filename):
    """
    Opens the given file and reads one integer per line.

    Handles:
        IOError    - if the file cannot be opened or read (missing,
                     locked, or a permission problem).
        ValueError - if a line cannot be converted to int (non-numeric
                     text).  The bad line is skipped; reading continues.

    Parameters:
        filename (str): Path to the file containing random numbers.

    Returns:
        list[int]: Every integer successfully read; empty list on IOError.
    """
    numbers      = []   # accumulates valid integers
    skippedLines = []   # tracks lines that triggered a ValueError

    try:
        # -- IOError caught here if open() itself fails ----------------
        with open(filename, "r") as inFile:

            lineNumber = 0                           # tracks position for messages

            for line in inFile:                      # IOError also covers mid-read failures
                lineNumber += 1
                strippedLine = line.strip()          # remove surrounding whitespace/newline

                if not strippedLine:                 # skip blank lines silently
                    continue

                try:
                    # -- ValueError caught here if conversion fails ----
                    number = int(strippedLine)
                    numbers.append(number)           # only added on success

                except ValueError:
                    # Non-numeric content - report and keep going
                    print(f"  [ValueError] Line {lineNumber}: "
                          f"'{strippedLine}' is not a valid integer -- skipped.")
                    skippedLines.append((lineNumber, strippedLine))

    except IOError as e:
        # Covers FileNotFoundError, PermissionError, and all OS-level
        # file errors (FileNotFoundError is a subclass of IOError/OSError).
        print(f"\n[IOError] Could not open or read '{filename}'.")
        print(f"  System message: {e}")
        print("  Please run RandomNumberFileWriter.py first to create the file.")

    # -- summary of any skipped lines ---------------------------------
    if skippedLines:
        print(f"\n  Note: {len(skippedLines)} line(s) skipped due to ValueError.")

    return numbers


def displayResults(numbers):
    """
    Displays each number, then prints the total and count.

    Parameters:
        numbers (list[int]): The list of valid integers to display.
    """
    # -- local accumulators ------------------------------------------
    counter = 0   # number of values successfully read
    total   = 0   # running sum
    number  = 0   # current number being processed

    print("\n--- Numbers read from file ---")

    for number in numbers:           # iterate through every valid value
        print(number)                # display current number
        total   += number            # add to running total
        counter += 1                 # increment count

    # -- summary output ----------------------------------------------
    print("-" * 30)
    print(f"Count of numbers : {counter}")
    print(f"Total of numbers : {total}")


def main():
    """Entry point - coordinates reading and displaying the file data."""

    FILENAME = r"C:\Users\tgdia\Documents\Python-sfcc\RandomNumberFileWriter-Reader\random_numbers.txt"  # constant: name of the data file

    print("=== Random Number File Reader ===\n")

    numbers = readNumbersFromFile(FILENAME)

    if numbers:                        # only display if something was loaded
        displayResults(numbers)
    else:
        print("No numbers were loaded. Nothing to display.")


# -- program entry point ---------------------------------------------
if __name__ == "__main__":
    main()
