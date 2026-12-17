import sys
from pathlib import Path
import unittest
from unittest.mock import MagicMock

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from geometry import Point
from graphical_point import GraphicalPoint


class TestGraphicalPoint(unittest.TestCase):
    def test_inherits_from_point_and_sets_color(self):
        p1 = GraphicalPoint(10, 20)
        p2 = GraphicalPoint(-5, 15, color="red")

        self.assertIsInstance(p1, Point)
        self.assertEqual((p1.x, p1.y, p1.color), (10, 20, "black"))
        self.assertEqual((p2.x, p2.y, p2.color), (-5, 15, "red"))

    def test_draw_uses_shared_pen_and_restores_state(self):
        pen = MagicMock()
        pen.isdown.return_value = True
        pen.pencolor.return_value = "gray"
        pen.fillcolor.return_value = "gray"

        point = GraphicalPoint(30, 40, color="blue")
        point.draw(pen, size=10)

        pen.penup.assert_called_once()
        pen.goto.assert_called_once_with(30, 40)
        pen.pencolor.assert_any_call("blue")
        pen.fillcolor.assert_any_call("blue")
        pen.dot.assert_called_once_with(10)
        pen.pendown.assert_called_once()


if __name__ == "__main__":
    unittest.main()