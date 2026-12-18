// k6 load test with scenarios + thresholds (syntax per grafana.com/docs/k6/latest, k6 v1.x/v2.x).
// Run ONLY against systems you own or are authorised to test, never production without written approval.
//   k6 run -e BASE_URL=https://staging.example.com -e PROFILE=smoke load-test.js
//   k6 run -e BASE_URL=https://staging.example.com -e PROFILE=load --summary-export=results/summary.json load-test.js
import http from 'k6/http';
import { check, sleep, group } from 'k6';

const BASE_URL = __ENV.BASE_URL || 'https://staging.example.com';
const PROFILE = __ENV.PROFILE || 'smoke';

const profiles = {
  // Does the script work at all? Run before every bigger test.
  smoke: { executor: 'constant-vus', vus: 2, duration: '1m' },
  // Expected normal traffic, open model: requests arrive at a fixed rate regardless of response time.
  load: {
    executor: 'ramping-arrival-rate',
    startRate: 5, timeUnit: '1s', preAllocatedVUs: 50, maxVUs: 200,
    stages: [
      { target: 20, duration: '5m' },   // ramp to expected peak (20 iterations/s)
      { target: 20, duration: '20m' },  // hold
      { target: 0, duration: '2m' },    // ramp down
    ],
  },
  // Above expected peak: find where latency and errors bend.
  stress: {
    executor: 'ramping-arrival-rate',
    startRate: 10, timeUnit: '1s', preAllocatedVUs: 100, maxVUs: 500,
    stages: [
      { target: 40, duration: '5m' },
      { target: 60, duration: '10m' },
      { target: 0, duration: '3m' },
    ],
  },
  // Sudden burst, then recovery.
  spike: {
    executor: 'ramping-vus', startVUs: 0,
    stages: [
      { target: 10, duration: '1m' },
      { target: 300, duration: '30s' },
      { target: 10, duration: '2m' },
      { target: 0, duration: '30s' },
    ],
  },
  // Normal load for hours: memory leaks, connection pool exhaustion, disk filling.
  soak: { executor: 'constant-arrival-rate', rate: 15, timeUnit: '1s', duration: '4h', preAllocatedVUs: 60, maxVUs: 150 },
};

export const options = {
  scenarios: { [PROFILE]: profiles[PROFILE] },
  thresholds: {
    http_req_failed: ['rate<0.01'],                                    // < 1% errors
    'http_req_duration{type:page}': ['p(95)<800', 'p(99)<1500'],
    'http_req_duration{type:api}': ['p(95)<300', 'p(99)<800'],
    checks: ['rate>0.99'],
    // stop early if things are clearly broken (gives 1 minute of samples first)
    'http_req_duration': [{ threshold: 'p(95)<3000', abortOnFail: true, delayAbortEval: '1m' }],
  },
};

export default function () {
  group('home page', () => {
    const res = http.get(`${BASE_URL}/`, { tags: { type: 'page' } });
    check(res, { 'home 200': (r) => r.status === 200 });
  });
  group('product api', () => {
    const res = http.get(`${BASE_URL}/api/products?limit=20`, { tags: { type: 'api' } });
    check(res, {
      'api 200': (r) => r.status === 200,
      'api has items': (r) => Array.isArray(r.json('items')),
    });
  });
  sleep(1); // think time; arrival-rate executors set the pace, sleep only spaces actions inside one iteration
}
