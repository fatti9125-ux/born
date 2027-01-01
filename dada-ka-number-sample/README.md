# दादा का नंबर (Dada Ka Number): 2-minute film, parts 1 and 2

`dada-ka-number.mp4`: 1920×1080, 30 fps, about 2:05. It uses the supplied voiceover from 0:00 to 2:01, with every word unchanged, and ends on the cliffhanger "वह किसी और को दे दिया जाता है".

**Pauses changed for tension:** +1.5 s where the phone rings and is picked up, +0.8 s before "नहीं". Six short pauses were trimmed by about 0.2 s each.

| Film time | Shots |
|---|---|
| 0:00 | Clock reaching nine; Dadi dials; "दादा" on the screen; the garlanded photo, whose eyes move |
| 0:11 | Dadi listens to the recording; talks to Dada on the bed; puts the phone down and sleeps |
| 0:25 | The boy lies awake; that night the phone rings; a hand picks it up in the dark |
| 0:35 | "सुनो जी?"; the hooded stranger breathes; "खाना खाया तुमने?"; "नहीं" |
| 0:44 | Flashback: Dada's bad knees, the long hallway, four rings; Dadi counts on her fingers; "हाँ, बोलो" |
| 1:04 | The empty chair; the charging phone; four rings inside the wardrobe; the night they stop |
| 1:27 | Dadi asks; Papa lies; the hospital bill; the recharge struck off the list |
| 1:53 | The dead phone; a stranger's hand and a SIM card; one ring; click; title |

## How it was made
- **Pictures:** drawn by an open AI image model (Z-Image-Turbo, Apache 2.0) from `source/picture-prompts.json`. Second poses were made by redrawing only part of a picture, so the character stays the same.
- **Animation:** `source/rig2.py` bends each cut-out like a puppet: head turn and tilt, gaze, brows, jaw, breathing, hands, cloth, and a walk with legs and cane. `source/shots2.py` holds the 35 shots. Mouth shapes are chosen from the loudness and brightness of the voice and held 3 frames.
- **Sound and music:** generated in code (`source/audio2.py`) and mixed to about −14 LUFS: clock, keypad, ring, breathing, heartbeat, music box, drones, hits, market, pen, SIM click.
- **Fonts:** Rozha One and Kalam (open licence).

The scripts need the model files and the voiceover, which are not stored here. Check each model's licence before commercial release. YouTube may ask you to disclose AI-made pictures.

## Known limits
- The amounts on the bill and in the notebook are invented.
- Dadi's spectacles, hair and phone differ slightly between some pictures.
