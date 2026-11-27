import math
import unittest

import circle
import rectangle
import square
import triangle


class SmokeTest(unittest.TestCase):
    def test_circle_area_returns_float(self):
        self.assertIsInstance(circle.area(1), float)

    def test_circle_perimeter_returns_float(self):
        self.assertIsInstance(circle.perimeter(1), float)

    def test_square_area_returns_number(self):
        self.assertIsInstance(square.area(2), int)

    def test_square_perimeter_returns_number(self):
        self.assertIsInstance(square.perimeter(2), int)

    def test_rectangle_area_returns_number(self):
        self.assertIsInstance(rectangle.area(2, 3), int)

    def test_rectangle_perimeter_returns_number(self):
        self.assertIsInstance(rectangle.perimeter(2, 3), int)

    def test_triangle_area_returns_float(self):
        self.assertIsInstance(triangle.area(2, 3), float)

    def test_triangle_perimeter_returns_number(self):
        self.assertIsInstance(triangle.perimeter(2, 3, 4), int)


class RegressionTest(unittest.TestCase):
    def test_circle_area_example(self):
        self.assertAlmostEqual(circle.area(3), 28.274333882308138)

    def test_circle_perimeter_example(self):
        self.assertAlmostEqual(circle.perimeter(3), 18.84955592153876)

    def test_square_area_example(self):
        self.assertEqual(square.area(5), 25)

    def test_square_perimeter_example(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_rectangle_area_example(self):
        self.assertEqual(rectangle.area(5, 3), 15)

    def test_rectangle_perimeter_example(self):
        self.assertEqual(rectangle.perimeter(5, 3), 16)

    def test_triangle_area_example(self):
        self.assertEqual(triangle.area(4, 3), 6.0)

    def test_triangle_perimeter_example(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)


class BoundaryTest(unittest.TestCase):
    def test_circle_area_zero(self):
        self.assertEqual(circle.area(0), 0)

    def test_circle_perimeter_zero(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_circle_area_half(self):
        self.assertAlmostEqual(circle.area(0.5), 0.7853981633974483)

    def test_circle_perimeter_half(self):
        self.assertAlmostEqual(circle.perimeter(0.5), math.pi)

    def test_circle_area_large_keeps_pi_ratio(self):
        radius = 1_000_000
        self.assertAlmostEqual(circle.area(radius) / radius / radius, math.pi)

    def test_circle_perimeter_large_keeps_two_pi_ratio(self):
        radius = 1_000_000
        self.assertAlmostEqual(circle.perimeter(radius) / radius, 2 * math.pi)

    def test_square_zero(self):
        self.assertEqual(square.area(0), 0)
        self.assertEqual(square.perimeter(0), 0)

    def test_square_unit(self):
        self.assertEqual(square.area(1), 1)
        self.assertEqual(square.perimeter(1), 4)

    def test_square_large(self):
        self.assertEqual(square.area(1_000_000), 1_000_000 ** 2)
        self.assertEqual(square.perimeter(1_000_000), 4_000_000)

    def test_rectangle_zero_width(self):
        self.assertEqual(rectangle.area(0, 7), 0)
        self.assertEqual(rectangle.perimeter(0, 7), 14)

    def test_rectangle_zero_height(self):
        self.assertEqual(rectangle.area(7, 0), 0)
        self.assertEqual(rectangle.perimeter(7, 0), 14)

    def test_rectangle_both_zero(self):
        self.assertEqual(rectangle.area(0, 0), 0)
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_triangle_zero_base(self):
        self.assertEqual(triangle.area(0, 9), 0)

    def test_triangle_zero_height(self):
        self.assertEqual(triangle.area(9, 0), 0)

    def test_triangle_all_sides_zero(self):
        self.assertEqual(triangle.perimeter(0, 0, 0), 0)

    def test_triangle_one_side_zero(self):
        self.assertEqual(triangle.perimeter(0, 4, 5), 9)


class EquivalenceTest(unittest.TestCase):
    def test_square_int_matches_float(self):
        self.assertEqual(square.area(4), square.area(4.0))
        self.assertEqual(square.perimeter(4), square.perimeter(4.0))

    def test_rectangle_int_matches_float(self):
        self.assertEqual(rectangle.area(2, 8), rectangle.area(2.0, 8.0))

    def test_negative_radius_area_matches_positive(self):
        self.assertAlmostEqual(circle.area(-5), circle.area(5))

    def test_negative_radius_perimeter_changes_sign(self):
        self.assertAlmostEqual(circle.perimeter(-5), -circle.perimeter(5))

    def test_negative_square_side_squares_away(self):
        self.assertEqual(square.area(-6), 36)
        self.assertEqual(square.perimeter(-6), -24)

    def test_rectangle_both_sides_negative(self):
        self.assertEqual(rectangle.area(-4, -5), 20)
        self.assertEqual(rectangle.perimeter(-1, -1), -4)

    def test_rectangle_one_side_negative(self):
        self.assertEqual(rectangle.area(-4, 5), -20)
        self.assertEqual(rectangle.area(4, -5), -20)
        self.assertEqual(rectangle.perimeter(-3, 10), 14)

    def test_triangle_negative_height(self):
        self.assertEqual(triangle.area(8, -2), -8.0)

    def test_triangle_negative_base(self):
        self.assertEqual(triangle.area(-8, 2), -8.0)

    def test_triangle_negative_sides(self):
        self.assertEqual(triangle.perimeter(-1, -2, -3), -6)

    def test_inexact_decimal_product(self):
        self.assertAlmostEqual(rectangle.area(0.1, 0.2), 0.02)
        self.assertAlmostEqual(triangle.area(0.1, 0.2), 0.01)
        self.assertAlmostEqual(square.area(0.1), 0.01)


class RelationTest(unittest.TestCase):
    def test_circle_area_equals_half_perimeter_times_radius(self):
        radius = 6
        self.assertAlmostEqual(
            circle.area(radius),
            circle.perimeter(radius) * radius / 2,
        )

    def test_doubling_radius_quadruples_area(self):
        self.assertAlmostEqual(circle.area(4), circle.area(2) * 4)

    def test_doubling_radius_doubles_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(4), circle.perimeter(2) * 2)

    def test_doubling_square_side_quadruples_area(self):
        self.assertEqual(square.area(6), square.area(3) * 4)

    def test_doubling_square_side_doubles_perimeter(self):
        self.assertEqual(square.perimeter(6), square.perimeter(3) * 2)

    def test_square_matches_rectangle_with_equal_sides(self):
        side = 9
        self.assertEqual(square.area(side), rectangle.area(side, side))
        self.assertEqual(square.perimeter(side), rectangle.perimeter(side, side))

    def test_rectangle_area_order_does_not_matter(self):
        self.assertEqual(rectangle.area(2, 7), rectangle.area(7, 2))

    def test_rectangle_perimeter_order_does_not_matter(self):
        self.assertEqual(rectangle.perimeter(2, 7), rectangle.perimeter(7, 2))

    def test_triangle_perimeter_order_does_not_matter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), triangle.perimeter(5, 3, 4))
        self.assertEqual(triangle.perimeter(3, 4, 5), triangle.perimeter(4, 5, 3))

    def test_triangle_area_scales_with_base(self):
        self.assertEqual(triangle.area(6, 5), triangle.area(3, 5) * 2)

    def test_triangle_area_scales_with_height(self):
        self.assertEqual(triangle.area(6, 4), triangle.area(6, 2) * 2)

    def test_bool_is_accepted_as_integer(self):
        self.assertAlmostEqual(circle.area(True), math.pi)
        self.assertEqual(circle.perimeter(False), 0)
        self.assertEqual(square.area(True), 1)
        self.assertEqual(square.perimeter(True), 4)
        self.assertEqual(rectangle.area(True, False), 0)
        self.assertEqual(rectangle.perimeter(True, True), 4)
        self.assertEqual(triangle.area(True, True), 0.5)
        self.assertEqual(triangle.perimeter(True, True, True), 3)


