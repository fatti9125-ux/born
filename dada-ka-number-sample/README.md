# दादा का नंबर (Dada Ka Number): 2-minute film, parts 1 and 2, version 2

`dada-ka-number.mp4`: 1920×1080, 30 fps, about 2:05. It uses the supplied voiceover from 0:00 to 2:01, with every word unchanged, and ends on the cliffhanger "वह किसी और को दे दिया जाता है".

## What changed from version 1
- **Real motion.** The character shots are no longer still pictures being moved. An open video model draws every in-between, so legs step, arms lift, cloth swings and mouths open.
- **One Dadi, one Dada.** Each has one master drawing (`art/M_dadi.png`, `art/M_dada.png`) and their scenes were redrawn from it. The portrait on the wall is the same Dada.
- **Buttons are pressed.** In the keypad close-ups the finger travels to each key, the key sinks and lights, the digit appears and the beep lands on that frame.
- **The ring.** The phone is low in Dadi's hands while it rings. She flinches, the call is answered, and only then does she lift it to her ear.
- **The stranger is never shown.** "दूसरी तरफ कोई साँस ले रहा था" is Dadi's face in the dark and the sound of breathing. The ending shows only a hand and a SIM card.

## How it was made
| Step | Tool | Licence |
|---|---|---|
| Character scenes from the master drawings | FLUX.2-klein-4B | Apache 2.0 |
| Object shots kept from version 1 (clock, wardrobe, notebook, counting hand) | Z-Image-Turbo | Apache 2.0 |
| Motion, 24 drawings a second | [Wan2.2-TI2V-5B-Turbo](https://github.com/quanhaol/Wan2.2-TI2V-5B-Turbo), based on [Wan2.2](https://github.com/Wan-Video/Wan2.2) | Apache 2.0 |
| Frame decoding | [taehv](https://github.com/madebyollin/taehv) | MIT |
| Enlarging to 1920 | [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) (animevideov3) | BSD-3 |
| Key presses, screens, titles, sound effects, music | code in `source/` | |
| Fonts | Rozha One, Kalam | open licence |

`source/m1.py` is the action list: start picture, end picture, length and action for each clip. `source/shots3.py`, `shots2b.py` and `phonecu.py` are the shots, and `audio3.py` is the soundtrack. The scripts need the model files and the voiceover, which are not stored here. Check each model's licence before commercial release. YouTube may ask you to disclose AI-made pictures.

## Known limits
- The amounts in the notebook are invented, and the small print on the hospital bill is not real text.
- Fine details such as fingers and teeth can shimmer for a few frames inside moving shots.
