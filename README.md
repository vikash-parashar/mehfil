# mehfil

Mehfil (महफ़िल): Haryanvi desi taash for Android by Ampli. Modes: Minus, Kaat Bol (solo), Kaat Bol (jodi).

- `src/game.html` : the whole game (rules, computer players, UI). **Edit this file.**
- `tools/build.py` : builds `www/index.html` from it with bundled fonts
- `brand/` : logo, avatars, design tokens, brand notes
- `assets/` : app icon and splash sources
- Capacitor wraps `www/` into the Android app (`com.ampli.mehfil`)

Every push to `main` builds a debug APK on GitHub Actions: open the Actions tab, pick the latest run, download `mehfil-debug-apk`.
