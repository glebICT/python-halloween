import turtle
import random

# Setup
screen = turtle.Screen()
screen.setup(900, 650)
screen.bgcolor("#07152E")
screen.title("Starry Night")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# Function 1: draw a star
def draw_star(x, y, size):
    t.penup()
    t.goto(x, y)
    t.pendown()

    t.color("#FFF4A3")
    t.begin_fill()

    for i in range(5):
        t.forward(size)
        t.right(144)

    t.end_fill()


# Function 2: draw the moon
def draw_moon(x, y, size):
    t.penup()
    t.goto(x, y - size)
    t.pendown()

    t.color("#FFEFA6")
    t.begin_fill()
    t.circle(size)
    t.end_fill()

    # Moon shadow
    t.color("#07152E")
    t.penup()
    t.goto(x + size * 0.35, y - size * 0.8)
    t.pendown()
    t.begin_fill()
    t.circle(size * 0.85)
    t.end_fill()


# Moon
draw_moon(300, 200, 70)

# Stars
stars = [
    (-350, 250, 15),
    (-250, 180, 10),
    (-150, 280, 12),
    (-50, 210, 8),
    (50, 300, 14),
    (150, 230, 9),
    (220, 320, 12),
    (400, 270, 10),
    (-400, 120, 8),
    (-300, 80, 12),
    (-100, 100, 9),
    (100, 130, 11),
    (450, 120, 8),
]

for x, y, size in stars:
    draw_star(x, y, size)

# Small stars
random.seed(10)

for i in range(50):
    x = random.randint(-430, 430)
    y = random.randint(40, 310)

    t.penup()
    t.goto(x, y)
    t.dot(random.choice([2, 3, 4]), "#FFFFFF")

# Ground / hills
t.color("#0B1020")
t.penup()
t.goto(-450, -250)
t.pendown()

t.begin_fill()
t.goto(-450, -325)
t.goto(450, -325)
t.goto(450, -220)
t.goto(350, -180)
t.goto(250, -230)
t.goto(150, -170)
t.goto(50, -230)
t.goto(-50, -180)
t.goto(-160, -240)
t.goto(-270, -190)
t.goto(-350, -240)
t.goto(-450, -200)
t.goto(-450, -250)
t.end_fill()

screen.update()
turtle.done()