# The lottery numbers generator
# Author: Tania Diaz
# Date: 04/23/2026
# Description: This program is a lottery numbers generator.

import random

Max_digits = 7
Start = 0
End = 9

#Main function
def  main():
    #create a list
    numbers = [0] * 9

    #Populate the list with random numbers.

    for index in range(Max_digits):
        numbers[index] = random.randint(Start, End)

    #Display the random numbers.

    print('Here are your lottery numbers: ')
    for index in range(Max_digits):
        print(numbers[index], end= '')
    print()

#Call the main function.
main()



