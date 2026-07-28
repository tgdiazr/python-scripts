import turtle

# Set up screen
screen = turtle.Screen()
screen.bgcolor("skyblue")
screen.title("Simple Turtle")

# Create turtle
t = turtle.Turtle()
t.speed(5)

# Function to draw a filled circle
def draw_circle(color, x, y, radius):
    t.penup()
    t.goto(x, y - radius)
    t.pendown()
    t.begin_fill()
    t.fillcolor(color)
    t.circle(radius)
    t.end_fill()
    t.penup()

# Draw turtle shell
draw_circle("green", 0, 0, 60)
draw_circle("darkgreen", 0, 0, 40)  # inner shell

# Draw turtle head
draw_circle("green", 0, 80, 30)

# Draw turtle legs / hands
draw_circle("green", -70, 30, 25)   # left front leg
draw_circle("green", 70, 30, 25)    # right front leg
draw_circle("green", -40, -60, 25)  # left back leg
draw_circle("green", 40, -60, 25)   # right back leg:

# Draw eyes
draw_circle("white", -10, 95, 10)
draw_circle("white", 10, 95, 10)
draw_circle("black", -10, 95, 5)
draw_circle("black", 10, 95, 5)

# Draw a smile
t.penup()
t.goto(-15, 75)
t.pendown()
t.pensize(3)
t.setheading(-60)
t.circle(15, 120)

t.hideturtle()
turtle.done()
