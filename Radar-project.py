# Import the turtle module
import turtle
import math
import time
import random

# Constants (you can change these)
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 900
WINDOW_TITLE = "Radar_Screen"

# Set up the screen object
turtle.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
screen = turtle.Screen()
screen.title(WINDOW_TITLE)

# Create the turtle object
t = turtle.Turtle() #main drawing turtle
s = turtle.Turtle()
tar = turtle.Turtle()
t.hideturtle()
s.hideturtle()
tar.hideturtle()
screen.tracer(0)






def circularRadar():
    t.teleport(0,-450)
    t.circle(450)
    screen.update()



def scanLine(rotation):
    s.pensize(2)
    s.pencolor(0,0.8,0)
    s.fillcolor(0.3,0.9,0.3)

    global x1
    x1 = 450*math.cos(rotation)
    global y1
    y1 = 450*math.sin(rotation)

    global x2
    x2 = 450*math.cos(rotation-0.1)
    global y2
    y2 = 450*math.sin(rotation-0.1)

    global x3
    x3 = 450*math.cos(rotation+0.1)

    global y3
    x3 = 450*math.sin(rotation+0.1)

    s.clear()
    s.teleport(0,0)
    s.begin_fill()
    s.goto(x1,y1)
    s.goto(x2,y2)
    s.goto(0,0)
    s.end_fill()
    screen.update()
    time.sleep(0.001)

def target():
    global x4
    x4 = random.randint(-400, 400)
    global y4
    y4 = random.randint(-400, 400)
    tar.teleport(x4,y4)
    tar.pensize(6)
    tar.pencolor(0,0,0)
    tar.circle(5)
    screen.update()

def targetLines():
    tar.pensize(2)
    tar.pencolor(0,0,0)
    tar.teleport(0,0)
    tar.goto(x1,y1)
    tar.goto(x4,y4)
    tar.goto(0,0)
    screen.update()
    tar.clear()

def scanCheck():

    d1 = 450
    d2 = math.sqrt((x4-x1)**2+(y4-y1)**2)
    d3 = math.sqrt(x4**2+y4**2)

    num = d1**2+d3**2-d2**2
    dem = 2*d1*d3

    cosa = num/dem

    ang = math.degrees(math.acos(cosa))

    if ang <=6 and d3<d1:
        return True
    else:
        return (ang)



circularRadar()

target()

n=0
while True:
    n=n+0.002

    scanLine(n)
    print(scanCheck())














screen.exitonclick()