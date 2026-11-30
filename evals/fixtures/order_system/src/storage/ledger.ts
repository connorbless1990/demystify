export interface LedgerEntry {
  idempotencyKey: string;
  orderId: string;
  totalCents: number;
}

export class OrderLedger {
  private seenKeys = new Map<string, LedgerEntry>();

  recordOnce(entry: LedgerEntry): { created: boolean; entry: LedgerEntry } {
    const existing = this.seenKeys.get(entry.idempotencyKey);
    if (existing) return { created: false, entry: existing };
    this.seenKeys.set(entry.idempotencyKey, entry);
    return { created: true, entry };
  }
}
