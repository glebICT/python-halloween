import turtle

screen = turtle.Screen()
screen.bgcolor("lightgreen")

house = turtle.Turtle()
house.speed(5)
house.pensize(3)

def draw_house(color):

    # House body
    house.penup()
    house.goto(-100, -100)
    house.pendown()
    house.fillcolor(color)
    house.begin_fill()
    for i in range(4):
        house.forward(200)
        house.left(90)
    house.end_fill()

    # Roof
    house.fillcolor("red")
    house.begin_fill()
    house.goto(0, 150)
    house.goto(100, 100)
    house.end_fill()

    # Door
    house.penup()
    house.goto(-25, -100)
    house.pendown()
    house.fillcolor("brown")
    house.begin_fill()
    for i in range(2):
        house.forward(50)
        house.left(90)
        house.forward(80)
        house.left(90)
    house.end_fill()

    # Window
    house.penup()
    house.goto(40, 20)
    house.pendown()
    house.fillcolor("yellow")
    house.begin_fill()
    for i in range(4):
        house.forward(35)
        house.left(90)
    house.end_fill()

draw_house("purple")

turtle.done()