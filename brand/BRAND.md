# Mehfil brand notes

**Name:** Mehfil (महफ़िल), chosen by Vikash. Tagline: देसी ताश की बैठक.
Name availability on Play Store and as a trademark is **not checked**.

## Look
One dark look by choice: a neem-green table, mustard (sarson) accent, ivory cards, madder red.
A woven dari stripe under the header is the signature detail. Tokens live in `tokens.json`
and mirror the `:root` block in `src/game.html`.

- Display type: Rozha One (title, panel headings). UI type: Mukta 400/600/800.
- Fonts are bundled in `www/fonts` so the app works offline.

## Logo
Three directions were drawn (`logo/directions/`):
- **A, pagdi on a spade (chosen):** an ivory card with a spade wearing a red pagdi. Reads as "desi taash" at icon size and is not like other Callbreak icons.
- B, fan of four cards: clear but generic.
- C, dari roundel: strong colour, but says "casino chip" more than "baithak".

Files: `logo/symbol.svg|png`, `logo/app-icon.svg|png`, `logo/wordmark-on-dark|light.svg|png`,
`logo/symbol-mono-dark|light.svg`. The wordmark SVGs use live text and need Rozha One and Mukta installed; the PNGs are rendered with the real fonts.

## Avatars
Six original characters in `avatars/` (SVG + 512px PNG): chaudhary, fauji, kisan, doctor, engineer, student.
They are generated from the `AV` object in `src/game.html`; edit there and re-export.

## App icon and splash
Sources in `assets/` are turned into Android icons by `@capacitor/assets` during the GitHub build.
