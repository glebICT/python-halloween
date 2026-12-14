import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("darkslategray")
screen.title("Turtle Christmas Tree")

pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()


def draw_rectangle(width, height, color):
  pen.fillcolor(color)
  pen.begin_fill()
  for _ in range(2):
    pen.forward(width)
    pen.left(90)
    pen.forward(height)
    pen.left(90)
  pen.end_fill()


def draw_triangle(base, color):
  pen.fillcolor(color)
  pen.begin_fill()
  for _ in range(3):
    pen.forward(base)
    pen.left(120)
  pen.end_fill()


def draw_circle(x, y, radius, color):
  pen.penup()
  pen.goto(x, y - radius)
  pen.pendown()
  pen.fillcolor(color)
  pen.begin_fill()
  pen.circle(radius)
  pen.end_fill()


def draw_star(x, y, size, color):
  pen.penup()
  pen.goto(x, y)
  pen.pendown()
  pen.fillcolor(color)
  pen.begin_fill()
  for _ in range(5):
    pen.forward(size)
    pen.right(144)
  pen.end_fill()


# Draw trunk
pen.penup()
pen.goto(-25, -200)
pen.pendown()
draw_rectangle(50, 70, "chocolate")

# Draw overlapping green tiers (bottom to top)
tiers = [
    (-140, -130, 280, "darkgreen"),
    (-110, -50, 220, "teal"),
    (-80, 25, 160, "cadetblue"),
    (-50, 90, 100, "palegreen"),
]

for start_x, start_y, width, color in tiers:
  pen.penup()
  pen.goto(start_x, start_y)
  pen.pendown()
  draw_triangle(width, color)

# Draw ornaments
ornaments = [
    (-70, -110, 9, "magenta"),
    (15, -95, 9, "coral"),
    (75, -115, 9, "cyan"),
    (-45, -30, 8, "orchid"),
    (35, -20, 8, "plum"),
    (-20, 40, 7, "aquamarine"),
    (25, 50, 7, "salmon"),
]

for ox, oy, r, col in ornaments:
  draw_circle(ox, oy, r, col)

# Draw star on top
draw_star(-18, 180, 36, "peachpuff")

# Keep window open until clicked
screen.exitonclick()
