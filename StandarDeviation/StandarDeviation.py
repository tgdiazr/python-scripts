# Name: Tania Díaz
# Date: March 10, 2026
# Program: Standard Deviation Calculator
# Description: This program prompts the user to enter a set of numbers
# one at a time using a loop. It calculates and displays the count,
# sum, mean, population standard deviation, and sample standard deviation.
# No arrays, lists, or the statistics module are used.
# Time Spent: 4 hours
#
# Honor Code: I pledge that this program represents my own
# program code. I received help from no one in designing
# and debugging my program.

# ------------------------------
# PSEUDOCODE:
# 1. Call get_count() to ask how many numbers the user will enter
# 2. Call get_sum_and_squares(count) to loop and collect numbers
#    - accumulate sum and sum of squares using a loop
#    - return sum and sum of squares
# 3. Call calculate_mean(total, count) to compute the mean
# 4. Call calculate_population_stdev(squares, total, count) for population SD
# 5. Call calculate_sample_stdev(squares, total, count) for sample SD
# 6. Display all results
# ------------------------------


def get_count():
    # Asks the user how many numbers they want to enter
    count = int(input("How many numbers do you want to enter? "))
    return count


def get_sum_and_squares(count):
    # Loops 'count' times to collect numbers from the user
    # Accumulates the sum and sum of squared values
    # Returns total sum and sum of squares (no arrays or lists used)
    total = 0
    sum_of_squares = 0

    for i in range(1, count + 1):
        number = float(input("Enter number {}: ".format(i)))
        total += number
        sum_of_squares += number ** 2

    return total, sum_of_squares


def calculate_mean(total, count):
    # Calculates and returns the mean (average)
    mean = total / count
    return mean


def calculate_population_stdev(sum_of_squares, total, count):
    # Calculates population standard deviation
    # Formula: sqrt((sum_of_squares - (total^2 / count)) / count)
    variance = (sum_of_squares - (total ** 2 / count)) / count
    stdev = variance ** 0.5
    return stdev


def calculate_sample_stdev(sum_of_squares, total, count):
    # Calculates sample standard deviation
    # Formula: sqrt((sum_of_squares - (total^2 / count)) / (count - 1))
    variance = (sum_of_squares - (total ** 2 / count)) / (count - 1)
    stdev = variance ** 0.5
    return stdev


def display_results(count, total, mean, pop_stdev, sample_stdev):
    # Displays the final results in a formatted summary
    print("\n" + "=" * 40)
    print("         RESULTS SUMMARY")
    print("=" * 40)
    print("  Count:                {:>10}".format(count))
    print("  Sum:                  {:>10.4f}".format(total))
    print("  Mean:                 {:>10.4f}".format(mean))
    print("  Population Std Dev:   {:>10.4f}".format(pop_stdev))
    print("  Sample Std Dev:       {:>10.4f}".format(sample_stdev))
    print("=" * 40)


# ---- Main Program ----

print("=" * 40)
print("    STANDARD DEVIATION CALCULATOR")
print("=" * 40)

# Step 1: Get how many numbers
count = get_count()

# Step 2: Collect numbers and accumulate sum and squares
total, sum_of_squares = get_sum_and_squares(count)

# Step 3: Calculate mean
mean = calculate_mean(total, count)

# Step 4: Calculate population standard deviation
pop_stdev = calculate_population_stdev(sum_of_squares, total, count)

# Step 5: Calculate sample standard deviation
sample_stdev = calculate_sample_stdev(sum_of_squares, total, count)

# Step 6: Display results
display_results(count, total, mean, pop_stdev, sample_stdev)
