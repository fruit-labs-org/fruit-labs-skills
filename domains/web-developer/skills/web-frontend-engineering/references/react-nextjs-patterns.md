# React 19 / Next.js 16 patterns

Versions (Dec 2026): React 19.3.x; Next.js 16.x Active LTS (15.x Maintenance). Check `npm view next version` before pinning.

## Server vs client
| Put in Server Component | Put in Client Component |
|---|---|
| Data fetching, DB/DAL calls, secrets, markdown rendering, large libs | State, effects, event handlers, browser APIs, animations |
- Pass serialisable props across the boundary. Pass Server Components as `children` into client wrappers to keep them server-rendered.
- `import "server-only"` in modules that touch secrets.

## Data and caching (Next.js 16)
- Enable Cache Components: `cacheComponents: true` in `next.config.ts`; mark cacheable functions/components with `"use cache"`, tune with `cacheLife()` / `cacheTag()`; invalidate with `revalidateTag()` / `updateTag()` after writes.
- Dynamic parts wrapped in `<Suspense fallback={<Spinner/>}>` stream after the static shell (Partial Prerendering model).
- Parallel fetch: `const [a, b] = await Promise.all([getA(), getB()])`.
- `proxy.ts` replaces `middleware.ts`; keep it light.

## Forms (React 19)
```tsx
"use client";
import { useActionState } from "react";
import { useFormStatus } from "react-dom";
function Submit() {
  const { pending } = useFormStatus();
  return <button type="submit" disabled={pending} aria-busy={pending}>
    {pending ? <Spinner label="Saving" /> : "Save"}</button>;
}
export function ProfileForm({ action }) {
  const [state, formAction] = useActionState(action, { errors: {} });
  return <form action={formAction} noValidate>
    <label htmlFor="name">Name</label>
    <input id="name" name="name" autoComplete="name"
      aria-invalid={!!state.errors.name} aria-describedby="name-err" />
    <p id="name-err" role="alert">{state.errors.name}</p>
    <Submit /></form>;
}
```
- `useOptimistic` for instant UI on likes/toggles; always reconcile with server result.

## Styling
- Tailwind CSS 4 (CSS-first config with `@theme`), design tokens as CSS variables, container queries for components.
- Mobile-first: unprefixed utilities = mobile; `sm:`/`md:` add up.

## Images & fonts
- `next/image`: always `sizes` for responsive images; `priority` on the LCP image only.
- `next/font/google` or `next/font/local`; one or two families, subset, variable fonts.

## Testing setup
```bash
npm i -D vitest @vitejs/plugin-react @testing-library/react @testing-library/user-event jsdom \
  @playwright/test @axe-core/playwright
```
- Vitest 4 made Browser Mode stable; it uses a separate provider package (`@vitest/browser-playwright`). Use it for components that need real layout/focus.
- Playwright: projects for `Mobile Chrome` (Pixel) and `Desktop Chrome`; `await new AxeBuilder({ page }).analyze()` → expect `violations` to equal `[]`.
- Don't test Server Components with jsdom; test their DAL functions and cover rendering with Playwright.

## Lint
- `eslint-config-next`, `eslint-plugin-jsx-a11y`, `eslint-plugin-react-hooks` (v7 includes React Compiler rules).
