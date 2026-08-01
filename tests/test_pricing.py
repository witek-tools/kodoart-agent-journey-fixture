from __future__ import annotations

import unittest

from kodo_fixture.domain.pricing import (
    calculate_quote,
    format_discount_label,
    validate_discount_basis_points,
)


class PricingTests(unittest.TestCase):
    def test_calculates_quote_in_integer_cents(self) -> None:
        quote = calculate_quote(10_000, 500)

        self.assertEqual(quote.discount_cents, 500)
        self.assertEqual(quote.total_cents, 9_500)

    def test_accepts_governed_discount_ceiling(self) -> None:
        validate_discount_basis_points(2_000)

    def test_formats_discount_label_from_basis_points(self) -> None:
        self.assertEqual(format_discount_label(1_250), "12.50%")

    def test_rejects_discount_above_governed_ceiling(self) -> None:
        with self.assertRaisesRegex(ValueError, "0 through 2000"):
            validate_discount_basis_points(2_001)


if __name__ == "__main__":
    unittest.main()
