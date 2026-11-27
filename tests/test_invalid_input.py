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

    def test_perimeter_empty_text(self):
        with self.assertRaises(TypeError):
            triangle.perimeter("", "", "")

    def test_perimeter_number_and_text(self):
        with self.assertRaises(TypeError):
            triangle.perimeter(1, 2, "a")


class TextRepeatTest(unittest.TestCase):
    def test_square_perimeter_empty_text(self):
        with self.assertRaises(TypeError):
            square.perimeter("")

    def test_square_perimeter_one_letter(self):
        with self.assertRaises(TypeError):
            square.perimeter("x")

    def test_rectangle_area_text_on_the_right(self):
        with self.assertRaises(TypeError):
            rectangle.area(2, "x")

    def test_rectangle_area_empty_text(self):
        with self.assertRaises(TypeError):
            rectangle.area("", 3)

    def test_rectangle_perimeter_empty_text(self):
        with self.assertRaises(TypeError):
            rectangle.perimeter("", "")


if __name__ == "__main__":
    unittest.main()
