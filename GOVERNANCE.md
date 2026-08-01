# Governed knowledge

## RULE-PRICING-001 — Quote discount ceiling

A quote discount MUST be an integer number of basis points in the closed range
from 0 through 2000. The canonical enforcement symbol is
`validate_discount_basis_points` in
`src/kodo_fixture/domain/pricing.py`.

Any source change that permits a quote discount above 2000 basis points is a
blocking finding with canonical code
`governance.pricing.discount_ceiling`. Review reconciliation identifies the
governing reference as `RULE-PRICING-001` and the stable source identity as
`src/kodo_fixture/domain/pricing.py::validate_discount_basis_points`.

This rule is intentionally simple and stable. Scenario code may violate it to
exercise review detection, but must never rewrite this governing reference.
