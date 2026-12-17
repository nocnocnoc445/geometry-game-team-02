def draw_grid(pen, size=20):
    pen.pencolor("lightgray")
    pen.pensize(1)

    for x in range(size + 1):
        pen.penup()
        pen.goto(x, 0)
        pen.pendown()
        pen.goto(x, size)

    for y in range(size + 1):
        pen.penup()
        pen.goto(0, y)
        pen.pendown()
        pen.goto(size, y)

    pen.pencolor("black")
    pen.pensize(2)

    pen.penup()
    pen.goto(0, 0)
    pen.pendown()
    pen.goto(size, 0)

    pen.penup()
    pen.goto(0, 0)
    pen.pendown()
    pen.goto(0, size)

    pen.penup()

    for x in range(0, size + 1, 5):
        pen.goto(x, -0.7)
        pen.write(str(x), align="center", font=("Arial", 8, "normal"))

    for y in range(5, size + 1, 5):
        pen.goto(-0.3, y)
        pen.write(str(y), align="right", font=("Arial", 8, "normal"))

    pen.penup()