import turtle


# 1. Создание окна
screen = turtle.Screen()
screen.setup(600, 600)
screen.bgcolor("darkblue")
screen.title("Simple Snowflake")




# 2. Рисование одного луча
def draw_branch(pen):
    pen.forward(100)

    pen.backward(40)
    pen.left(45)
    pen.forward(30)

    pen.backward(30)
    pen.right(90)
    pen.forward(30)

    pen.backward(30)
    pen.left(45)
    pen.backward(60)


# 3. Рисование всей снежинки
def draw_snowflake(x, y):
    pen = turtle.Turtle()
    pen.speed(0)
    pen.color("cyan")
    pen.pensize(3)
    pen.hideturtle()
    pen.penup()
    pen.goto(x, y)
    pen.down()
    for i in range(6):
        draw_branch(pen)
        pen.right(60)


# 4. Запуск
draw_snowflake(50,60)
draw_snowflake(-80,-80)

turtle.done()
