---
name: wordpress-plugin-dev
description: Builds, hardens and ships a WordPress plugin that passes Plugin Check and the WordPress.org directory review. Covers plugin headers, nonces, capability checks, sanitising, escaping, $wpdb->prepare, REST routes, Gutenberg blocks from @wordpress/create-block, i18n, uninstall cleanup, readme.txt and the SVN release. Use it when the user asks to "make a WordPress plugin", add a block, a shortcode, a settings page or a WooCommerce extension, fix a plugin security issue, get a plugin approved, or publish to wordpress.org.
license: MIT
metadata:
  author: Fruit Labs
  domain: software-solutions
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# WordPress plugin development

You get a working, installable plugin zip with secure input/output handling, translations ready, a valid `readme.txt`, and a clean Plugin Check run. The bar is the WordPress.org Detailed Plugin Guidelines plus the WordPress Coding Standards (WPCS): a reviewer finds nothing to send back.

## Intake

1. **What does it do, for whom?** One sentence plus the admin/user screens. Default: one settings page under *Settings* and one front-end output (block or shortcode).
2. **Distribution:** wordpress.org directory, private client plugin, or paid (own store)? Default: private, but written to directory standards so it can be listed later.
3. **Minimum WordPress and PHP:** Default: `Requires at least` = current major minus 2 (7.0 shipped May 2026, so 6.8), `Requires PHP: 7.4` (core minimum since 7.0). Raise PHP to 8.1+ only if you use its features.
4. **Front-end UI type:** block (Gutenberg), shortcode, or both? Default: dynamic block with a `render.php`, plus a shortcode only if classic-editor sites must use it.
5. **Data:** options only, custom post type, or custom tables? Default: options / post meta; custom tables only for >100k rows or heavy querying.
6. **Integrations:** WooCommerce, external API, cron? Default: none; any external call must be documented in readme.txt.
7. **Prefix / slug:** Default: derive a 4–5 letter unique prefix from the plugin name (e.g. `acme_fd_`), used on every function, option, hook, CSS class and global.

## Output levels

- **quick:** single-file plugin, one feature, nonce/caps/escape correct, no build step.
- **standard (default):** folder plugin with `includes/`, a block built with `@wordpress/scripts`, settings page via Settings API, i18n, uninstall.php, readme.txt, Plugin Check clean.
- **detailed:** standard + PHPUnit/WP integration tests, PHPCS (WPCS) in CI, REST endpoints with schemas, WP-CLI command, multisite tested.
- **expert:** detailed + Playground blueprint demo, E2E tests (Playwright via `@wordpress/e2e-test-utils-playwright`), performance budget (query count), SVN release automation, security self-review against OWASP ASVS L1.
- **Audience:** `beginner` = explain each hook in comments; `pro` = terse code, notes on hooks only; `client-ready` = add a user guide and a changelog page.

## Workflow

1. **Scaffold.**
   - Block plugin: `npx @wordpress/create-block@latest <slug> --namespace <prefix>` (use `--variant dynamic` for server-rendered output). It creates `block.json`, `src/`, and a `build/` via `@wordpress/scripts`.
   - Non-block: create `<slug>/<slug>.php` with the header below and `includes/class-<prefix>-plugin.php`.
   ```php
   <?php
   /**
    * Plugin Name:       <Name>
    * Description:       <One line>
    * Version:           1.0.0
    * Requires at least: 6.8
    * Requires PHP:      7.4
    * Author:            <brand>
    * License:           GPL-2.0-or-later
    * License URI:       https://www.gnu.org/licenses/gpl-2.0.html
    * Text Domain:       <slug>
    */
   defined( 'ABSPATH' ) || exit;
   ```
   The Text Domain must equal the slug. License must be GPL-compatible (directory rule 1).
