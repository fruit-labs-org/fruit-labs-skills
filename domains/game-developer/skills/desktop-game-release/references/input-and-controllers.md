# Input and controllers

## Action design
- Name actions by intent: `move`, `look`, `jump`, `interact`, `pause`, `menu_confirm`, `menu_back`.
- Two sets minimum: gameplay and menu (Steam recommends a separate menu action set). Layers for vehicle/aim modes.
- Analog actions: movement as joystick-style; camera as mouse-like (Steam Input `absolute_mouse` is recommended for camera with gyro/trackpad; `os_mouse` discouraged for cameras).
- Steam Input limits: 16 analog and 128 digital actions.
- Allow gamepad and mouse simultaneously (Steam's guidance), otherwise make deadzone, acceleration and sensitivity configurable.

## Steam Input (recommended on Steam)
1. Write `game_actions_<AppID>.vdf` (actions, sets, localised names).
2. Build a default config in Steam's configurator; publish it as "Custom Configuration (Bundled with Game)" with the Action Manifest path.
3. At start: `SteamInput()->Init`, get action set and action handles once, store them.
4. Each frame: `RunFrame`, read `GetDigitalActionData` / `GetAnalogActionData`.
5. Glyphs: `GetDigitalActionOrigins` / `GetAnalogActionOrigins` → `GetGlyphForActionOrigin` (path to a PNG shipped with Steam, so new hardware works without a game update). Re-query origins when they change; `TranslateActionOrigin` as fallback.
6. Partner site: opt controller types into Steam Input, tick "Any Future Devices".
7. Same action name in two sets returns only one handle — keep names unique.

## SDL3 gamepad (non-Steam or engine-level)
- `SDL_OpenGamepad` on `SDL_EVENT_GAMEPAD_ADDED`; close on `..._REMOVED` (pause the game).
- Load community mappings: `SDL_AddGamepadMappingsFromFile("gamecontrollerdb.txt")` (SDL_GameControllerDB). Ship the file with the game and update it per release.
- `SDL_GetGamepadButtonLabel` (SDL 3.2.0+) tells you whether the south button is labelled A or Cross, etc. Use it for prompts and for confirm/cancel conventions.
- Build mappings for odd devices with SDL3 `testcontroller`.
- If running under Steam with Steam Input on, SDL can be told to ignore Steam-configured controllers (avoid double input).

## Glyph and prompt rules
- Switch prompt set on the last input event (key, mouse movement above a threshold, pad button/stick beyond deadzone).
- Families: Xbox, PlayStation, Nintendo, Steam Deck/Controller, generic. Draw your own original glyph art or use Steam-provided glyphs; third-party glyph packs need a licence that allows redistribution.
- Never show mouse/keyboard glyphs while a controller is active (Deck review criterion).

## Deadzones and feel
- Radial deadzone ~0.1–0.2 with rescaling so movement starts smoothly from 0; expose a slider.
- Response curve option (linear / exponential) for camera; separate X/Y sensitivity and invert.
- Hold-to-press alternatives (toggle) for sprint/aim (accessibility).
- Haptics/rumble on/off and strength.

## Rebinding
- Store bindings per device family; conflict detection with swap prompt; "reset to default".
- On Steam Input, rebinding lives in Steam's configurator; still offer in-game sensitivity/invert/toggle options.
