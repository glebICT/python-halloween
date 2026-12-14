import turtle

def candle(x, y, width, height):
    sanya = turtle.Turtle()

    sanya.penup()
    sanya.setx(x)
    sanya.sety(y)
    sanya.pendown()

    sanya.fillcolor('red')

    sanya.begin_fill()

    sanya.color('red')

    sanya.forward(width)
    sanya.left(90)
    sanya.forward(height)
    sanya.left(90)
    sanya.forward(width)
    sanya.left(90)
    sanya.forward(height)
    sanya.left(90)

    sanya.end_fill()

    sanya.penup()
    sanya.forward(width/2)
    sanya.lt(90)
    sanya.forward(height)

    sanya.pendown()

    sanya.penup()

    sanya.forward(10)

    sanya.pendown()

    sanya.fillcolor('yellow')

    sanya.begin_fill()
    sanya.color('yellow')

    sanya.rt(45)
    sanya.circle(20, extent = 90)
    sanya.lt(90)
    sanya.circle(20, extent = 90)
    sanya.end_fill()

    sanya.penup()
    sanya.forward(300)

    turtle.bgcolor('black')



candle(30, 30, 20, 60)
candle(-30, -30, 60, 20)


turtle.done()
