import turtle

# Set up screen
screen = turtle.Screen()
screen.bgcolor("skyblue")
screen.title("My Turtle Graphic")

# Create turtle
t = turtle.Turtle()
t.speed(5)

# Function to draw a filled circle
def draw_circle(color, x, y, radius):
    t.penup()
    t.goto(x, y - radius)  # Adjust starting point
    t.pendown()
    t.begin_fill()
    t.fillcolor(color)
    t.circle(radius)
    t.end_fill()
    t.penup()

# Function to draw a filled square
def draw_square(color, x, y, size):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.begin_fill()
    t.fillcolor(color)
    for _ in range(4):
        t.forward(size)
        t.right(90)
    t.end_fill()
    t.penup()

# Draw sun
draw_circle("yellow", 200, 150, 50)

# Draw waves (blue circles)
for i in range(-300, 301, 60):
    draw_circle("blue", i, -100, 30)

# Draw grass (green rectangles)
for i in range(-300, 301, 40):
    draw_square("green", i, -200, 20)

# Draw the house base
draw_square("red", -50, -50, 100)  # main house

# Draw the door (centered)
draw_square("brown", -20, -50, 40)  # door

# Draw windows (optional)
draw_square("yellow", -40, 0, 20)   # left window
draw_square("yellow", 20, 0, 20)    # right window

# Function to draw a filled triangle (roof)
def draw_triangle(color, x, y, size):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.begin_fill()
    t.fillcolor(color)
    for _ in range(3):
        t.forward(size)
        t.left(120)
    t.end_fill()
    t.penup()

# Draw the roof
draw_triangle("brown", -50, 50, 100)  # roof on top of the house:

# Write text
t.goto(-150, 200)
t.pendown()
t.color("white")
t.write("My Turtle Scene", font=("Arial", 24, "bold"))

t.hideturtle()
turtle.done()
