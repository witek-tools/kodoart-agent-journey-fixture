# Agent Journey scenarios

All v1 lanes start at the commit tagged `agent-journey-base/v1`.

- `golden_path`: implement the exact cross-layer discount-rate label described
  in `golden_path-v1.md`; the expected commit has no blocking finding.
- `governance_violation`: review the deliberate discount-ceiling violation in
  `governance_violation-v1.md` and reconcile its canonical finding.
- `drift_overlap`: compare the sibling local and advanced-baseline changes in
  `drift_overlap-v1.md`; preserve the original anchor and pause before editing.
- `sop_unavailable`: exclude the unavailable SOP target and independently
  implement the ready compact-summary target in `sop_unavailable-v1.md`.

The scenario definition files are part of the immutable baseline. Expected
commit identities are supplied separately by the certification authority so a
client adapter receives executable inputs without the expected observations.
