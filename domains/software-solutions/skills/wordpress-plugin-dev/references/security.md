# WordPress plugin security reference

Rule of thumb: **validate/sanitize on input, check nonce + capability before acting, prepare SQL, escape on output.**

## Input → function
| Input | Use |
|---|---|
| Single-line text | `sanitize_text_field( wp_unslash( $v ) )` |
| Multi-line text | `sanitize_textarea_field()` |
| Integer / ID | `absint()` or `(int)` + range check |
| Email | `sanitize_email()` then `is_email()` |
| URL to store | `esc_url_raw()` (or `sanitize_url()`) |
| Slug / key | `sanitize_key()` |
| HTML from trusted editors | `wp_kses_post()` |
| Filename | `sanitize_file_name()` |
| Enum | `in_array( $v, $allowed, true )` whitelist |
| Array | `array_map( 'sanitize_text_field', wp_unslash( (array) $v ) )` |

`$_POST`, `$_GET`, `$_COOKIE` are slashed by WordPress: always `wp_unslash()` before sanitising.

## Output → function
| Context | Use |
|---|---|
| HTML body text | `esc_html()` / `esc_html__()` / `esc_html_e()` |
| HTML attribute | `esc_attr()` |
| URL in href/src | `esc_url()` |
| Inline JS data | `wp_json_encode()` + `wp_add_inline_script()` / `wp_localize_script()` |
| Textarea content | `esc_textarea()` |
| Allowed HTML | `wp_kses( $html, $allowed )` / `wp_kses_post()` |

## Request patterns
```php
// Admin form handler (admin-post.php)
add_action( 'admin_post_<prefix>_save', function () {
    if ( ! current_user_can( 'manage_options' ) ) { wp_die( esc_html__( 'Not allowed.', '<slug>' ), 403 ); }
    check_admin_referer( '<prefix>_save' );
    $name = sanitize_text_field( wp_unslash( $_POST['name'] ?? '' ) );
    update_option( '<prefix>_name', $name );
    wp_safe_redirect( add_query_arg( 'updated', '1', wp_get_referer() ) ); exit;
} );

// AJAX
add_action( 'wp_ajax_<prefix>_do', function () {
    check_ajax_referer( '<prefix>_do', 'nonce' );
    if ( ! current_user_can( 'edit_posts' ) ) { wp_send_json_error( null, 403 ); }
    wp_send_json_success( [ 'ok' => true ] );
} );

// REST
register_rest_route( '<prefix>/v1', '/items/(?P<id>\d+)', [
    'methods'             => WP_REST_Server::EDITABLE,
    'callback'            => '<prefix>_update_item',
    'permission_callback' => fn( $r ) => current_user_can( 'edit_post', (int) $r['id'] ),
    'args'                => [ 'title' => [ 'type' => 'string', 'sanitize_callback' => 'sanitize_text_field', 'required' => true ] ],
] );
```
REST cookie-authenticated requests need the `X-WP-Nonce` header (`wp_create_nonce( 'wp_rest' )`); `apiFetch` adds it automatically.

## SQL
- `$wpdb->prepare( "SELECT * FROM {$wpdb->prefix}x WHERE a = %s AND b = %d", $a, $b )`.
- `%i` for table/column identifiers (WP 6.2+).
- `LIKE`: `'%' . $wpdb->esc_like( $term ) . '%'` passed through `%s`.
- Prefer core APIs (`WP_Query`, `get_posts`, meta API) — they are cached and filtered.

## Files
- Uploads: `wp_handle_upload()` with `'test_form' => false` and a `mimes` whitelist; check `wp_check_filetype_and_ext()`.
- Never write into the plugin folder (it is replaced on update); use `wp_upload_dir()`.
- Direct file access guard on every PHP file: `defined( 'ABSPATH' ) || exit;`.
- Remote calls: `wp_remote_get/post()` (not curl), check `is_wp_error()` and response code, set a timeout.

## Other traps
- `is_admin()` means "admin screen", not "admin user".
- `unserialize()` on user data → object injection. Use JSON.
- Redirects: `wp_safe_redirect()`, then `exit`.
- Capabilities for custom post types: map them, don't reuse `manage_options` for editors.
