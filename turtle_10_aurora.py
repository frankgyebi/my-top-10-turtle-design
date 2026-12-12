"""Aurora Borealis — flowing northern-lights ribbons over a lake."""
import math
import random
import turtle

random.seed(11)

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#04070f")
screen.title("Aurora Borealis")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def ribbon(base_y, amp, hue_cols, thickness, wobble, phase):
    """Draw a flowing aurora ribbon as stacked soft strokes."""
    hue_cols = [hex_to_rgb(c) for c in hue_cols]
    steps = 120
    pts = []
    for i in range(steps + 1):
        f = i / steps
        x = -450 + 900 * f
        y = base_y + amp * math.sin(f * 6.28 * 1.6 + phase) + wobble * math.sin(f * 20 + phase * 2)
        pts.append((x, y))

    # vertical light curtain: drop rays under the ribbon
    for i in range(0, steps, 3):
        x, y = pts[i]
        col = hue_cols[i % len(hue_cols)]
        drop = 60 + 90 * abs(math.sin(i * 0.35 + phase))
        t.penup()
        t.goto(x, y)
        t.pendown()
        t.setheading(270)
        t.pencolor(col)
        t.pensize(thickness * 0.6)
        t.forward(drop)

    # the ribbon itself, overdrawn for glow
    for pass_idx, (sz, alpha_col) in enumerate([
        (thickness * 3.2, lambda c: tuple(v * 0.35 for v in c)),
        (thickness * 1.6, lambda c: tuple(min(1, v * 0.7) for v in c)),
        (thickness * 0.7, lambda c: c),
    ]):
        t.penup()
        t.goto(pts[0])
        t.pendown()
        t.pensize(sz)
        for i, (x, y) in enumerate(pts):
            col = hue_cols[i % len(hue_cols)]
            t.pencolor(alpha_col(col))
            t.goto(x, y)


def mountains():
    t.penup()
    t.goto(-460, -200)
    t.pendown()
    t.fillcolor("#070b16")
    t.pencolor("#070b16")
    t.begin_fill()
    x = -460
    t.goto(x, -200)
    while x < 460:
        peak_h = random.uniform(40, 170)
        x += random.uniform(70, 150)
        t.goto(x, -200 + peak_h)
        x += random.uniform(70, 150)
        t.goto(x, -200 + random.uniform(0, 40))
    t.goto(460, -200)
    t.goto(460, -460)
    t.goto(-460, -460)
    t.end_fill()


def lake():
    # still water with reflection streaks
    t.penup()
    t.goto(-460, -200)
    t.pendown()
    t.fillcolor("#050a14")
    t.pencolor("#050a14")
    t.begin_fill()
    t.goto(460, -200)
    t.goto(460, -460)
    t.goto(-460, -460)
    t.end_fill()

    reflections = ["#1f7a5c", "#2ea8a0", "#6be3c8", "#7aa2ff", "#c77dff"]
    for _ in range(240):
        x = random.uniform(-440, 440)
        y = random.uniform(-440, -215)
        w = random.uniform(8, 60)
        col = hex_to_rgb(random.choice(reflections))
        col = tuple(c * random.uniform(0.15, 0.5) for c in col)
        t.penup()
        t.goto(x, y)
        t.pendown()
        t.pencolor(col)
        t.pensize(random.uniform(1, 3))
        t.setheading(random.uniform(-4, 4))
        t.forward(w)


def main():
    # starfield
    for _ in range(260):
        x = random.uniform(-445, 445)
        y = random.uniform(-190, 445)
        b = random.uniform(0.25, 1.0)
        t.penup()
        t.goto(x, y)
        t.dot(random.uniform(1, 3), (b, b, min(1.0, b + 0.3)))

    # moon
    t.penup()
    t.goto(320, 330)
    t.pendown()
    t.pencolor("#f7f3d8")
    t.pensize(4)
    t.fillcolor("#f7f3d8")
    t.begin_fill()
    t.circle(52)
    t.end_fill()
    t.pencolor("#04070f")
    t.fillcolor("#04070f")
    t.penup()
    t.goto(348, 348)
    t.pendown()
    t.begin_fill()
    t.circle(48)
    t.end_fill()

    # aurora ribbons (back to front)
    ribbon(300, 55, ["#2ee8a5", "#57f0c0", "#8ff7dd"], 10, 14, 0.4)
    ribbon(240, 70, ["#37d6c0", "#6be3c8", "#9bf6ff"], 12, 20, 2.1)
    ribbon(180, 60, ["#4f8cff", "#7aa2ff", "#b388ff"], 9, 16, 4.0)
    ribbon(130, 45, ["#8a5cff", "#c77dff", "#ffb3d9"], 7, 12, 5.4)

    mountains()
    lake()

    # silhouetted pines
    def pine(x, h, s):
        t.penup()
        t.goto(x, -200)
        t.pendown()
        t.fillcolor("#03060c")
        t.pencolor("#03060c")
        t.begin_fill()
        t.goto(x - 14 * s, -200)
        for i in range(4):
            t.goto(x - (14 - i * 3) * s, -200 - h * (0.25 + i * 0.25))
            t.goto(x, -200 - h * (0.45 + i * 0.25) + 8)
            t.goto(x + (14 - i * 3) * s, -200 - h * (0.25 + i * 0.25))
            t.goto(x + 14 * s, -200)
        t.goto(x, -200 - h)
        t.end_fill()

    for x, h, s in [(-380, 90, 1.3), (-330, 70, 1.0), (-420, 60, 0.9),
                    (390, 95, 1.35), (340, 65, 1.0), (430, 55, 0.85),
                    (-250, 55, 0.8), (270, 50, 0.75)]:
        pine(x, h, s)

    screen.update()
    screen.mainloop()


if __name__ == "__main__":
    main()
