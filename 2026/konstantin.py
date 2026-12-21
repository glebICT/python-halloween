
import random
import turtle

t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("#0f172a")  # Темно-синий ночной фон



# Функция рисования треугольника
def triangle(x, y, size, color):
    t.penup()
    t.goto(x, y)
    t.color(color)
    t.begin_fill()
    t.pendown()

    for i in range(3):
        t.forward(size)
        t.left(120)

    t.end_fill()


# Функция рисования круга (для шариков и снежинок)
def circle(x, y, radius, color):
    t.penup()
    t.goto(x, y)
    t.color(color)
    t.begin_fill()
    t.pendown()
    t.circle(radius)
    t.end_fill()


# Функция рисования звездочки на макушке
def star(x, y, size, color):
    t.penup()
    t.goto(x, y)
    t.color(color)
    t.begin_fill()
    t.pendown()
    for i in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()


# Рисуем елочку
def tree():
    # Ветви елки
    triangle(-90, -100, 180, "#16a34a")
    triangle(-75, -15, 150, "#22c55e")
    triangle(-60, 60, 120, "#4ade80")

    # Ствол дерева
    t.penup()
    t.goto(-15, -150)
    t.color("#78350f")
    t.begin_fill()
    t.pendown()
    for i in range(2):
        t.forward(30)
        t.left(90)
        t.forward(50)
        t.left(90)
    t.end_fill()

    # Звезда
    star(-8, 140, 18, "#facc15")

    # Новогодние шарики
    colors = ["#ef4444", "#38bdf8", "#facc15", "#ffffff"]
    for i in range(12):
        x = random.randint(-55, 55)
        y = random.randint(-70, 110)
        circle(x, y, 4, random.choice(colors))


# Рисуем снег и сугробы
def snow():
    # Земля / сугроб внизу
    t.penup()
    t.goto(-350, -220)
    t.color("#f1f5f9")
    t.begin_fill()
    t.pendown()
    t.forward(700)
    t.right(90)
    t.forward(80)
    t.right(90)
    t.forward(700)
    t.right(90)
    t.forward(80)
    t.right(90)
    t.end_fill()

    # Падающие снежинки
    for i in range(40):
        x = random.randint(-320, 320)
        y = random.randint(-120, 240)
        circle(x, y, random.randint(2, 4), "#ffffff")


# Главная функция
def main():
    snow()
    tree()

    # Текст поздравления
    t.penup()
    t.goto(0, 230)
    t.color("#f8fafc")
    t.write(
        "Happy New Year!",
        align="center",
        font=("Arial", 22, "bold"),
    )


main()
turtle.done()