2. **Security on every request path** (see `references/security.md`):
   - Forms/AJAX: `wp_nonce_field()` / `check_admin_referer()` or `check_ajax_referer()`.
   - Every privileged action: `current_user_can( 'manage_options' )` (or a specific cap). A nonce is **not** authorisation.
   - Input: `sanitize_text_field( wp_unslash( $_POST['x'] ?? '' ) )`, `absint()`, `sanitize_email()`, `esc_url_raw()`, or a whitelist.
   - Output: escape late — `esc_html()`, `esc_attr()`, `esc_url()`, `wp_kses_post()`; `esc_html__()` for translated strings.
   - SQL: `$wpdb->prepare( "... WHERE id = %d", $id )`; never interpolate. Use `%i` for identifiers (WP 6.2+).
   - REST: `register_rest_route()` always with a real `permission_callback` (`__return_true` only for genuinely public reads) and `args` with `sanitize_callback`/`validate_callback`.
3. **Settings:** Settings API (`register_setting` with `sanitize_callback`, `add_settings_section`, `add_settings_field`). Store one array option, `autoload` off for large data.
4. **Assets:** `wp_enqueue_script/style` only on your own screens (check `$hook_suffix`); use the generated `*.asset.php` for dependencies and version. No CDN-loaded JS/CSS in directory plugins unless it is a service the plugin is about (guideline 8).
5. **i18n:** wrap every string: `__( 'Text', '<slug>' )`; JS via `wp_set_script_translations()`. Generate the template: `wp i18n make-pot . languages/<slug>.pot`.
6. **Lifecycle:** activation hook creates tables (`dbDelta`) and default options; `uninstall.php` checks `defined( 'WP_UNINSTALL_PLUGIN' )` and removes options/tables only if the user opted in to data removal.
7. **Lint and test:**
   - `composer require --dev wp-coding-standards/wpcs dealerdirect/phpcodesniffer-composer-installer` then `vendor/bin/phpcs --standard=WordPress .`
   - `npm run lint:js && npm run build`
   - Install the **Plugin Check (PCP)** plugin on a test site, or `wp plugin check <slug>`; fix every *error* in the "Plugin repo" category, review warnings.
   - Test with `WP_DEBUG`, `WP_DEBUG_LOG`, `SCRIPT_DEBUG` true: zero notices/deprecations.
8. **readme.txt** (validate at wordpress.org/plugins/developers/readme-validator/): `Contributors`, `Tags` (max 5), `Requires at least`, `Tested up to` (major only, e.g. `7.0`), `Requires PHP`, `Stable tag`, `License`, short description ≤150 chars, `== Description ==`, `== Installation ==`, `== Frequently Asked Questions ==`, `== Changelog ==`, and an **External services** section for any remote calls (what, when, privacy/terms links).
9. **Package:** `npm run plugin-zip` (from `@wordpress/scripts`) or zip only runtime files — exclude `node_modules`, `src` if not needed, tests, `.git`, `.github`, `composer.json` dev deps. Keep human-readable source in the plugin or link a public repo (guideline 4).
10. **Release** (directory only): submit zip → review → SVN access. Then see `references/release-svn.md`: commit to `trunk/`, `svn cp trunk tags/1.0.0`, set `Stable tag: 1.0.0`, assets (banner 772×250 / 1544×500, icon 128×128 / 256×256) go in top-level `/assets`.

## Quality bar

- [ ] Plugin Check: 0 errors in "Plugin repo" category.
- [ ] `phpcs --standard=WordPress`: 0 errors (security sniffs `WordPress.Security.*` all clean).
- [ ] Every state-changing request has nonce **and** capability check.
- [ ] Every output escaped at point of echo; every input sanitised and unslashed.
- [ ] No raw SQL without `prepare()`; no `extract()`, `eval`, `base64_decode` of code.
- [ ] Every global symbol prefixed (or namespaced); no generic names like `init_settings`.
- [ ] Text domain = slug; all user-facing strings translatable; `.pot` generated.
- [ ] No tracking/phoning home without opt-in consent (guideline 7); no admin-wide nags (guideline 11).
- [ ] GPL-2.0-or-later compatible licence for all bundled code and assets.
- [ ] Works on the declared minimum PHP and the current WP major with `WP_DEBUG` on.
- [ ] Admin UI meets WCAG 2.2 AA basics: labels on fields, focus visible, no colour-only status.
- [ ] readme.txt passes the validator; `Stable tag` matches a real tag.

