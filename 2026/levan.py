import turtle as t
import random

t.setup(700, 500)
t.bgcolor("midnightblue")
t.tracer(0)
t.hideturtle()
t.penup()


def ball(x, y, size, color):
    t.goto(x, y)
    t.dot(size, color)


def branch(x, y, size):
    t.color("forestgreen")
    t.goto(x - size, y)
    t.pendown()
    t.begin_fill()
    t.goto(x, y + size)
    t.goto(x + size, y)
    t.goto(x - size, y)
    t.end_fill()
    t.penup()
    return y + size


def star(x, y):
    t.goto(x - 30, y + 10)
    t.setheading(0)
    t.color("gold")
    t.pendown()
    t.begin_fill()

    for i in range(5):
        t.forward(60)
        t.right(144)

    t.end_fill()
    t.penup()
    ball(x, y, 23, "gold")


def snowman(x, y):
    ball(x, y, 150, "white")
    ball(x, y + 100, 100, "white")

    ball(x - 17, y + 108, 9, "black")
    ball(x + 17, y + 108, 9, "black")
    ball(x, y + 95, 15, "orange")

    ball(x - 13, y + 81, 5, "black")
    ball(x, y + 77, 5, "black")
    ball(x + 13, y + 81, 5, "black")

    for i in range(3):
        ball(x, y + 20 - i * 25, 12, "black")

    t.goto(x - 50, y + 100)
    t.color("red")
    t.pensize(7)
    t.setheading(90)
    t.pendown()
    t.circle(-50, 180)
    t.penup()

    ball(x - 50, y + 100, 29, "red")
    ball(x + 50, y + 100, 29, "red")

    t.goto(x - 40, y + 54)
    t.pensize(16)
    t.pendown()
    t.goto(x + 40, y + 54)
    t.goto(x + 65, y + 14)
    t.penup()


ball(-160, -640, 1000, "aliceblue")
ball(210, -625, 1000, "aliceblue")

random.seed(12)

for i in range(75):
    x = random.randint(-340, 340)
    y = random.randint(-145, 240)
    ball(x, y, random.randint(3, 8), "white")

ball(230, 160, 85, "lemonchiffon")
ball(247, 174, 75, "midnightblue")

ball(-130, -127, 64, "saddlebrown")

branch(-130, -110, 145)
branch(-130, -30, 115)
top = branch(-130, 45, 85)

star(-130, top)

ball(-140, 75, 18, "red")
ball(-175, 0, 20, "gold")
ball(-90, 15, 20, "hotpink")
ball(-210, -80, 20, "red")
ball(-125, -60, 20, "deepskyblue")
ball(-55, -85, 20, "gold")

snowman(135, -105)

t.update()
t.done()