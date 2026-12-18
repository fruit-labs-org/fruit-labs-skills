// Vitest config (Vitest 5.x needs Vite >= 6.4 and Node >= 22.12, per vitest.dev/guide).
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    environment: 'node',                  // use 'jsdom' or 'happy-dom' (installed separately) for DOM units
    include: ['src/**/*.{test,spec}.?(c|m)[jt]s?(x)'],
    restoreMocks: true,
    coverage: {
      provider: 'v8',                     // needs @vitest/coverage-v8
      reporter: ['text', 'html', 'lcov'],
      thresholds: { lines: 80, branches: 70, functions: 80, statements: 80 },
    },
  },
});
