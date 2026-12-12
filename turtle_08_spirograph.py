"""Neon Spirograph — hypotrochoid ribbons with glowing overdraw."""
import math
import turtle

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#05050a")
screen.title("Neon Spirograph")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)


def hue_rgb(h, s=1.0, v=1.0):
    h %= 360
    c = v * s
    x = c * (1 - abs((h / 60) % 2 - 1))
    m = v - c
    seg = int(h // 60) % 6
    r, g, b = [(c, x, m), (x, c, m), (m, c, x),
               (m, x, c), (x, m, c), (c, m, x)][seg]
    return (r + m, g + m, b + m)


def hypotrochoid(R, r, d, turns, steps, color_fn, width):
    t.penup()
    t.goto(
        (R - r) * math.cos(0) + d * math.cos(0),
        (R - r) * math.sin(0) - d * math.sin(0),
    )
    t.pendown()
    t.pensize(width)
    for i in range(steps + 1):
        th = 2 * math.pi * turns * i / steps
        x = (R - r) * math.cos(th) + d * math.cos((R - r) / r * th)
        y = (R - r) * math.sin(th) - d * math.sin((R - r) / r * th)
        t.pencolor(color_fn(i / steps))
        t.goto(x, y)


def main():
    # faint guide circles
    t.pencolor("#141428")
    t.pensize(1)
    for rad in (120, 240, 360, 420):
        t.penup()
        t.goto(0, -rad)
        t.pendown()
        t.circle(rad)

    # outer soft glow ring (overdraw with wide translucent-look lines)
    glow_sets = [
        {"R": 380, "r": 95, "d": 160, "turns": 19, "width": 9},
        {"R": 300, "r": 75, "d": 120, "turns": 15, "width": 7},
        {"R": 210, "r": 42, "d": 95, "turns": 14, "width": 5},
    ]

    for idx, cfg in enumerate(glow_sets):
        base_hue = 190 + idx * 70
        # halo pass
        hypotrochoid(
            cfg["R"], cfg["r"], cfg["d"], cfg["turns"], 2600,
            lambda f, h=base_hue: hue_rgb(h + f * 160, s=0.5, v=0.45),
            cfg["width"] + 6,
        )
        # core pass
        hypotrochoid(
            cfg["R"], cfg["r"], cfg["d"], cfg["turns"], 2600,
            lambda f, h=base_hue: hue_rgb(h + f * 160, s=1.0, v=1.0),
            cfg["width"],
        )

    # bright filament pass
    hypotrochoid(
        380, 95, 160, 19, 2600,
        lambda f: (1.0, 1.0, 1.0) if f % 0.1 < 0.01 else hue_rgb(300 + f * 120),
        1.4,
    )

    # sparkle nodes at cusps
    R, r, d = 380, 95, 160
    for i in range(95):
        th = 2 * math.pi * 19 * i / 95
        x = (R - r) * math.cos(th) + d * math.cos((R - r) / r * th)
        y = (R - r) * math.sin(th) - d * math.sin((R - r) / r * th)
        t.penup()
        t.goto(x, y)
        t.dot(3.2, hue_rgb(40 + i * 4))

    # center gem
    for rad, col in [(34, "#123"), (26, "#ff2e88"), (16, "#ffd27f"), (7, "#ffffff")]:
        t.penup()
        t.goto(0, -rad)
        t.pendown()
        t.setheading(0)
        t.pencolor(col)
        t.pensize(5)
        t.circle(rad)

    screen.update()
    screen.mainloop()


if __name__ == "__main__":
    main()
