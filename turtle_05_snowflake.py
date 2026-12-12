"""Aurora Snowflake — Koch-style fractal crystals in icy gradients."""
import math
import turtle

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#07101f")
screen.title("Aurora Snowflake")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)


def koch(points, depth):
    if depth == 0:
        return points
    new = []
    for i in range(len(points) - 1):
        p1, p2 = points[i], points[i + 1]
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        a = (p1[0] + dx / 3, p1[1] + dy / 3)
        b = (p1[0] + 2 * dx / 3, p1[1] + 2 * dy / 3)
        # apex of equilateral triangle pointing left of p1->p2
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        ux, uy = -dy, dx
        norm = math.hypot(ux, uy) or 1
        h = math.hypot(dx, dy) / 3 * math.sqrt(3) / 2
        apex = (mx + ux / norm * h, my + uy / norm * h)
        new += [p1, a, apex, b]
    new.append(points[-1])
    return new


def draw_polyline(pts, color, width):
    t.penup()
    t.goto(pts[0])
    t.pendown()
    t.pencolor(color)
    t.pensize(width)
    for p in pts[1:]:
        t.goto(p)


def aurora_bg():
    bands = [
        ((0.05, 0.25, 0.35), 420),
        ((0.10, 0.45, 0.45), 380),
        ((0.25, 0.15, 0.5), 340),
    ]
    for col, r in bands:
        t.penup()
        t.goto(-450, -r * 0.15)
        t.pendown()
        t.pensize(70)
        t.pencolor(col)
        t.setheading(8)
        for _ in range(9):
            t.forward(110)
            t.left(6)
    t.pensize(1)


def main():
    aurora_bg()

    # stars
    for i in range(180):
        x = (i * 71) % 880 - 440
        y = (i * 131) % 880 - 440
        t.penup()
        t.goto(x, y)
        b = 0.4 + (i % 7) / 10
        t.dot(1.6 + (i % 3), (b, b, min(1, b + 0.3)))

    base = [(0, 340), (294, -170), (-294, -170), (0, 340)]
    pts = koch(base, 4)

    layers = [
        (340, "#e8f6ff", 4),
        (270, "#9bf6ff", 3),
        (200, "#7aa2ff", 2),
        (130, "#c77dff", 2),
    ]

    for scale, color, w in layers:
        scaled = [(x * scale / 340, y * scale / 340) for x, y in pts]
        draw_polyline(scaled, color, w)

    # inner hexagon web
    t.pencolor("#57e0e0")
    t.pensize(1.5)
    for r in (110, 165, 235):
        t.penup()
        t.goto(r, 0)
        t.pendown()
        t.setheading(90)
        for _ in range(6):
            t.circle(r, 60)  # each 60° arc continues around the same center
        t.penup()

    # radial spokes with beads
    for i in range(6):
        ang = math.radians(90 + i * 60)
        t.penup()
        t.goto(0, 0)
        t.pendown()
        t.setheading(90 + i * 60)
        t.pencolor("#8fd8ff")
        t.pensize(1.2)
        t.forward(330)
        for rr in (120, 210, 300):
            t.penup()
            t.goto(rr * math.cos(ang), rr * math.sin(ang))
            t.pendown()
            t.dot(8, "#e8f6ff")
            t.dot(4, "#7aa2ff")

    # frosty center
    t.penup()
    t.goto(0, 0)
    t.dot(30, "#ffffff")
    t.dot(18, "#9bf6ff")
    t.dot(8, "#ffffff")

    screen.update()
    screen.mainloop()


if __name__ == "__main__":
    main()
