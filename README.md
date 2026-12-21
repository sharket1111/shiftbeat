# SHIFTBEAT

A 4-key rhythm game that runs in the browser, where the board won't sit still.
브라우저에서 바로 하는 4키 리듬게임. 판이 가만히 안 있음.

- **Play / 플레이:** https://sharket1111.github.io/shiftbeat/ (EN / 한국어 button in the top right; `#en` or `#ko` at the end of the address picks one)
- **Keys / 조작:** D F J K on PC plus Space for flick notes (all changeable), tap the lanes on a phone and swipe for flicks. Esc pauses.

## Features / 기능

- 5 difficulties with a Lv number. Easy to Hard are playable with two fingers; Extreme and Master start with every modifier on.
- Score multiplier: each modifier you keep on adds to it (hold +5%, shuffle +10%, echo +5%, gravity flip +10%, merge +5%, flick +5%, radial +15%). Online rankings are per song and difficulty and compare the multiplied score.
- Modifiers: hold notes, lane shuffle (notes slide into other lanes past an orange line; the judgment line stays put), echo notes, gravity flip, lane merge, flick notes (hit, then swipe, or press the flick key).
- Radial mode (whole song): notes fly into a center circle from 4 directions, at any difficulty.
- PC key settings: rebind the 4 lane keys and the flick key.
- Online: sign in with Google (top right, Firebase) and your best score goes on an online ranking. Rankings exist for the demo song and for shared charts only.
- Shared charts: upload a song's charts (all five difficulties, BPM and sections, never the music file) and others who have the same song file can download them and compete on the same ranking. Only the nickname you set is shown. Security rules are in `firestore.rules`.
- Live battle: the host makes a room with a 6-character code, friends join, everyone starts the same notes together and sees each other's scores live (needs Google sign-in).
- Song files (.shiftbeat.zip): save a song with its charts and settings and send it to a friend, so their notes are identical.
- Load your own music: the beat (including mid-song BPM changes) is analyzed in the browser and a chart is built automatically. You can edit the BPM by hand. Files never leave your device.
- Autoplay: the game plays itself, judgments show AUTO and nothing is saved.
- Mark sections while listening: climax (lane merge + a few more notes), rest sections (far fewer notes), BPM changes, and where shuffle, echo and gravity flip happen.
- Load a video file as a song: the chart comes from its audio and the video plays as the background. You can also add a background video to any song.
- Hit sounds: 3 synthesized presets, 2 key sounds, or upload your own short sound.
- Recent songs keep their charts and records. Customize note colors, shapes (including your own photo), hit sounds, background and the judgment line, with 3 save slots.

## Files

- `index.html`: the game, one self-contained file with both languages (built).
- `src/game.ko.html`: the source (Korean). Edit this one.
- `tools/build_en.py`: builds it: `python3 tools/build_en.py src/game.ko.html /tmp/en.html index.html`. It stops if any Korean text has no English yet.
