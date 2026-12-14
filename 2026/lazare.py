import turtle

# Setup screen and window
screen = turtle.Screen()
screen.bgcolor("#0B132B")  # Dark winter night background
screen.title("Christmas Art Project - Python Turtle")

# Initialize turtle
t = turtle.Turtle()
t.speed(0)  # Fastest drawing speed
t.hideturtle()

# Custom function to draw rectangles (for trunk and presents)
def draw_rectangle(x, y, width, height, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()

# Custom function to draw triangles (for tree tiers)
def draw_triangle(x, y, base, height, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(color)
    t.begin_fill()
    t.goto(x + base / 2, y + height)
    t.goto(x + base, y)
    t.goto(x, y)
    t.end_fill()

# Custom function to draw a 5-pointed star
def draw_star(x, y, size, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(color)
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()

# Custom function to draw circular ornaments
def draw_circle(x, y, radius, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

# --- DRAWING THE SCENE ---

# 1. Draw Tree Trunk
draw_rectangle(-15, -180, 30, 50, "#8B4513")

# 2. Draw Tree Layers (bottom to top)
draw_triangle(-100, -130, 200, 70, "#1B4D3E")
draw_triangle(-80, -60, 160, 70, "#225E4B")
draw_triangle(-60, 10, 120, 70, "#2D705C")

# 3. Draw Golden Star on Top
draw_star(-18, 95, 36, "#FFD700")

# 4. Draw Ornaments (x, y, radius, color)
ornaments = [
    (-25, -90, 7, "#FF3333"), 
    (20, -100, 7, "#FFD700"),
    (-40, -20, 7, "#3399FF"), 
    (30, -15, 7, "#FF3333"),
    (-15, 30, 7, "#FFD700"), 
    (15, 25, 7, "#33FF66")
]
for x, y, r, c in ornaments:
    draw_circle(x, y, r, c)

# 5. Draw Presents under the Tree
draw_rectangle(-55, -180, 35, 35, "#CC0000")  # Red present
draw_rectangle(20, -180, 45, 30, "#3366CC")   # Blue present

# # Keep window open until clicked
turtle.done()