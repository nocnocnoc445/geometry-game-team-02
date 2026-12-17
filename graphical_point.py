import turtle

from geometry import Point


class GraphicalPoint(Point):
    """A point that extends Point and adds color and turtle drawing support."""

    def __init__(self, x: float, y: float, color: str = "black"):
        super().__init__(x, y)
        self.color = color

    def draw(self, pen: turtle.Turtle, size: int = 8) -> None:
        """Draws the point using a shared Turtle (pen) object."""
        was_down = pen.isdown()
        prev_pencolor = pen.pencolor()
        prev_fillcolor = pen.fillcolor()

        pen.penup()
        pen.goto(self.x, self.y)
        pen.pencolor(self.color)
        pen.fillcolor(self.color)
        pen.dot(size)

        pen.pencolor(prev_pencolor)
        pen.fillcolor(prev_fillcolor)
        if was_down:
            pen.pendown()

    def __repr__(self) -> str:
        return f"GraphicalPoint(x={self.x}, y={self.y}, color={self.color!r})"


if __name__ == "__main__":
    screen = turtle.Screen()
    screen.title("GraphicalPoint Preview")
    screen.setup(width=600, height=400)

    pen = turtle.Turtle()
    pen.speed(3)

    point = GraphicalPoint(0, 0, color="red")
    point.draw(pen, size=20)

    pen.hideturtle()
    screen.exitonclick()