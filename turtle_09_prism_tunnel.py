"""Prism Tunnel — rotating hexagonal aperture with rainbow twist."""
import math
import turtle

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#050508")
screen.title("Prism Tunnel")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)


def hue_col(h):
    """Full-spectrum color from a hue in degrees."""
    h %= 360
    x = 1 - abs((h / 60) % 2 - 1)
    seg = int(h // 60) % 6
    r, g, b = [(1, x, 0), (x, 1, 0), (0, 1, x),
               (0, x, 1), (x, 0, 1), (1, 0, x)][seg]
    return (r, g, b)


def polygon(cx, cy, radius, sides, heading, color, width):
    t.pencolor(color)
    t.pensize(width)
    t.penup()
    a0 = math.radians(heading)
    t.goto(cx + radius * math.cos(a0), cy + radius * math.sin(a0))
    t.pendown()
    for k in range(sides):
        a1 = math.radians(heading + 360 / sides * (k + 1))
        t.goto(cx + radius * math.cos(a1), cy + radius * math.sin(a1))


def main():
    # faint radial light beams (drawn first, behind the tunnel)
    for k in range(24):
        a = math.radians(k * 15)
        t.penup()
        t.goto(0, 0)
        t.pendown()
        t.setheading(math.degrees(a))
        t.pencolor((0.16, 0.16, 0.26))
        t.pensize(1)
        t.forward(440)

    # hexagonal aperture: 60 rings, exponential growth, steady twist
    layers = 60
    for i in range(layers):
        f = i / layers
        radius = 26 + 404 * (f ** 1.3)
        heading = i * 6.0
        hue = 15 + f * 330
        boost = 0.5 + 0.5 * f
        col = tuple(min(1.0, c * boost + 0.04) for c in hue_col(hue))
        polygon(0, 0, radius, 6, heading, col, max(1.0, 4.6 - f * 3.2))
        # interleaved triangle family for an iris-diaphragm feel
        if i % 3 == 0 and radius > 75:
            tri = tuple(min(1.0, c * boost) for c in hue_col(hue + 30))
            polygon(0, 0, radius * 0.87, 3, heading + 30, tri,
                    max(1.0, 2.8 - f * 1.8))

    # white-hot inner rings for depth
    for r, w in [(58, 3), (42, 3), (28, 2.5), (16, 2)]:
        polygon(0, 0, r, 6, r * 3, (1.0, 1.0, 1.0), w)

    # dust particles along the tunnel wall
    for k in range(240):
        a = k * 2.399963  # golden angle
        r = 30 + 1.75 * k
        if r > 440:
            break
        x, y = r * math.cos(a), r * math.sin(a)
        t.penup()
        t.goto(x, y)
        t.dot(2.4, hue_col(k * 4.7))

    # blazing core
    for rad, col, w in [(14, "#ffffff", 8), (7, "#ffd27f", 6)]:
        t.penup()
        t.goto(0, -rad)
        t.pendown()
        t.setheading(0)
        t.pencolor(col)
        t.pensize(w)
        t.circle(rad)

    screen.update()
    screen.mainloop()


if __name__ == "__main__":
    main()
