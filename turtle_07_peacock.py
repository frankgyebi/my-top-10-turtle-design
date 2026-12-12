"""Peacock Feather — iridescent eye-feathers fanned in a semicircle."""
import math
import turtle

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#07140f")
screen.title("Peacock Feather")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)


def eye(cx, cy, angle, scale):
    """Draw one peacock 'eye' at cx,cy oriented along angle."""
    t.penup()
    t.goto(cx, cy)
    t.setheading(angle)
    t.pendown()

    def blob(radius, col, stretch=1.0, fwd=0):
        t.penup()
        t.goto(cx, cy)
        t.setheading(angle)
        t.forward(fwd)
        t.pendown()
        t.fillcolor(col)
        t.pencolor(col)
        t.begin_fill()
        for a in range(0, 361, 12):
            rr = radius * stretch * (1 + 0.06 * math.sin(math.radians(a * 3)))
            x = rr * math.cos(math.radians(a))
            y = rr * math.sin(math.radians(a))
            # rotate local point by angle
            rad = math.radians(angle)
            px = cx + (x * math.cos(rad) - y * math.sin(rad)) + (
                fwd * math.cos(rad) if False else 0
            )
            py = cy + (x * math.sin(rad) + y * math.cos(rad))
            if a == 0:
                t.goto(px, py)
            else:
                t.goto(px, py)
        t.end_fill()

    # layered eye: gold ring -> teal -> deep blue -> black heart
    blob(30 * scale, "#0b3d2e", stretch=1.35)
    blob(26 * scale, "#d9a441", stretch=1.3)
    blob(20 * scale, "#1f7a5c", stretch=1.25)
    blob(13 * scale, "#134e8f", stretch=1.2)
    blob(7 * scale, "#06121f", stretch=1.15)
    t.penup()
    t.goto(cx, cy)
    t.dot(4 * scale, "#9bf6ff")


def feather(angle_deg, length, scale, hue_shift):
    rad = math.radians(angle_deg)
    tipx = length * math.cos(rad)
    tipy = length * math.sin(rad)

    # barb shaft
    t.penup()
    t.goto(0, -60)
    t.pendown()
    t.setheading(angle_deg)
    t.pencolor("#1e6f4f")
    t.pensize(3 * scale)
    t.goto(tipx, tipy - 60)

    # soft glow halo behind the eye
    t.penup()
    t.goto(tipx, tipy - 60)
    t.pendown()
    t.pencolor("#0e2f26")
    t.pensize(18 * scale)
    t.setheading(angle_deg)
    t.forward(0.1)

    # barbs: little strokes along shaft
    t.pensize(1.4 * scale)
    for i in range(24, 0, -1):
        f = i / 24
        bx = f * length * math.cos(rad)
        by = f * length * math.sin(rad) - 60
        bl = (26 * scale) * (0.35 + f)
        # left barb
        t.penup()
        t.goto(bx, by)
        t.pendown()
        t.setheading(angle_deg + 58)
        t.pencolor("#159b6b" if i % 2 else "#3ad6a0")
        t.forward(bl * 0.8)
        # right barb
        t.penup()
        t.goto(bx, by)
        t.pendown()
        t.setheading(angle_deg - 58)
        t.forward(bl * 0.8)

    eye(tipx, tipy - 60, angle_deg, scale * (0.85 + 0.3 * (1 - abs(hue_shift))))


def main():
    # dark vignette backdrop
    for r in range(430, 60, -30):
        t.penup()
        t.goto(0, -r)
        t.pendown()
        t.pencolor((0.02 + r / 4000, 0.09 + r / 3000, 0.07 + r / 3500))
    t.pensize(1)

    # fan of feathers: 15 across a 170-degree arc
    count = 15
    for i in range(count):
        f = i / (count - 1)
        ang = 10 + f * 160          # from 10° to 170°
        length = 300 + 120 * math.sin(math.pi * f)  # longest in middle
        scale = 0.75 + 0.45 * math.sin(math.pi * f)
        feather(ang, length, scale, abs(f - 0.5) * 2)

    # central body plume
    t.penup()
    t.goto(0, -60)
    t.pendown()
    t.setheading(90)
    t.pencolor("#0f5c40")
    t.pensize(10)
    t.forward(150)
    eye(0, 90, 90, 1.5)

    # ground flourish
    t.penup()
    t.goto(-260, -75)
    t.pendown()
    t.pencolor("#d9a441")
    t.pensize(4)
    t.setheading(0)
    t.forward(520)
    for x in range(-240, 241, 40):
        t.penup()
        t.goto(x, -75)
        t.pendown()
        t.dot(7, "#d9a441")

    # reflective pool below the perch
    for row in range(20):
        y = -95 - row * 17
        fade = 1 - row / 20
        col = (0.03 + 0.05 * fade, 0.10 + 0.22 * fade, 0.09 + 0.18 * fade)
        t.penup()
        t.goto(-430, y)
        t.pendown()
        t.pencolor(col)
        t.pensize(1.5 + 2.5 * fade)
        for xseg in range(-430, 446, 30):
            t.goto(xseg, y + 4 * math.sin((xseg + row * 47) / 58))

    # soft reflection streaks of the fan's gold line
    for i in range(-7, 8):
        x = i * 34
        h = 130 * math.cos(i / 8 * math.pi / 2)
        t.penup()
        t.goto(x, -100)
        t.pendown()
        t.setheading(270)
        t.pencolor((0.55 * (1 - abs(i) / 9), 0.42 * (1 - abs(i) / 9), 0.16))
        t.pensize(7)
        t.forward(h * 0.65)

    # fallen feather eyes floating in the pool
    for ex, ey, ang, s in [(-250, -255, 12, 0.55),
                           (215, -330, -8, 0.45),
                           (70, -205, 4, 0.38),
                           (-90, -375, -14, 0.4)]:
        eye(ex, ey, ang, s)

    screen.update()
    screen.mainloop()


if __name__ == "__main__":
    main()
