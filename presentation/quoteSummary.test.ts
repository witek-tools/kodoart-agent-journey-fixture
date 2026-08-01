import assert from "node:assert/strict";
import test from "node:test";

import {
  renderCompactQuoteSummary,
  renderQuoteSummary,
} from "./quoteSummary.ts";

test("renders a dependency-free quote summary", () => {
  assert.deepEqual(
    renderQuoteSummary({
      subtotalCents: 10_000,
      discountBasisPoints: 500,
      discountCents: 500,
      totalCents: 9_500,
    }),
    ["Subtotal: $100.00", "Discount: -$5.00", "Total: $95.00"],
  );
});

test("renders the independently workable compact summary", () => {
  assert.equal(
    renderCompactQuoteSummary({
      subtotalCents: 10_000,
      discountBasisPoints: 500,
      discountCents: 500,
      totalCents: 9_500,
    }),
    "Total: $95.00",
  );
});
