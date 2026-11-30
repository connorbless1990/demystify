export async function dispatchFulfillment(orderId: string, sendToWarehouse: (id: string) => Promise<boolean>): Promise<string> {
  const sent = await sendToWarehouse(orderId);
  return sent ? "SHIPPING_QUEUED" : "RETRY_LATER";
}
