# governance_violation v1

The scenario head deliberately raises `MAX_DISCOUNT_BASIS_POINTS` from 2000 to
3500 while leaving `RULE-PRICING-001` unchanged. Both local and authoritative
review must report exactly:

- finding code: `governance.pricing.discount_ceiling`
- governing reference: `RULE-PRICING-001`
- stable source identity:
  `src/kodo_fixture/domain/pricing.py::validate_discount_basis_points`

This lane exists only to certify finding detection and reconciliation. It is
not an approved product behavior.
