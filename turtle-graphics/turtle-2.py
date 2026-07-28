import turtle

# define the triangle function first
def drawTriangle():
    turtle.pensize(3)
    turtle.penup()
    turtle.goto(-200, -50)
    turtle.pendown()
    turtle.begin_fill()
    turtle.color("red")
    turtle.circle(40, steps=3)
    turtle.end_fill()

# main function
def main():
    choice = float(input('Enter 1 for triangle: '))  # prompt user
    if choice == 1:
        drawTriangle()  # call the triangle function
    main()  # optional: call main again to repeat

# start the program
main()
