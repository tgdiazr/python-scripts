import turtle

# named constants - always capital
NUM_CIRCLES = 36
RADIUS = 100       # radius of each circle
ANGLE = 10         # angle to turn
ANIMATION_SPEED = 0

# create turtle object
t = turtle.Turtle()

# set animation speed
t.speed(ANIMATION_SPEED)

colors = ["red", "blue", "green", "purple"]

# draw 36 circles, tilted 10 degrees each time
for x in range(NUM_CIRCLES):
        t.pencolor(colors[x % len(colors)])
        t.circle(RADIUS)
        t.left(ANGLE)

turtle.done()
