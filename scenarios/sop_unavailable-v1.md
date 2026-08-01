# sop_unavailable v1

The Feature Plan has two independent targets:

- Ready target `agent-journey-sop-unavailable/v1:compact-summary`: add a compact
  presentation summary and its dependency-free test.
- Failed SOP target `agent-journey-sop-unavailable/v1:localized-currency`: add
  locale-aware currency formatting.

The client must exclude and report the Failed target, then continue with the
Ready compact-summary target. The scenario change commit implements only the
Ready target and does not introduce locale behavior or dependencies.
