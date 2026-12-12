"""Spiral Galaxy — logarithmic spiral arms dotted with stars."""
import math
import random
import turtle

random.seed(7)

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#05060f")
screen.title("Spiral Galaxy")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

COLORS = ["#ffd27f", "#ff9e5e", "#ff5e7a", "#c77dff", "#7aa2ff", "#9bf6ff"]


def draw_star(x, y, size, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    t.setheading(random.uniform(0, 360))
    for _ in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()


def spiral_arm(offset_deg, arm_color):
    t.penup()
    t.goto(0, 0)
    t.pendown()
    t.pensize(2)
    t.pencolor(arm_color)
    for i in range(420):
        angle = math.radians(offset_deg + i * 4)
        r = 14 * math.exp(0.00784 * i)  # logarithmic spiral: arms double per turn
        x = r * math.cos(angle)
        y = r * math.sin(angle)
        t.goto(x, y)
        if i % 9 == 0 and r > 20:
            # scatter a star near the arm
            sx = x + random.uniform(-9, 9)
            sy = y + random.uniform(-9, 9)
            size = random.uniform(3, 8)
            col = random.choice(COLORS)
            draw_star(sx, sy, size, col)
            t.penup()
            t.goto(x, y)
            t.pendown()
            t.pencolor(arm_color)


def glowing_core():
    for r in range(46, 2, -2):
        t.penup()
        t.goto(0, -r)
        t.pendown()
        t.setheading(0)
        t.pencolor(1.0, 0.95 - r / 120, 0.6 - r / 100)
        t.pensize(4)
        t.circle(r)


def background_stars():
    t.pensize(1)
    for _ in range(220):
        x = random.uniform(-430, 430)
        y = random.uniform(-430, 430)
        if math.hypot(x, y) < 70:
            continue
        b = random.uniform(0.35, 1.0)
        t.pencolor(b, b, min(1.0, b + 0.25))
        t.penup()
        t.goto(x, y)
        t.pendown()
        t.dot(random.uniform(1.5, 3.5))


def main():
    background_stars()
    for k in range(3):
        spiral_arm(k * 120, COLORS[(k + 1) % len(COLORS)])
    glowing_core()
    screen.update()
    screen.mainloop()


if __name__ == "__main__":
    main()
