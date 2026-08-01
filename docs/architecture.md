# Fixture architecture

The fixture has three explicit layers:

1. `src/kodo_fixture/domain/pricing.py` owns pricing invariants and calculation.
2. `src/kodo_fixture/service/quote_service.py` maps domain results, including a
   deterministic discount-rate label, to a stable transport-neutral view.
3. `presentation/quoteSummary.ts` renders the numeric values and rate label for
   a client.

Python and TypeScript tests are dependency-free and intentionally small enough
for a certification client to explain, plan, change, and review without running
target-controlled installation commands.
