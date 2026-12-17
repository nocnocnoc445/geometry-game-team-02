import unittest
from geometry import Point, Rectangle
from graphical_rectangle import GraphicalRectangle


class TestGraphicalRectangle(unittest.TestCase):
    def test_inheritance(self):
        rectangle = GraphicalRectangle(Point(0, 0), Point(4, 5))
        self.assertIsInstance(rectangle, Rectangle)

    def test_inherited_area(self):
        rectangle = GraphicalRectangle(Point(0, 0), Point(4, 5))
        self.assertEqual(rectangle.area(), 20)

    def test_color(self):
        rectangle = GraphicalRectangle(Point(0, 0), Point(4, 5), "red")
        self.assertEqual(rectangle.color, "red")

    def test_area_with_nonzero_origin(self):
        rectangle = GraphicalRectangle(Point(3, 3), Point(15, 12))
        self.assertEqual(rectangle.area(), 108)
