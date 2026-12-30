# Continent of Dread

A turn-based dark fantasy strategy prototype on a hex map. Play it at https://snoutholder.github.io/Continent-of-dread/

On an Android phone, open that address in Chrome and choose "Add to home screen" to play it full screen in landscape.

The whole game is one file, `index.html`. `manifest.webmanifest`, `sw.js` and the icons make it installable and playable offline.

This is the version that was called Black Ink and lived in `ink/` until 29 December 2026. Its saves still use the names from then (`continent-of-dread-bold-save-v1` and `codbold-`), so do not rename them, or players lose their games. `ink/index.html` now only opens the main game, for old links and home screen icons.

## The other versions

`classic/` is the main game from before that date, `atlas/` is Cursed Atlas and `realm/` is Grim Realm. Each is a game of its own with its own saves. `versions/` lists them all.

## The beta for players

https://snoutholder.github.io/Continent-of-dread/beta/ is a frozen copy of the main game for beta players, with its own saves. It changes only when someone runs `python3 tools/make_beta.py <number> "<date>"` and merges the result.

## Scores and past games

Each finished game's stats are kept in the browser under `codbold-games`, and nothing is sent anywhere. The rank after a win comes from `SCORE` and `TITLES` in `index.html`. The score itself is not kept, so changing those numbers ranks old games again too.
