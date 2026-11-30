export interface OrderInput {
  idempotencyKey: string;
  items: { priceCents: number; qty: number }[];
  discountPct: number;
}

export function calculateTotalCents(order: OrderInput): number {
  const subtotal = order.items.reduce((sum, item) => sum + item.priceCents * item.qty, 0);
  const discount = Math.round(subtotal * (order.discountPct / 100));
  return Math.max(0, subtotal - discount);
}
