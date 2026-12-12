"""Fireworks Night — exploding bursts over a dark skyline."""
import math
import random
import turtle

random.seed(42)

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#050510")
screen.title("Fireworks Night")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

PALETTES = [
    ["#ff5e7a", "#ffd27f", "#fff3c4"],
    ["#7aa2ff", "#9bf6ff", "#e0fbff"],
    ["#c77dff", "#ff9e5e", "#ffd27f"],
    ["#80ffdb", "#72efdd", "#feebe6"],
    ["#ff4d6d", "#ff8fa3", "#ffd6e0"],
]


def burst(cx, cy, palette, rays, length):
    for i in range(rays):
        ang = 360 / rays * i + random.uniform(-4, 4)
        col = random.choice(palette)
        t.penup()
        t.goto(cx, cy)
        t.pendown()
        t.setheading(ang)
        t.pencolor(col)
        t.pensize(random.uniform(1.5, 3.5))
        # tapered ray made of dashes
        seg = random.uniform(0.55, 1.0)
        dist = length * seg
        steps = 7
        step = dist / steps
        x, y = cx, cy
        for s in range(steps):
            t.pencolor(col)
            t.pensize(max(0.6, 3.2 - s * 0.4))
            t.forward(step)
        # spark head
        t.pencolor("#ffffff")
        t.dot(random.uniform(2.5, 5))
        # trailing falling ember
        t.pencolor(col)
        t.setheading(random.uniform(250, 290))
        t.pensize(1)
        t.forward(random.uniform(8, 26))


def willow(cx, cy, palette, rays, length):
    for i in range(rays):
        ang = 360 / rays * i
        col = random.choice(palette)
        t.penup()
        t.goto(cx, cy)
        t.pendown()
        t.setheading(ang)
        t.pencolor(col)
        t.pensize(2)
        x, y = cx, cy
        for step in range(14):
            t.pencolor(col)
            t.pensize(max(0.5, 2.4 - step * 0.15))
            t.forward(length / 14)
            # droop gravity
            t.setheading(t.heading() - 7)
        t.dot(2.5, "#fff6d8")


def skyline():
    t.pensize(1)
    t.pencolor("#0d0d1f")
    t.fillcolor("#0d0d1f")
    t.penup()
    t.goto(-450, -450)
    t.pendown()
    t.begin_fill()
    x = -450
    while x < 450:
        h = random.uniform(40, 170)
        w = random.uniform(30, 75)
        t.goto(x, -450 + h)
        t.goto(x + w, -450 + h)
        t.goto(x + w, -450)
        x += w
    t.goto(450, -450)
    t.goto(450, -460)
    t.goto(-450, -460)
    t.end_fill()
    # lit windows
    for _ in range(260):
        wx = random.uniform(-440, 440)
        wy = random.uniform(-440, -300)
        if random.random() < 0.5:
            t.penup()
            t.goto(wx, wy)
            t.dot(3, random.choice(["#ffe08a", "#ffd27f", "#9bf6ff"]))


def main():
    skyline()

    # distant twinkles
    for _ in range(140):
        t.penup()
        t.goto(random.uniform(-440, 440), random.uniform(60, 440))
        b = random.uniform(0.3, 1)
        t.dot(random.uniform(1, 2.6), (b, b, min(1, b + 0.2)))

    # bursts
    placements = [
        (-220, 170, 0, 90, 210),
        (140, 260, 1, 110, 250),
        (300, 120, 2, 80, 190),
        (-60, 320, 3, 120, 230),
        (-330, 300, 4, 70, 170),
        (60, 130, 1, 100, 200),
    ]
    for cx, cy, p, rays, ln in placements:
        pal = PALETTES[p]
        if p in (0, 3):
            willow(cx, cy, pal, rays, ln)
        else:
            burst(cx, cy, pal, rays, ln)

    # one giant centerpiece burst
    burst(0, 380, PALETTES[0], 140, 300)
    burst(0, 380, PALETTES[2], 70, 160)

    screen.update()
    screen.mainloop()


if __name__ == "__main__":
    main()
