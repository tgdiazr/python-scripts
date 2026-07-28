# ---------------------------------
# Name: Tania Diaz
# Date: 03/07/26
# Description: This program calculates the projected tuition cost for a full-time
#              student over the next 5 years, applying a 3% annual increase.
#              The user can choose how many semesters to project (1-10).
# Time spent: 2 hours
# Honor Code:
# I pledge that this program represents my own program code.
# I received help from no one in designing and debugging my program.
# ---------------------------------

tuition = float(input("Enter your current tuition cost: $"))

while True:
    num_semesters = int(input("How many semesters do you want to project? (1-10): "))
    if 1 <= num_semesters <= 10:
        break
    else:
        print("Please enter a number between 1 and 10.")

MAX_YEARS = 5
MAX_SEMESTERS = MAX_YEARS * 2  # = 10 semesters
year_total = 0

for semester in range(1, num_semesters + 1):
    if semester > 1 and semester % 2 == 1 and semester <= MAX_SEMESTERS:
        tuition = tuition * 1.03

    print(f"  Semester {semester}: ${tuition:.2f}")

    year_total += tuition

    if semester % 2 == 0:
        print(f"  --- Year {semester // 2} total tuition: ${year_total:,.2f} ---\n")
        year_total = 0

