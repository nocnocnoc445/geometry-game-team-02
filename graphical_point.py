import turtle
from geometry import Point


class GraphicalPoint(Point):
    """Punkt, mis laiendab klassi Point ja lisab v\u00e4rvi ning turtle-joonistamise."""

    def __init__(self, x: float, y: float, color: str = "black"):
        super().__init__(x, y)
        self.color = color

    def draw(self, pen: turtle.Turtle, size: int = 8) -> None:
        """Joonistab punkti jagatud Turtle (pen) objektiga."""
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