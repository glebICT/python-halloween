import time
import turtle


def tiam_envelope(width=200, height=150):
  t = turtle.Turtle()
  t.speed(3)

  t.fillcolor("red")
  t.pencolor("darkred")
  t.pensize(2)

  t.begin_fill()
  for _ in range(2):
    t.forward(width)
    t.left(90)
    t.forward(height)
    t.left(90)
  t.end_fill()

  t.penup()
  t.goto(0, height)
  t.pendown()

  t.fillcolor("orange")
  t.begin_fill()
  t.goto(width / 2, height * 0.4)
  t.goto(width, height)
  t.goto(0, height)
  t.end_fill()

  t.penup()
  t.goto(0, 0)
  t.pendown()
  t.goto(width * 0.38, height * 0.52)

  t.penup()
  t.goto(width, 0)
  t.pendown()
  t.goto(width * 0.62, height * 0.52)

  t.hideturtle()
  time.sleep(300)


tiam_envelope()

turtle.done()