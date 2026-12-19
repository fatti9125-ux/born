# Sample: "What If You Were Born as the Evil Queen?"

`evil-queen-sample.mp4`: a 90-second test video (1280×720, 24 fps, stereo, mixed to −14 LUFS) covering the **cold open and the first part of the Prologue** of the Episode 1 script, word for word.

## What's in it

| Time | Script line | Shot |
|---|---|---|
| 0:00 | "…you'd eat what you think is a little girl." | Long empty table, one covered plate, three candles (no food is shown) |
| 0:04.6 | "Then cross seven mountains…" / "Three times." | Seven felt mountain ridges, a tiny cloaked walker, three red-thread tally marks |
| 0:09.4 | "…shoes made of red-hot iron." | Two glowing iron shoes, rising embers, tongs come down |
| 0:13.5 | "And the one who sends you there? It never lies to you." | Pewter oval mirror; breath fog spells *"I cannot lie."* |
| 0:18.3 | "But that comes later." | Black, with silence |
| 0:20.3 | "Today, you're a baby. No crown. No castle. No teeth." | Grumpy baby with copper tuft and red thread; toy crown greys out, block castle falls, toothless gums |
| 0:26.6 | *Card:* PROLOGUE · The Good Girl | |
| 0:28.9 | "The Brothers Grimm wrote down every terrible thing…" | Old book, page flips, tag "◆ KINDER- UND HAUSMÄRCHEN · 1812"; blank lines "Her name — / Her parents — / Her childhood —" |
| 0:39 | "So your childhood? We imagined it." | Dotted pencil sketch draws itself, tags "IMAGINED FOR THIS EPISODE" → "FROM HERE ON: THE GRIMM TEXT" |
| 0:44.3 | "You grow up in a cold stone house." | Snowy stone house, one lit window |
| 0:46.6 | "Your mother has one plan for you. Marry a king." | Mother's grey gown and tape measure, face never shown; her oversized hands raise a crown; label "YOUR MOTHER" |
| 0:50.3 | "She laces up your dress… 'Stand still.'" | From behind: copper braids, back laces pulled tighter by her hands |
| 0:57.8 | "A hundred strokes. If you cry, she starts again." | Comb strokes by candlelight; counter runs to 100, then snaps back to a red "1" as a tear falls |
| 1:04 | "You learn to dance…" | The girl spins; her giant shadow dances on the wall (sets up the wedding shot) |
| 1:08 | "She eats the white side. You get the red." | Two-coloured apple cut in half; mother takes the white half, the red half lands in your palm (red thread on the wrist) |
| 1:15.6 | "The laces. The comb. The apple. The dancing. Remember all four." | Four objects lit one by one and labelled, joined by a red thread |
| 1:23 | *Card:* CHAPTER I · The Second Wife | |
| 1:26 | *End card:* sample title | |

## How it was made
- **Picture:** real-time 3D in the browser (three.js), with felt, carved-wood and stone textures generated in code, candle lighting and soft shadows. Character motion is stepped at 12 fps ("on twos") while the camera moves at the full 24 fps, the trick measured in the Titus analysis. Text overlays use IM Fell English and Cormorant (free fonts).
- **Voice:** the Piper text-to-speech voice `en_US-ryan-high` (open source), one file per line, with small EQ, compression and room. It's a placeholder: swap in a human narrator for the real episode.
- **Music and SFX:** all generated in code (`source/audio.py`): low drone and boom hits for the cold open, a music-box lullaby for the baby, a soft D-minor pad under the childhood scenes, plus fire crackle, tongs, page flips, wind, lace creaks, comb strokes, footsteps and an apple chop. The music ducks under the voice.

## Rebuilding it
`source/` holds everything needed: `lines.json` (the voice lines), `timeline.py` (timings), `index.html` + `main.js` (scenes and overlays), `render.js` (frame capture with Playwright) and `audio.py` (music and SFX). Install three.js and the fonts with `npm i three @fontsource/im-fell-english @fontsource/im-fell-english-sc @fontsource/cormorant-garamond`, serve the folder over HTTP, render the frames, then mux them with the mixed audio in ffmpeg.

## Known limits
- This is a quick 3D placeholder look built from code primitives. A production episode would need properly modelled and rigged characters (Blender or similar) to reach the handmade storybook quality described in the pack.
- The text-to-speech narration reads at about 158 words a minute including pauses, but it has less drama than a human narrator.
