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
s.hideturtle()

screen.tracer(0)




def circularRadar():
    t.teleport(0,-450)
    t.circle(450)
    screen.update()

def scanLine():

    rotation = 0
    s.pensize(2)
    s.pencolor(0,0.8,0)
    s.fillcolor(0.3,0.9,0.3)
    while True:
        x1 = 450*math.cos(rotation)
        y1 = 450*math.sin(rotation)

        x2 = 450*math.cos(rotation-0.2)
        y2 = 450*math.sin(rotation-0.2)
        s.clear()
        s.teleport(0,0)
        s.begin_fill()
        s.goto(x1,y1)
        s.goto(x2,y2)
        s.goto(0,0)
        s.end_fill()
        rotation += 0.001
        screen.update()
        time.sleep(0.001)


circularRadar()

scanLine()












screen.exitonclick()