# Versioning, docs and agent access

## Semantic versioning
- `MAJOR.MINOR.PATCH`. After 1.0: breaking → major, feature → minor, fix → patch.
- **Before 1.0 a minor may break.** Say this in the README status line and list breaking changes at the top of each changelog entry.
- What counts as breaking: removing/renaming a token, component, prop or CSS class; changing a default variant/size; changing DOM structure that consumers style or test against; raising the minimum React/Node version.
- What doesn't: new token, new prop with a default, visual fix that matches the documented spec (still note it; screenshot tests of consumers may fail).

## CHANGELOG.md (Keep a Changelog format)
```markdown
## [0.7.0] - 2026-12-18
### Breaking
- `--text-subtle` renamed to `--text-muted`. Find/replace; the old name is gone.
### Added
- `Switch` component.
### Fixed
- Dialog returns focus to its trigger in WebKit.
### Deprecated
- `Button variant="link"`: use `<Link>`. Removed in 0.8.0.
```

## Deprecation policy
1. Mark: token `$deprecated: "Use theme.*.text.muted"`; component prop logs a dev-only console warning.
2. Keep for at least one minor (pre-1.0) or one major (post-1.0).
3. Provide a codemod or exact find/replace line.
4. Remove, and list under "Breaking".

## Docs site: page template per component
1. One-line purpose + live demo (real copy, real fonts).
2. When to use / when not to.
3. Variants, sizes, states (each rendered, light and dark toggle).
4. Props table (name, type, default, description), generated from types where possible.
5. Accessibility: keyboard map, ARIA used, known limits.
6. Tokens used.
7. Do / Don't pairs with screenshots.
8. Copyable code snippet.

Foundations pages: colour (with contrast ratios shown), typography scale, spacing, radius, motion, iconography, theming guide, loading convention.

## Multi-platform tokens
- Keep semantic tokens platform-neutral (no `px` assumptions in names).
- Export targets from the same source: CSS variables (web), TS object (React Native), Dart class (Flutter). dp/pt ≈ CSS px at 1×; convert `rem` with a base of 16.
- Ship them as files in the package or docs (e.g. `/mobile/tokens.dart`, `/mobile/tokens.ts`), versioned with the web package.

## Making it usable by AI coding agents
Agents invent components when they can't see the real ones. Give them:
- A machine-readable manifest: component name, import path, props with types, 1–2 examples, do/don't.
- An MCP server (local `npx` or hosted) exposing tools such as "list components", "get component docs", "get tokens". Keep it read-only.
- A rules file snippet for the consuming repo ("Use components from <package>; never hard-code colours; use tokens").
- An `init` CLI that installs the package, imports the CSS and adds the agent rules is a strong adoption accelerator.

## Release checklist
- [ ] Contrast check, axe, visual and unit tests green.
- [ ] CHANGELOG entry, version bumped, breaking section filled.
- [ ] Docs built and previewed on localhost; screenshots approved.
- [ ] Only then: publish package, deploy docs.
