
import turtle

screen = turtle.Screen()
screen.bgcolor("midnightblue")

t = turtle.Turtle()
t.speed(3)


# Function 1: Brown tree trunk
def draw_trunk():
    t.penup()
    t.goto(-15, -75)
    t.pendown()
    t.color("saddlebrown")
    t.begin_fill()

    for i in range(2):
        t.forward(40)
        t.right(90)
        t.forward(50)
        t.right(90)

    t.end_fill()


# Function 2: Green triangle
def draw_triangle(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color("forestgreen")
    t.begin_fill()

    for i in range(3):
        t.forward(200)
        t.left(120)

    t.end_fill()


# Function 3: Yellow star
def draw_star():
    t.penup()
    t.goto(-15, 200)
    t.pendown()
    t.color("gold")
    t.begin_fill()

    for i in range(5):
        t.forward(30)
        t.right(144)

    t.end_fill()


# Function 4: Christmas greeting
def write_greeting():
    t.penup()
    t.goto(0, -180)
    t.pendown()
    t.color("white")
    t.write("Merry Christmas!", align="center",
            font=("Arial", 16, "bold"))
    t.penup()


# DECOMPOSITION
draw_trunk()

draw_triangle(-100, -70)
draw_triangle(-100, 20)

draw_star()
write_greeting()

turtle.done()
