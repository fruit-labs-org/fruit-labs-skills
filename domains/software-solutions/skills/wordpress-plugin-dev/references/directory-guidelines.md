# Directory review: rules that cause most rejections

Summary of the Detailed Plugin Guidelines (read the live page before submitting; it changes).

| # | Rule (short) | What reviewers flag |
|---|---|---|
| 1 | GPL-compatible licence | Bundled fonts/images/libs with non-GPL licences |
| 2 | Developer responsible for all files | Copied code with unclear origin |
| 3 | Stable version in the directory | Shipping from somewhere else |
| 4 | Human-readable code | Minified-only or obfuscated code without source or repo link |
| 5 | No trialware | Features locked behind time limits or quotas in the plugin's own code |
| 6 | SaaS allowed | The service must do real work, not just unlock code |
| 7 | No tracking without consent | Analytics, remote "ping" or update checks without opt-in |
| 8 | No executable code from third parties | Loading JS/CSS from CDNs, installing code from non-wp.org sources |
| 9 | Nothing illegal/dishonest | Fake reviews, keyword stuffing |
| 10 | No public credit links by default | "Powered by" links without opt-in |
| 11 | Don't hijack the admin | Site-wide nags, ads, undismissable notices |
| 12 | Readme not spammy | >5 tags, competitor names, affiliate links without disclosure |
| 13 | Use core libraries | Bundling jQuery, PHPMailer, etc. |
| 14–18 | Commit/naming/trademark/conduct | Names starting with a trademark (e.g. "WooCommerce X" instead of "X for WooCommerce") |

## Frequent code findings
- Unsanitised `$_POST`/`$_GET`, unescaped output, missing nonces/caps.
- Generic prefixes (`wp_`, `__`, two-letter prefixes).
- Calling `wp-load.php` directly; files reachable without ABSPATH guard.
- `ALLOW_UNFILTERED_UPLOADS`, `error_reporting()` changes, `ini_set()` in production.
- Custom update checkers pointing outside wordpress.org.
- Undocumented external services (must list in readme: what is sent, when, terms/privacy links).
