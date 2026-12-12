"""Luminous Bloom — layered rose petals with gradient rims."""
import math
import turtle

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#101014")
screen.title("Luminous Bloom")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)


def blend(c1, c2, f):
    return tuple(a + (b - a) * f for a, b in zip(c1, c2))


def petal_ring(n, radius, petal_len, hue_start, hue_end, twist, thickness):
    for i in range(n):
        frac = i / max(1, n - 1)
        col = blend(hue_start, hue_end, frac)
        t.penup()
        t.goto(0, 0)
        t.pendown()
        t.setheading(360 / n * i)
        t.pencolor(col)
        t.pensize(thickness)
        t.fillcolor((col[0] * 0.25, col[1] * 0.25, col[2] * 0.25))
        t.begin_fill()
        # curved petal using two arcs
        t.forward(radius * 0.25)
        t.circle(petal_len, 90 + twist)
        t.circle(petal_len * 0.55, 90 - twist * 2)
        t.circle(petal_len, 90 + twist)
        t.forward(radius * 0.25)
        t.end_fill()


def main():
    palette = [
        ((1.0, 0.35, 0.55), (1.0, 0.85, 0.45)),   # pink -> gold
        ((0.55, 0.45, 1.0), (0.4, 0.95, 0.9)),    # violet -> aqua
        ((1.0, 0.55, 0.25), (1.0, 0.3, 0.6)),     # orange -> magenta
        ((0.35, 0.7, 1.0), (0.8, 1.0, 0.6)),      # blue -> lime
    ]

    # soft halo behind bloom
    t.penup()
    t.goto(0, -340)
    t.pendown()
    t.pensize(60)
    t.pencolor((0.16, 0.14, 0.28))
    t.circle(340)

    rings = [
        (26, 120, 170, 0),
        (22, 100, 140, 1),
        (18, 82, 115, 2),
        (14, 64, 92, 3),
        (10, 46, 68, 0),
        (7, 30, 46, 1),
    ]

    for idx, (n, rad, plen, pal) in enumerate(rings):
        c1, c2 = palette[pal]
        petal_ring(n, rad, plen, c1, c2, twist=18 - idx * 2, thickness=3 - idx // 3)

    # center swirl
    t.penup()
    t.goto(0, 0)
    t.pendown()
    t.pensize(4)
    t.setheading(0)
    for a in range(0, 720, 5):
        r = a / 24
        x = r * math.cos(math.radians(a))
        y = r * math.sin(math.radians(a))
        f = a / 720
        t.pencolor(1.0, 0.9 - f * 0.3, 0.5 - f * 0.3)
        t.goto(x, y)

    t.penup()
    t.dot(26, (1.0, 0.95, 0.75))
    t.dot(12, (1.0, 0.6, 0.3))

    # floating pollen sparks
    for i in range(60):
        a = i * 137.508  # golden angle
        r = 30 + 4.2 * i
        x = r * math.cos(math.radians(a))
        y = r * math.sin(math.radians(a))
        if abs(x) < 360 and abs(y) < 360:
            t.goto(x, y)
            t.dot(3 + (i % 3), (1.0, 0.95, 0.7))

    screen.update()
    screen.mainloop()


if __name__ == "__main__":
    main()
