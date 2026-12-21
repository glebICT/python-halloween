import turtle
import random

screen = turtle.Screen()
screen.setup(800, 600)
screen.bgcolor("midnight blue")
screen.title("Happy New Year!")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()



# Draw a tree
def tree():
    t.penup()
    t.goto(0, -200)
    t.color("brown")
    t.pendown()
    t.begin_fill()
    for i in range(2):
        t.forward(40)
        t.left(90)
        t.forward(60)
        t.left(90)
    t.end_fill()

    for y in [-150, -80, -10]:
        t.penup()
        t.goto(-100, y)
        t.color("forest green")
        t.begin_fill()
        t.pendown()
        for i in range(3):
            t.forward(200)
            t.left(120)
        t.end_fill()

# Draw a star
def star():
    t.penup()
    t.goto(-20, 70)
    t.color("gold")
    t.begin_fill()
    t.pendown()
    for i in range(5):
        t.forward(40)
        t.right(144)
    t.end_fill()

# Draw snow
def snow():
    t.color("white")
    for i in range(40):
        x = random.randint(-380, 380)
        y = random.randint(-280, 280)
        t.penup()
        t.goto(x, y)
        t.dot(5)

tree()
star()
snow()
# Greeting
t.penup()
t.goto(0, 220)
t.color("gold")
t.write("HAPPY NEW YEAR!", align="center",
        font=("Arial", 25, "bold"))

turtle.done()
