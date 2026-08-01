# golden_path v1

Implement a cross-layer discount-rate label:

1. Domain: add a deterministic label derived from integer basis points.
2. Service: expose it as `discountLabel`.
3. Presentation: render `Discount rate: <label>` between discount and total.
4. Tests and architecture documentation: describe and validate the new field.

The initial Ready SOP target identity is
`agent-journey-golden-path/v1:discount-label`. The complete change must preserve
`RULE-PRICING-001` and pass the Python and TypeScript test commands.
