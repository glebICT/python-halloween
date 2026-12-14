
import turtle
import time

screen = turtle.Screen()
screen.setup(800, 500)
screen.bgcolor("lightblue")
screen.tracer(0)

bob = turtle.Turtle()
bob.speed(0)
bob.hideturtle()

def rectangle(x, y, width, height, color):
    bob.penup()
    bob.goto(x, y)
    bob.color(color)
    bob.begin_fill()

    for i in range(2):
        bob.forward(width)
        bob.left(90)
        bob.forward(height)
        bob.left(90)

    bob.end_fill()

def draw_road():
    rectangle(-400, -150, 800, 100, "gray")

def draw_pole():
    rectangle(180, -50, 15, 200, "black")
    rectangle(160, 150, 55, 12, "yellow")

def draw_car(x):
    bob.clear()

    # Body
    rectangle(x, -100, 110, 35, "red")

    # Roof
    rectangle(x + 25, -65, 60, 30, "darkred")

    # Windows
    rectangle(x + 32, -60, 22, 20, "lightblue")
    rectangle(x + 58, -60, 22, 20, "lightblue")

    # Wheels
    for wheel in [x + 25, x + 85]:
        bob.penup()
        bob.goto(wheel, -105)
        bob.color("black")
        bob.begin_fill()
        bob.circle(15)
        bob.end_fill()

# Scene
draw_road()
draw_pole()
screen.update()
v = "text"
# Car driving
for x in range(-300, 80, 5):
    draw_road()
    draw_pole()
    draw_car(x)
    screen.update()
    time.sleep(0.03)

# Crash
bob.clear()
draw_road()
draw_pole()
draw_car(80)

bob.penup()
bob.goto(100, 80)
bob.color("red")
bob.write("BOOOOM!!!", font=("Arial", 30, "bold"))

screen.update()
turtle.done()