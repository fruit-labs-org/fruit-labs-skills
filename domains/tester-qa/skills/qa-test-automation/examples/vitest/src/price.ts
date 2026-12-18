export function applyDiscount(total: number, percent: number): number {
  if (!Number.isFinite(total) || total < 0) throw new RangeError('total must be >= 0');
  if (!Number.isInteger(percent) || percent < 0 || percent > 100) {
    throw new RangeError('percent must be an integer 0-100');
  }
  return Math.round(total * (100 - percent)) / 100;
}
