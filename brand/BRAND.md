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
Six original village-men characters in `avatars/` (SVG + 512px PNG): v1 Ramphal, v2 Dharambir, v3 Satbir, v4 Balwan, v5 Jaibhagwan, v6 Krishan. (The earlier profession set was dropped at Vikash's request.)
They are generated from the `AV` object in `src/game.html`; edit there and re-export.

## App icon and splash
Sources in `assets/` are turned into Android icons by `@capacitor/assets` during the GitHub build.

## Orientation and opening
The Android app is locked to landscape. On open, four villagers walk in from four sides, sit round the dari and throw a card each, then the name appears (tap to skip).

## Tables, motion and sound
Five table looks, chosen in Settings: baithak (felt with wooden rim), dari, charpai (jute weave), chaupal (mud floor), shahi (maroon and gold).
Shuffle is a two-pass riffle; cards are dealt in 5-4-4 packets from the dealer; played cards fly from the player to the centre and the won hand slides to the winner.
All sounds are synthesised in code (no audio files): riffle, deal, card slap, sweep, win/lose, tap. Sound can be turned off in Settings.

## UX pass (Dec 2026)
- Header carries only the brand and two labelled icon buttons (scores, settings); trump and target sit as plaques in the table corners.
- Touch targets are at least 44px (36px in short landscape); bid numbers are neutral chips, gold is kept for the primary action.
- Each seat shows one readable badge: made/bid, plus total; the active player has a pulsing gold ring.
- Throwing: tap a player, pick from a labelled menu (no mode to remember).
- Hand: small gap between suits; playable cards lift with a gold outline, others dim.
- Deck and table looks, sound and Pro live in Settings.
