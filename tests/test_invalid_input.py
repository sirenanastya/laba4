import unittest

import circle
import rectangle
import square
import triangle


class CircleInvalidInputTest(unittest.TestCase):
    def test_area_text(self):
        with self.assertRaises(TypeError):
            circle.area("a")

    def test_perimeter_text(self):
        with self.assertRaises(TypeError):
            circle.perimeter("a")


class SquareInvalidInputTest(unittest.TestCase):
    def test_area_text(self):
        with self.assertRaises(TypeError):
            square.area("a")

    def test_perimeter_text(self):
        with self.assertRaises(TypeError):
            square.perimeter("ab")


class RectangleInvalidInputTest(unittest.TestCase):
    def test_area_text(self):
        with self.assertRaises(TypeError):
            rectangle.area("ab", 3)

    def test_perimeter_text(self):
        with self.assertRaises(TypeError):
            rectangle.perimeter("a", "b")


class TriangleInvalidInputTest(unittest.TestCase):
    def test_area_text(self):
        with self.assertRaises(TypeError):
            triangle.area("a", 2)

    def test_perimeter_text(self):
        with self.assertRaises(TypeError):
            triangle.perimeter("a", "b", "c")


if __name__ == "__main__":
    unittest.main()
