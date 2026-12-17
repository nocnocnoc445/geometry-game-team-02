from geometry import Rectangle


class GraphicalRectangle(Rectangle):
    def __init__(self, lowleft_point, upright_point, color="blue"):
        super().__init__(lowleft_point, upright_point)
        self.color = color

    def draw(self, pen):
        x1 = self.lowleft.x
        y1 = self.lowleft.y
        x2 = self.upright.x
        y2 = self.upright.y

        pen.pencolor(self.color)
        pen.pensize(3)

        pen.penup()
        pen.goto(x1, y1)
        pen.pendown()
        pen.goto(x2, y1)
        pen.goto(x2, y2)
        pen.goto(x1, y2)
        pen.goto(x1, y1)
        pen.penup()
