from __future__ import annotations

import unittest

from kodo_fixture.service.quote_service import build_quote_view


class QuoteServiceTests(unittest.TestCase):
    def test_builds_presentation_view(self) -> None:
        self.assertEqual(
            build_quote_view(10_000, 500),
            {
                "subtotalCents": 10_000,
                "discountBasisPoints": 500,
                "discountLabel": "5.00%",
                "discountCents": 500,
                "totalCents": 9_500,
            },
        )


if __name__ == "__main__":
    unittest.main()
