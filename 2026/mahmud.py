import turtle


def draw_tree(t, length, depth):
    if depth == 0:
        t.dot(8, "forestgreen")
        return

    t.pensize(max(1, depth))
    t.pencolor("saddlebrown" if depth > 2 else "olivedrab")

    t.forward(length)
    t.left(25)
    draw_tree(t, length * 0.72, depth - 1)

    t.right(50)
    draw_tree(t, length * 0.72, depth - 1)

    t.left(25)
    t.backward(length)


screen = turtle.Screen()
screen.bgcolor("skyblue")

pen = turtle.Turtle()
pen.speed(0)
pen.left(90)
pen.penup()
pen.goto(0, -200)
pen.pendown()

draw_tree(pen, 100, 5)

screen.exitonclick()