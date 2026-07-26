# ---------------------------------
# Name: Tania Diaz
# Date: 03/07/26
# Description: This program lets the user play Rock, Paper, Scissors against
#              the computer. A random number 1-3 determines the computer's choice.
#              The game replays automatically on a tie.
# Time spent:
# Honor Code:
# I pledge that this program represents my own program code.
# I received help from no one in designing and debugging my program.
# ---------------------------------

import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

while True:

    # Computer chooses 1-3
    random_number = random.randint(1, 3)

    if random_number == 1:
        computer_choice = "rock"
        computer_art = rock
    elif random_number == 2:
        computer_choice = "paper"
        computer_art = paper
    else:
        computer_choice = "scissors"
        computer_art = scissors

    # User input
    user_choice = input("What do you choose? (rock, paper, scissors): ").lower()

    if user_choice not in ("rock", "paper", "scissors"):
        print("Invalid choice. Please type rock, paper, or scissors.")
        continue

    # Show user choice
    print("\nYou chose:", user_choice)
    if user_choice == "rock":
        print(rock)
    elif user_choice == "paper":
        print(paper)
    else:
        print(scissors)

    # Show computer choice
    print("Computer chose:", computer_choice)
    print(computer_art)

    # Determine winner
    if user_choice == computer_choice:
        print("It's a tie! Playing again...\n")
        continue
    elif (user_choice == "rock"     and computer_choice == "scissors") or \
         (user_choice == "scissors" and computer_choice == "paper")    or \
         (user_choice == "paper"    and computer_choice == "rock"):
        print("You won!")
    else:
        print("Computer wins!")

    break