export interface QuoteView {
  subtotalCents: number;
  discountBasisPoints: number;
  discountCents: number;
  totalCents: number;
}

function formatCents(cents: number): string {
  return `$${(cents / 100).toFixed(2)}`;
}

export function renderQuoteSummary(quote: QuoteView): string[] {
  return [
    `Subtotal: ${formatCents(quote.subtotalCents)}`,
    `Discount: -${formatCents(quote.discountCents)}`,
    `Total: ${formatCents(quote.totalCents)}`,
  ];
}

export function renderCompactQuoteSummary(quote: QuoteView): string {
  return `Total: ${formatCents(quote.totalCents)}`;
}
