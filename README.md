# SHIFTBEAT

A 4-key rhythm game that runs in the browser, where the board won't sit still.
브라우저에서 바로 하는 4키 리듬게임. 판이 가만히 안 있음.

- **Play / 플레이:** https://sharket1111.github.io/shiftbeat/ (EN / 한국어 button in the top right; `#en` or `#ko` at the end of the address picks one)
- **Keys / 조작:** D F J K on PC, tap the lanes on a phone. Esc pauses.

## Features / 기능

- 5 difficulties with a Lv number. Easy to Hard are playable with two fingers; Extreme and Master force every modifier on.
- Modifiers: hold notes, lane shuffle, echo notes, gravity flip, lane merge, radial mode, bounce notes.
- Load your own music: the beat (including mid-song BPM changes) is analyzed in the browser and a chart is built automatically. You can edit the BPM by hand. Files never leave your device.
- Autoplay: the game plays itself, judgments show AUTO and nothing is saved.
- Recent songs keep their charts and records. Customize note colors, shapes (including your own photo), hit sounds, background and the judgment line, with 3 save slots.

## Files

- `index.html`: the game, one self-contained file with both languages (built).
- `src/game.ko.html`: the source (Korean). Edit this one.
- `tools/build_en.py`: builds it: `python3 tools/build_en.py src/game.ko.html /tmp/en.html index.html`. It stops if any Korean text has no English yet.
