# Address Book App
# Author: Tania Diaz
# Date: 04/25/2026
# Description: This program creates a dictionary containing the U.S. states
# as keys and their capitals as values. It then quizzes the user by displaying
# the name of a state and asking them to enter the corresponding capital.
# The program accepts answers regardless of capitalization, keeps count of
# the number of correct and incorrect responses, and displays the final
# results after all 50 states have been quizzed.

#Constant for the number of states to quiz the user on.
NUM_STATES = 5

def main():
    # Initialize the state_caps dictionary.
    state_caps = state_caps_dictionary()

#Initiall variables to keep count of the number
#of correct and incorrect answers.

    correct = 0
    incorrect = 0

#Quiz the user.

    for count in range(NUM_STATES):
    #Get a random entry from the dictionary.
        state, capital = state_caps.popitem()

    #Quiz the user.
        print('What is the capital of ', state, '? ', end='')
        response = input()

    #is the user correct?
        if response.lower() == capital.lower():
            correct += 1
            print('Correct!')
        else:
            incorrect += 1
            print('Incorrect.')

#Display the results.
    print('Correct reponses:', correct)
    print('Incorrect responses:', incorrect)

def state_caps_dictionary():
    sc = {
        "Alabama": "Montgomery",
        "Alaska": "Juneau",
        "Arizona": "Phoenix",
        "Arkansas": "Little Rock",
        "California": "Sacramento",
        "Colorado": "Denver",
        "Connecticut": "Hartford",
        "Delaware": "Dover",
        "Florida": "Tallahassee",
        "Georgia": "Atlanta",
        "Hawaii": "Honolulu",
        "Idaho": "Boise",
        "Illinois": "Springfield",
        "Indiana": "Indianapolis",
        "Iowa": "Des Moines",
        "Kansas": "Topeka",
        "Kentucky": "Frankfort",
        "Louisiana": "Baton Rouge",
        "Maine": "Augusta",
        "Maryland": "Annapolis",
        "Massachusetts": "Boston",
        "Michigan": "Lansing",
        "Minnesota": "Saint Paul",
        "Mississippi": "Jackson",
        "Missouri": "Jefferson City",
        "Montana": "Helena",
        "Nebraska": "Lincoln",
        "Nevada": "Carson City",
        "New Hampshire": "Concord",
        "New Jersey": "Trenton",
        "New Mexico": "Santa Fe",
        "New York": "Albany",
        "North Carolina": "Raleigh",
        "North Dakota": "Bismarck",
        "Ohio": "Columbus",
        "Oklahoma": "Oklahoma City",
        "Oregon": "Salem",
        "Pennsylvania": "Harrisburg",
        "Rhode Island": "Providence",
        "South Carolina": "Columbia",
        "South Dakota": "Pierre",
        "Tennessee": "Nashville",
        "Texas": "Austin",
        "Utah": "Salt Lake City",
        "Vermont": "Montpelier",
        "Virginia": "Richmond",
        "Washington": "Olympia",
        "West Virginia": "Charleston",
        "Wisconsin": "Madison",
        "Wyoming": "Cheyenne",
    }

    return sc

#Call the main function
main()

