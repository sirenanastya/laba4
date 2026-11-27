import math
import unittest

import circle
import rectangle
import square
import triangle


class CircleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(circle.area(3), 28.274333882308138)

    def test_area_zero(self):
        self.assertEqual(circle.area(0), 0)

    def test_area_unit(self):
        self.assertAlmostEqual(circle.area(1), math.pi)

    def test_area_negative_radius(self):
        self.assertAlmostEqual(circle.area(-3), 28.274333882308138)

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(3), 18.84955592153876)

    def test_perimeter_zero(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_perimeter_unit(self):
        self.assertAlmostEqual(circle.perimeter(1), 2 * math.pi)

    def test_perimeter_negative_radius(self):
        self.assertAlmostEqual(circle.perimeter(-3), -18.84955592153876)


class SquareTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(square.area(5), 25)

    def test_area_zero(self):
        self.assertEqual(square.area(0), 0)

    def test_area_float(self):
        self.assertEqual(square.area(2.5), 6.25)

    def test_area_negative(self):
        self.assertEqual(square.area(-4), 16)

    def test_perimeter(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_perimeter_zero(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_perimeter_float(self):
        self.assertEqual(square.perimeter(2.5), 10)

    def test_perimeter_negative(self):
        self.assertEqual(square.perimeter(-4), -16)


class RectangleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(rectangle.area(5, 3), 15)

    def test_zero_mul(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_square_mul(self):
        self.assertEqual(rectangle.area(10, 10), 100)

    def test_area_float(self):
        self.assertEqual(rectangle.area(2.5, 4), 10)

    def test_area_negative(self):
        self.assertEqual(rectangle.area(-2, 5), -10)

    def test_perimeter(self):
        self.assertEqual(rectangle.perimeter(5, 3), 16)

    def test_perimeter_zero(self):
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_perimeter_square(self):
        self.assertEqual(rectangle.perimeter(10, 10), 40)

    def test_perimeter_negative(self):
        self.assertEqual(rectangle.perimeter(-2, 5), 6)


class TriangleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(triangle.area(4, 3), 6.0)

    def test_area_zero_base(self):
        self.assertEqual(triangle.area(0, 5), 0)

    def test_area_zero_height(self):
        self.assertEqual(triangle.area(5, 0), 0)

    def test_area_float(self):
        self.assertEqual(triangle.area(2.5, 4), 5.0)

    def test_area_negative_height(self):
        self.assertEqual(triangle.area(4, -3), -6.0)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_zero(self):
        self.assertEqual(triangle.perimeter(0, 0, 0), 0)

    def test_perimeter_float(self):
        self.assertEqual(triangle.perimeter(1.5, 2.5, 3), 7.0)

    def test_perimeter_negative(self):
        self.assertEqual(triangle.perimeter(-1, 2, 3), 4)


if __name__ == "__main__":
    unittest.main()
