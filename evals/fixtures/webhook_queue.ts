export interface WebhookJob {
  id: string;
  url: string;
  payload: Record<string, unknown>;
  attempts: number;
  maxAttempts: number;
  nextRunAtMs: number;
}

export class WebhookQueue {
  private pending: WebhookJob[] = [];
  private deadLetter: WebhookJob[] = [];

  enqueue(job: Omit<WebhookJob, "attempts" | "nextRunAtMs">, nowMs = Date.now()): void {
    this.pending.push({ ...job, attempts: 0, nextRunAtMs: nowMs });
  }

  private computeBackoffMs(attempts: number, baseMs = 1000, capMs = 60_000, jitter = 0.2): number {
    const raw = Math.min(capMs, baseMs * Math.pow(2, attempts - 1));
    const spread = raw * jitter;
    return Math.round(raw - spread + Math.random() * (spread * 2));
  }

  async processDue(
    deliver: (job: WebhookJob) => Promise<boolean>,
    nowMs = Date.now(),
  ): Promise<{ delivered: number; retried: number; deadLettered: number }> {
    let delivered = 0;
    let retried = 0;
    let deadLettered = 0;
    const stillPending: WebhookJob[] = [];

    for (const job of this.pending) {
      if (job.nextRunAtMs > nowMs) {
        stillPending.push(job);
        continue;
      }
      job.attempts += 1;
      const ok = await deliver(job);
      if (ok) {
        delivered += 1;
      } else if (job.attempts >= job.maxAttempts) {
        this.deadLetter.push(job);
        deadLettered += 1;
      } else {
        job.nextRunAtMs = nowMs + this.computeBackoffMs(job.attempts);
        stillPending.push(job);
        retried += 1;
      }
    }
    this.pending = stillPending;
    return { delivered, retried, deadLettered };
  }

  getDeadLetters(): WebhookJob[] {
    return [...this.deadLetter];
  }
}