## Common mistakes

- **Nonce used as permission.** Nonces stop CSRF, not unauthorised users. Fix: always pair with `current_user_can()`.
- **`permission_callback` missing or `__return_true` on write routes.** Since WP 5.5 a missing one logs a notice and the route is public. Fix: real capability check per route.
- **Escaping early, outputting later.** Data gets modified between. Fix: escape at the `echo`.
- **Sanitising with `esc_*`** or escaping with `sanitize_*`. They have different jobs. Fix: sanitize on input, escape on output.
- **Loading assets on every admin page**, slowing the dashboard and breaking other plugins. Fix: check `$hook_suffix`.
- **Bundling a library that core already ships** (jQuery, React, Moment). Reviewers reject it. Fix: depend on core handles (`wp-element`, `jquery`).
- **Generic function names** collide with another plugin and fatal the site. Fix: prefix or namespace everything.
- **Deleting user data on deactivate.** Deactivation is not uninstall. Fix: cleanup only in `uninstall.php`.
- **Editing only trunk's readme** and wondering why the listing didn't change: the listing reads the readme from the `Stable tag`. Fix: update the tag or bump.
- **Serialised data and search-replace:** storing absolute URLs in options breaks on migration. Fix: store IDs/relative paths.

## Verify before done

Run and show the output of:
```bash
vendor/bin/phpcs --standard=WordPress --extensions=php .
npm run build && npm run lint:js
wp plugin check <slug>              # or Plugin Check UI screenshot
wp plugin activate <slug> && wp plugin deactivate <slug> && wp plugin uninstall <slug> --deactivate
grep -rnE "\\\$_(GET|POST|REQUEST)\[" --include=*.php . | grep -v sanitize   # review every hit
```
Then on a clean site with `WP_DEBUG_LOG` on: activate, use every screen, submit every form, view the front end, and confirm `wp-content/debug.log` is empty. Re-read the Intake answers and tick each one.

## Handover

- `<slug>.zip` (runtime files only) and source repo with `README.md` (build/dev commands).
- `readme.txt`, `CHANGELOG.md`, `languages/<slug>.pot`.
- Plugin Check and PHPCS output (clean).
- Short admin guide with screenshots (client-ready).
- Release notes: version, tested WP/PHP versions, data stored and how uninstall treats it.

## Examples

1. "Make me a WordPress plugin that adds a 'Book a call' block with a form that emails the admin." → dynamic block from create-block, nonce + honeypot, `wp_mail`, settings page for the recipient, Plugin Check clean zip.
2. "Our plugin got rejected by the WordPress.org review team for 'data not sanitized/escaped'. Fix it." → audit of all `$_POST/$_GET`, REST routes and echoes; patched files; PHPCS security sniffs clean; reply text for the reviewer.
3. "Build a WooCommerce extension that adds a delivery-date picker at checkout." → HPOS-compatible plugin declaring `FeaturesUtil::declare_compatibility`, block checkout + classic checkout support, order meta, admin column, tests.
4. "Publish my plugin to wordpress.org." → readme validated, assets sized, SVN trunk/tags commands, release checklist.

## References

- `references/security.md` — read before writing any handler: sanitize/escape/prepare tables, REST permission patterns, file upload rules.
- `references/release-svn.md` — read when publishing to the directory or shipping an update.
- `references/directory-guidelines.md` — read when the plugin will be listed; the review rules that cause most rejections.
- `references/sources.md` — all URLs and what each confirms.
