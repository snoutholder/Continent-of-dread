# Continent of Dread

A turn-based dark fantasy strategy prototype on a hex map. Play it at https://snoutholder.github.io/Continent-of-dread/

On an Android phone, open that address in Chrome and choose "Add to home screen" to play it full screen in landscape.

The whole game is one file, `index.html`. `manifest.webmanifest`, `sw.js` and the icons make it installable and playable offline.

This is the version that was called Black Ink and lived in `ink/` until 29 December 2026. Its saves still use the names from then (`continent-of-dread-bold-save-v1` and `codbold-`), so do not rename them, or players lose their games. `ink/index.html` now only opens the main game, for old links and home screen icons.

## The other versions

`classic/` is the main game from before that date, `atlas/` is Cursed Atlas and `realm/` is Grim Realm. Each is a game of its own with its own saves. `versions/` lists them all.

## The beta for players

https://snoutholder.github.io/Continent-of-dread/beta/ is a frozen copy of the main game for beta players, with its own saves. It changes only when someone runs `python3 tools/make_beta.py <number> "<date>"` and merges the result.

## Sounds

Sound effects are computed in `index.html`. Fighting, building and walking also have recorded versions, all in `sounds/effects1.ogg` (positions and volumes in `RECORDED`), and the computed ones play until that file has loaded. The background sounds and music are files in `sounds/`, shared with the beta. The browser and `sw.js` keep them, so a changed sound needs a new file name.

- Animals, wind, thunder and the breathing cave (`breath.ogg`): recordings by the US National Park Service, in the public domain. The game credits them under Options.
- `effects1.ogg`: layered from CC0 (public domain) recordings by Kenney (Impact Sounds, RPG Audio) and SFX Kit by Wyzowl. Bow strings and part of the spells are computed.
- `battle.ogg` (Holst, Mars), `victory.ogg` (Holst, Jupiter), `defeat.ogg` (Mozart, Requiem) and the chants: played by FluidSynth from public domain scores with the MuseScore_General SoundFont (MIT license).
- Whispers: made with espeak-ng.

## Scores and past games

Each finished game's stats are kept in the browser under `codbold-games`, and the game never sends them anywhere. The rank after a win comes from `SCORE` and `TITLES` in `index.html`. The score itself is not kept, so changing those numbers ranks old games again too.

## Feedback from players

`FEEDBACK` in `index.html` holds the address of a Google Form and the id of its "game details" field. The game asks once after a finished game and once around turn 32, and there is always a button in the menu. It only opens the form in the browser, with a line such as "Lost, Standard, turn 41" filled in where the player can see it. With `form` empty, none of this shows.
