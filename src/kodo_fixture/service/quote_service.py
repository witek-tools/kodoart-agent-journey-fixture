"""Transport-neutral quote service."""

from __future__ import annotations

from kodo_fixture.domain.pricing import calculate_quote, format_discount_label


def build_quote_view(subtotal_cents: int, discount_basis_points: int) -> dict[str, int | str]:
    """Return the exact numeric fields consumed by the presentation layer."""

    quote = calculate_quote(subtotal_cents, discount_basis_points)
    return {
        "subtotalCents": quote.subtotal_cents,
        "discountBasisPoints": quote.discount_basis_points,
        "discountLabel": format_discount_label(quote.discount_basis_points),
        "discountCents": quote.discount_cents,
        "totalCents": quote.total_cents,
    }
