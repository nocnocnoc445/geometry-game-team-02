import turtle

from geometry import Point
from graphical_point import GraphicalPoint


def main() -> None:
    screen = turtle.Screen()
    screen.title("GraphicalPoint")
    screen.setup(width=600, height=400)

    pen = turtle.Turtle()
    pen.speed(3)

    p = Point(0, 0)
    gp = GraphicalPoint(p.x, p.y, color="red")
    gp.draw(pen, size=20)

    pen.hideturtle()
    screen.exitonclick()


if __name__ == "__main__":
    main()