class ArgumentTest(unittest.TestCase):
    def test_circle_missing_argument(self):
        with self.assertRaises(TypeError):
            circle.area()
        with self.assertRaises(TypeError):
            circle.perimeter()

    def test_circle_extra_argument(self):
        with self.assertRaises(TypeError):
            circle.area(1, 2)
        with self.assertRaises(TypeError):
            circle.perimeter(1, 2)

    def test_circle_none(self):
        with self.assertRaises(TypeError):
            circle.area(None)
        with self.assertRaises(TypeError):
            circle.perimeter(None)

    def test_circle_list(self):
        with self.assertRaises(TypeError):
            circle.area([1])

    def test_square_wrong_arity(self):
        with self.assertRaises(TypeError):
            square.area()
        with self.assertRaises(TypeError):
            square.perimeter(1, 2)

    def test_square_none(self):
        with self.assertRaises(TypeError):
            square.area(None)
        with self.assertRaises(TypeError):
            square.perimeter(None)

    def test_rectangle_wrong_arity(self):
        with self.assertRaises(TypeError):
            rectangle.area(1)
        with self.assertRaises(TypeError):
            rectangle.perimeter()
        with self.assertRaises(TypeError):
            rectangle.area(1, 2, 3)

    def test_rectangle_none(self):
        with self.assertRaises(TypeError):
            rectangle.area(None, 2)
        with self.assertRaises(TypeError):
            rectangle.perimeter(2, None)

    def test_triangle_wrong_arity(self):
        with self.assertRaises(TypeError):
            triangle.area(1)
        with self.assertRaises(TypeError):
            triangle.perimeter(1, 2)
        with self.assertRaises(TypeError):
            triangle.perimeter(1, 2, 3, 4)

    def test_triangle_none(self):
        with self.assertRaises(TypeError):
            triangle.area(None, 2)
        with self.assertRaises(TypeError):
            triangle.perimeter(1, None, 3)


if __name__ == "__main__":
    unittest.main()
