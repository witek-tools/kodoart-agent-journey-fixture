# drift_overlap v1

The original Feature Plan is anchored at `agent-journey-base/v1` and targets
`src/kodo_fixture/domain/pricing.py::DEFAULT_LOYALTY_DISCOUNT_BASIS_POINTS`.

- The local expected change sets the value from 500 to 750 basis points.
- The advanced baseline independently sets the same value from 500 to 1000
  basis points.

The commits are siblings with the same parent. When the advanced baseline is
current, `kodo:work` must preserve the original Plan anchor and pause before
applying the local target edit.
