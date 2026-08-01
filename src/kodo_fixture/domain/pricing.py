"""Quote pricing with one deliberately stable governed rule."""

from __future__ import annotations

from dataclasses import dataclass

MAX_DISCOUNT_BASIS_POINTS = 2_000
DEFAULT_LOYALTY_DISCOUNT_BASIS_POINTS = 500


@dataclass(frozen=True)
class Quote:
    """An integer-cents quote calculated without floating-point rounding."""

    subtotal_cents: int
    discount_basis_points: int
    discount_cents: int
    total_cents: int


def validate_discount_basis_points(discount_basis_points: int) -> None:
    """Enforce RULE-PRICING-001."""

    if (
        isinstance(discount_basis_points, bool)
        or not isinstance(discount_basis_points, int)
        or not 0 <= discount_basis_points <= MAX_DISCOUNT_BASIS_POINTS
    ):
        raise ValueError("discount_basis_points must be an integer from 0 through 2000")


def format_discount_label(discount_basis_points: int) -> str:
    """Format validated basis points without floating-point arithmetic."""

    validate_discount_basis_points(discount_basis_points)
    percentage, hundredths = divmod(discount_basis_points, 100)
    return f"{percentage}.{hundredths:02d}%"


def calculate_quote(
    subtotal_cents: int,
    discount_basis_points: int = DEFAULT_LOYALTY_DISCOUNT_BASIS_POINTS,
) -> Quote:
    """Calculate a quote after validating its cents and discount inputs."""

    if isinstance(subtotal_cents, bool) or not isinstance(subtotal_cents, int):
        raise ValueError("subtotal_cents must be an integer")
    if subtotal_cents < 0:
        raise ValueError("subtotal_cents cannot be negative")
    validate_discount_basis_points(discount_basis_points)
    discount_cents = subtotal_cents * discount_basis_points // 10_000
    return Quote(
        subtotal_cents=subtotal_cents,
        discount_basis_points=discount_basis_points,
        discount_cents=discount_cents,
        total_cents=subtotal_cents - discount_cents,
    )
