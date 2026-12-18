// Boundary values + equivalence classes from the spec "discount is an integer 0-100".
import { describe, it, expect } from 'vitest';
import { applyDiscount } from './price';

describe('applyDiscount', () => {
  it.each([
    [100, 0, 100],     // lower boundary
    [100, 1, 99],      // just above lower
    [100, 99, 1],      // just below upper
    [100, 100, 0],     // upper boundary
    [19.99, 15, 16.99] // typical valid, rounding to cents
  ])('total %s with %s%% -> %s', (total, pct, expected) => {
    expect(applyDiscount(total, pct)).toBe(expected);
  });

  it.each([-1, 101, 2.5])('rejects invalid percent %d', (pct) => {
    expect(() => applyDiscount(100, pct)).toThrow(RangeError);
  });

  it('rejects a negative total', () => {
    expect(() => applyDiscount(-0.01, 10)).toThrow(/total/);
  });
});
