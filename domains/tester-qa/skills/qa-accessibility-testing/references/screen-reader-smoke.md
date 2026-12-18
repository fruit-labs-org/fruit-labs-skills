# Screen reader smoke test (10–15 minutes per journey)

A smoke test, not a full AT audit. Record the AT, browser and versions in the report. Common pairs: VoiceOver + Safari (macOS, iOS), NVDA + Chrome or Firefox (Windows), TalkBack + Chrome (Android).

## VoiceOver on macOS (VO = Control + Option)
- Turn on/off: Cmd + F5
- Next/previous item: VO + Right / Left arrow
- Activate: VO + Space
- Next heading: VO + Cmd + H; next form control: VO + Cmd + J; next link: VO + Cmd + L
- Rotor (lists of headings, links, landmarks, form controls): VO + U, then Left/Right to switch lists
- Read from top: VO + A; stop speech: Control

## VoiceOver on iOS
- Settings › Accessibility › VoiceOver (or triple-click side button if the shortcut is set)
- Swipe right/left: next/previous; double-tap: activate; two-finger rotate: rotor; two-finger swipe up: read all

## NVDA on Windows (NVDA key = Insert, or Caps Lock if configured)
- Start: Control + Alt + N; quit: NVDA + Q
- Browse mode navigation: H / Shift+H headings, D landmarks, F form fields, K links, T tables, B buttons
- Elements list: NVDA + F7; toggle browse/focus mode: NVDA + Space; stop speech: Control

## Script
1. Load the page. Is the page title announced and meaningful?
2. List headings (rotor / NVDA+F7). Do they outline the page? One h1?
3. List landmarks. Are banner, navigation, main, contentinfo present and not duplicated without labels?
4. Tab through the main journey. For each control: is name, role and state announced ("Email, edit text, required", "Menu, collapsed button")?
5. Submit the form with an error. Is the error announced, and can you get to it?
6. Open and close a modal/menu. Does focus move in, stay in, and return?
7. Trigger a status (add to cart, save). Is it announced without moving focus?
8. Images: is alt text useful, decorative images silent?
9. Note anything announced twice, unlabeled ("button"), or unreachable.
