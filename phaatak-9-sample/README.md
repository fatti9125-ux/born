# फाटक नंबर 9 (Gate Number 9): 40-second sample

`phaatak-9-sample.mp4`: 1920×1080, 30 fps, 40.0 seconds, Hindi voices. An original story with original characters. The methods come from `horror-video-analysis/ANALYSIS.md`; no character, artwork or plot was copied.

| Time | Shot | Line |
|---|---|---|
| 0:00 | Railway crossing in fog | रात के दो बजे। फाटक नंबर नौ। |
| 0:04 | Devraj in his cabin | चौकीदार देवराज को बस एक नियम बताया गया था। |
| 0:08 | The rule board | दो बजे के बाद, फाटक किसी के लिए मत खोलना। |
| 0:11.6 | Three knocks; a woman rises at the window | |
| 0:13.4 | The woman | भैया, फाटक खोल दो। मेरी बच्ची उस पार है। |
| 0:17.4 | Devraj lifts the phone | देवराज ने घबराकर स्टेशन फ़ोन लगाया। |
| 0:20.7 | Close-up | साहब! मैं देवराज! यहाँ बाहर कोई औरत खड़ी है! |
| 0:24.2 | Crash zoom | कौन देवराज? वो तो दस साल पहले… |
| 0:26.6 | His own photo, with a garland | …उसी फाटक पर मर गया था। |
| 0:29.3 | The phone line was cut all along | (silence, heartbeat) |
| 0:31 | Devraj's face turns to ash | |
| 0:32.9 | The woman, with train light behind | अब तो खोल दो भैया। हमारी ट्रेन आ गई। |
| 0:36.4 | The gate rises; three figures walk away | और उस रात, फाटक अपने आप खुल गया। |

## How it was made
- **Pictures:** drawn by an open AI image model (Z-Image-Turbo) from the prompts in `source/picture-prompts.json`, enlarged with Real-ESRGAN.
- **Animation:** code (`source/film.py`, `source/shots.py`): cut-out characters, mouth drawings held 3 frames and chosen from the voice audio, 9-frame blinks, slow pushes, crash zooms, fog, light, and a rising gate.
- **Voices:** computer voices from Kokoro (Apache 2.0), with the narrator and station master deepened (`source/voices.py`).
- **Sound and music:** generated in code (`source/audio.py`), mixed to about −14 LUFS.
- **Fonts:** Rozha One and Kalam (open licence).

The scripts need the model files, which are not stored here. Check each model's and voice's licence before commercial release.

## Known limits
- Devraj's hair and muffler differ a little between the phone picture and the front pictures.
- The voices are clear but less emotional than real actors.
