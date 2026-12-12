"""Sacred Mandala — layered petals with symmetric jewel tones."""
import math
import turtle

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#0b0d1a")
screen.title("Sacred Mandala")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.pensize(2)

LAYERS = [
    {"radius": 60,  "petals": 12, "col": "#ff5e7a", "ring": "#ffd27f"},
    {"radius": 120, "petals": 18, "col": "#c77dff", "ring": "#9bf6ff"},
    {"radius": 185, "petals": 24, "col": "#7aa2ff", "ring": "#ffd27f"},
    {"radius": 255, "petals": 30, "col": "#ff9e5e", "ring": "#c77dff"},
    {"radius": 330, "petals": 36, "col": "#9bf6ff", "ring": "#ff5e7a"},
]


def circle_at(x, y, r, color, fill=False, width=2):
    t.penup()
    t.goto(x, y - r)
    t.pendown()
    t.setheading(0)
    t.pencolor(color)
    t.pensize(width)
    if fill:
        t.fillcolor(color)
        t.begin_fill()
    t.circle(r)
    if fill:
        t.end_fill()


def petal(length, width_deg, color, fill_alpha_col):
    t.pencolor(color)
    t.fillcolor(fill_alpha_col)
    t.begin_fill()
    t.left(width_deg)
    t.forward(length)
    t.circle(length * 0.35, width_deg * 1.6)
    t.forward(length)
    t.circle(length * 0.35, 360 - width_deg * 1.6 - width_deg * 0)
    t.end_fill()
    t.setheading(t.heading() + width_deg)


def main():
    # outer decorative rings
    for r, c, w in [(370, "#ffd27f", 3), (355, "#7aa2ff", 1), (342, "#ff5e7a", 1)]:
        circle_at(0, 0, r, c, width=w)

    for layer in reversed(LAYERS):
        r = layer["radius"]
        n = layer["petals"]
        col = layer["col"]
        ring = layer["ring"]

        # guide ring
        circle_at(0, 0, r, ring, width=1)

        for i in range(n):
            t.penup()
            t.goto(0, 0)
            t.pendown()
            t.setheading(360 / n * i)
            t.forward(r)
            # jewel dot at ring
            t.pencolor(ring)
            t.dot(9, col)
            # inner small petal
            t.setheading(360 / n * i)
            t.pencolor(col)
            t.fillcolor(col)
            t.begin_fill()
            t.circle(16, 60)
            t.left(120)
            t.circle(16, 60)
            t.end_fill()

        # beads between petals
        for i in range(n):
            a = math.radians(360 / n * (i + 0.5))
            x = r * math.cos(a)
            y = r * math.sin(a)
            t.penup()
            t.goto(x, y)
            t.pendown()
            t.dot(7, ring)

    # glowing core
    circle_at(0, 0, 44, "#ffd27f", fill=True, width=2)
    circle_at(0, 0, 30, "#ff5e7a", fill=True, width=2)
    circle_at(0, 0, 16, "#fff3c4", fill=True, width=2)

    # radial spokes
    t.pencolor("#3a3f6b")
    t.pensize(1)
    for i in range(48):
        t.penup()
        t.goto(0, 0)
        t.pendown()
        t.setheading(i * 7.5)
        t.forward(340)

    screen.update()
    screen.mainloop()


if __name__ == "__main__":
    main()
