import turtle


class RectangleGameUI:
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.title("Geometry Game")
        self.screen.setup(width=800, height=800)
        self.screen.setworldcoordinates(-1, -1, 21, 21)

        self.pen = turtle.Turtle()
        self.pen.hideturtle()
        self.pen.speed(0)
        self.pen.penup()

    def run(self):
        self.screen.mainloop()