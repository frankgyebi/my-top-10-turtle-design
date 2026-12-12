"""Hypno Squares — rotating nested squares forming a tunnel vortex."""
import math
import turtle

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#0a0a12")
screen.title("Hypno Squares")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)


def hue_to_rgb(h):
    h = h % 360
    c = 1.0
    x = 1 - abs((h / 60) % 2 - 1)
    m = 0.0
    if h < 60:
        r, g, b = c, x, m
    elif h < 120:
        r, g, b = x, c, m
    elif h < 180:
        r, g, b = m, c, x
    elif h < 240:
        r, g, b = m, x, c
    elif h < 300:
        r, g, b = x, m, c
    else:
        r, g, b = c, m, x
    return (r, g, b)


def square(size, heading, color, width):
    t.pencolor(color)
    t.pensize(width)
    t.penup()
    t.setheading(heading)
    t.forward(0)
    # center the square
    back = size / 2 * math.sqrt(2)
    t.setheading(heading + 225)
    t.forward(0)
    t.pendown()
    t.setheading(heading)
    for _ in range(4):
        t.forward(size)
        t.left(90)


def centered_square(size, heading, color, width):
    t.pencolor(color)
    t.pensize(width)
    t.penup()
    t.setheading(heading + 135)
    t.forward(size / 2 * math.sqrt(2))
    t.pendown()
    t.setheading(heading)
    for _ in range(4):
        t.forward(size)
        t.left(90)
    t.penup()
    t.setheading(heading + 315)
    t.forward(size / 2 * math.sqrt(2))
    t.pendown()


def main():
    # faint background grid glow
    t.pencolor("#16162a")
    t.pensize(1)
    for i in range(-400, 401, 50):
        t.penup()
        t.goto(i, -420)
        t.pendown()
        t.goto(i, 420)
        t.penup()
        t.goto(-420, i)
        t.pendown()
        t.goto(420, i)

    # tunnel: squares shrinking with twist and shifting hue
    n = 90
    for i in range(n):
        f = i / n
        size = 760 * (0.035 + 0.965 * (1 - f) ** 1.6) + 8
        heading = i * 7.5
        hue = 200 + i * 6.5
        col = hue_to_rgb(hue)
        # brighten toward the mouth of the tunnel
        boost = 0.35 + 0.65 * (1 - f)
        col = tuple(min(1.0, c * boost + 0.05) for c in col)
        centered_square(size, heading, col, max(1.0, 4.5 - f * 3))

    # glowing core
    for r in (46, 34, 22, 12):
        t.penup()
        t.goto(0, -r)
        t.pendown()
        t.setheading(0)
        t.pencolor(hue_to_rgb(320 + r * 2))
        t.pensize(6)
        t.circle(r)

    # orbiting motes on a spiral
    for i in range(160):
        a = i * 0.55
        r = 6 + i * 2.6
        x = r * math.cos(a)
        y = r * math.sin(a)
        if abs(x) < 430 and abs(y) < 430:
            t.penup()
            t.goto(x, y)
            t.dot(2.6, hue_to_rgb(200 + i * 2.4))

    screen.update()
    screen.mainloop()


if __name__ == "__main__":
    main()
