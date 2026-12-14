import turtle

# Colors
left_color = "yellow"
right_color = "blue"
figure_color = "white"

# Screen settings
screen = turtle.Screen()
screen.setup(600, 400)
screen.bgcolor(left_color)
screen.title("CS2 - Title Screen 2")

# Create turtle
t = turtle.Turtle()
t.speed(0)
t.hideturtle()


# Function to draw a rectangle
def draw_rectangle(x, y, width, height, color):
    t.penup()
    t.goto(x, y)
    t.color(color)
    t.pendown()
    t.begin_fill()

    for i in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)

    t.end_fill()


# Function to draw a small player
def draw_player():
    t.color(figure_color)

    # Head
    t.penup()
    t.goto(-10, 30)
    t.pendown()
    t.begin_fill()
    t.circle(15)
    t.end_fill()

    # Body
    draw_rectangle(-20, -30, 40, 60, figure_color)

    # Legs
    draw_rectangle(-20, -80, 15, 50, figure_color)
    draw_rectangle(5, -80, 15, 50, figure_color)

    # Arms
    draw_rectangle(-45, 0, 25, 10, figure_color)
    draw_rectangle(20, 0, 25, 10, figure_color)


# Draw the background
draw_rectangle(0, -200, 300, 400, right_color)

# Draw the player
draw_player()

turtle.done()