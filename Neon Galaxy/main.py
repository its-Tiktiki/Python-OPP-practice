
import turtle
import colorsys
import math
import random

random.seed(7)
TILT = 0.45

screen = turtle.Screen()
screen.setup(780, 480)
screen.bgcolor("#000000")
screen.colormode(1.0)
screen.tracer(300, 0)  

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.penup()

C, S = math.cos(TILT), math.sin(TILT)
TAU = math.tau

def glow(h, v=1.0):
    return colorsys.hsv_to_rgb(h % 1, 0.7, v)

def place(x, y):
    y *= 0.55
    t.goto(x * C - y * S, x * S + y * C)

def stars():
    for _ in range(140):
        x = random.randint(-385, 385)
        y = random.randint(-235, 235)
        t.goto(x, y)
        t.dot(random.randint(1, 3), "white")

def dust():
    color = glow(0.7, 0.3)
    for _ in range(700):
        r = random.gauss(0, 120)
        a = random.uniform(0, TAU)
        place(r * math.cos(a), r * math.sin(a))
        t.dot(random.randint(2, 4), color)

def arms(count):
    for i in range(count):
        d = i / count
        hue = 0.13 - d * 0.55

        for k in range(4):
            a = k * math.pi / 2 + d * 5.5
            r = 10 + d * 290

            x = r * math.cos(a) + random.gauss(0, 5)
            y = r * math.sin(a) + random.gauss(0, 5)

            place(x, y)

            v = random.uniform(0.6, 1)
            size = random.randint(2, 4)

            t.dot(size, glow(hue, v))

def core():
    color = glow(0.12)

    for _ in range(260):
        r = random.gauss(0, 26)
        a = random.uniform(0, TAU)
        place(r * math.cos(a), r * math.sin(a))
        t.dot(random.randint(2, 5), color)

def sparkle():
    for _ in range(40):
        r = random.gauss(0, 150)
        a = random.gauss(0, TAU)
        place(r * math.cos(a), r * math.sin(a))
        t.dot(random.randint(5, 8), "white")

stars()
dust()
arms(900)
core()
sparkle()

t.goto(0, 0)
t.dot(26, "#fff3c4")

turtle.done()
