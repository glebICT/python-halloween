import turtle
t=turtle.Turtle(); t.speed(0); t.pensize(3)
def limb(x,y,l):
    t.penup(); t.goto(x,y); t.pendown(); t.goto(x+l[0],y+l[1])
limb(-100,-100,(0,250)); limb(-100,150,(150,0)); limb(50,150,(0,-50))
t.penup(); t.goto(45,50); t.pendown(); t.circle(25)
limb1=limb(50,50,(0,-100))
limb2=limb(50,20,(-35,-30))
limb3=limb(50,20,(35,-30))
limb4=limb(50,-50,(-30,-40))
limb5=limb(50,-50,(30,-40))
t.hideturtle(); turtle.done()