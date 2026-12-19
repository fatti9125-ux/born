# "Live Demetrian Titus's Entire Life in 14 Minutes": Deep Video Analysis

Source file: `Live Demetrian Titus's Entire Life in 14 Minutes.mp4` (channel watermark **@borninlore**, "Born in Lore")

How this was analysed: I sampled one frame every 2 s (440 frames, in `contact-sheets/`), pulled full-resolution frames at every text, UI and transition moment (`frames/`), ran cut and black-frame detection, measured frame-to-frame differences to work out animation timing, and measured loudness, spectrograms and stereo width. I transcribed the narration with Whisper. It is in **Indonesian**, detected with 99% confidence. The raw transcript is in `transcript-indonesian-raw.txt`. The English renderings below are my translations of it. A few proper nouns are machine-transcribed and may be misspelled, and I flag those where it matters.

---

## 1. Technical specs

| Property | Value | What it tells you |
|---|---|---|
| Duration | 14:40.6 (880.6 s) | "14 Minutes" in the title is honest: about 14:23 of story plus a 17 s end card |
| Video | H.264, 1280×720, **24 fps** | Cinema frame rate, chosen to match animation timing |
| Video bitrate | ~301 kb/s | Very low: this is a YouTube re-download (file tagged "ISO Media file produced by Google Inc."), so gradients band and dark scenes block |
| Audio | AAC stereo 44.1 kHz, 128 kb/s | Standard YouTube audio, low-passed at ~16.6 kHz |
| Integrated loudness | **−14.0 LUFS** | Exactly YouTube's normalisation target, so it was mastered for YouTube |
| True peak | −1.5 dBTP | Safe limiter ceiling |
| Loudness range (LRA) | **2.8 LU** | Extremely compressed and consistent, like a podcast or narration-first mix. There are almost no quiet/loud dynamics |
| Stereo | Side channel ~17 dB under mid | Mostly centred (mono voice-over), with modest stereo width from music and SFX |

---

## 2. Format and storytelling engine

**Format:** a "born as" life simulation. The whole script is in the **second person**: *"Kalau kamu terlahir sebagai Demetrian Titus…"* ("If you were born as Demetrian Titus…"). The viewer is Titus from crib to Warden of Ultramar. The title's "Live … Entire Life" and the end card's "subscribe for the next life" sell the same idea: each video is a new life.

**Structure (prologue + 9 chapters + mid-roll ask + end card):**

| # | Time | Chapter card title | Story content |
|---|---|---|---|
| Cold open | 0:00–0:17 | *(none)* | Flash-forward teaser: saves a world from a million orks; reward is a century frozen in a cell; goes into hell and kills a sorcerer with the relic that ruined him; "the man who reported you, watching you… skull mask" |
| Prologue | 0:17–1:52 | *(none)* | Baby on Tarentus, fearless angry child, war comes, the "Move aside, old man!" meeting with Metaurus, recruitment, 19 organs, the black carapace |
| I | 1:52 | **It Should Kill You** | 50 years later, 2nd Company. A sorcerer's dying blast should have killed him but doesn't, and his brothers start whispering |
| II | 2:42 | **His Captain's Shadow** | Tyranids hit Macragge and a whole company is lost. Captain Trajan trusts him, Aeldari take Leandros, Trajan dies, Calgar makes Titus captain ("Remember that name") |
| III | 3:57 | **Crown of Miracles** | Graia, the Titan forge world, a million orks, Leandros quoting the Codex, the Inquisitor and the power source. "It should have killed you. Again, it didn't." |
| IV | 5:00 | **Heretic** | The Inquisitor was a daemon host and Nemeroth's plan is revealed. His oldest friend is killed. Leandros reports him and he surrenders to the Inquisition: "The Codex is a set of rules… and you failed." |
| (mid-roll) | 6:38–6:56 | *(UI overlays)* | "Let's pause" CTA: comments, membership, like/subscribe |
| V | 6:56 | **No One** | 100 years in a stasis cell, the corrupt inquisitor, rescue, the Deathwatch, he scrapes off his heraldry and takes the name "Nullus" (*no one*) |
| VI | 8:25 | **Rebuilt** | Rift splits the galaxy, Guilliman returns, Primaris. Tyranid jungle world (*Space Marine 2*), a carnifex nearly kills him and he is made Primaris without being asked |
| VII | 9:52 | **The Relic Returns** | Demoted to lieutenant, Gadriel and Chairon, the Mechanicus project rebuilt the Graia power source, Thousand Sons, the astropath, the funeral moon |
| VIII | 11:32 | **Into the Warp** | Necron tomb, obelisk, Lord of Change, into the Warp, turning the relic on the sorcerer, the Laurels of Victory, **the Chaplain unmasks as Leandros** |
| IX | 12:52 | **Not Yet, Old Man** | Suicide mission with Metaurus, the fear-sorceress, "Die well, brothers" / "Not yet, old man", Acheran and Chairon's last stand, captain again, Warden of 500 worlds |
| End | 14:20–14:40 | End card | "Would you still die for their colors?" |

**Chapter rhythm:** chapters run about 50–100 s (I: 50 s, II: 75 s, III: 63 s, IV: 116 s, V: 89 s, VI: 87 s, VII: 100 s, VIII: 80 s, IX: 88 s). The prologue is the longest unbroken block (95 s), because it has to earn emotional investment in the child.

### Writing techniques that drive retention

1. **Flash-forward cold open.** Three "spoilers" are each paired with a striking image (warp realm, stasis counter, skull mask). Each is a question the video promises to answer.
2. **Refrain.** *"Harusnya itu membunuhmu. Ternyata, enggak."* ("It should have killed you. It didn't.") appears at 2:27 and again at 4:55 as *"Lagi-lagi, enggak"* ("Again, no"). It also becomes Chapter I's title.
3. **Planted and paid-off callbacks.** The video is built on these:
   - 0:57 *"Minggir, Pak Tua!"* ("Move aside, old man!") pays off at 13:39 as *"Belum, Pak Tua"* ("Not yet, old man"), the Chapter IX title. It's the same old man, Metaurus, and the line is inverted from defiance into loyalty.
   - 0:48 the child **drags a giant sword** pays off at 13:26: *"The same sword you once dragged across the battlefield."* The 0:48 shot is literally re-cut in at 13:28.
   - 0:37 *"rasa takut kamu gak kenal"* ("you never knew fear") pays off at 14:02–14:11 as the answer to the central mystery: Chaos could never take him because there was no fear in him, *"the only thing you ever feared was failure"* (itself planted at 9:26, *"Aku takut gagal"*).
   - 3:54 *"Ingat baik-baik nama itu"* ("Remember that name well", about Leandros) pays off at 12:42–12:44 when the Chaplain removes his skull helm and is Leandros. The cold open (0:13–0:16) teased this exact image.
   - 0:00 and 14:02 **bookend** on the same composition: a close-up of Titus holding his combat knife.
4. **Short punchy sentences.** Many lines are 1–3 words ("Dia tewas." / "Begitu saja." / "Lagi."), timed to cuts. Voice-over onsets land every ~1.5–2.5 s across the whole video (more than 1,200 detected onset spikes).
5. **A moral question to end on,** turned into an engagement prompt: *"Your own side froze you for a century. Would you still die for their colors?"* This is the end card's headline.
6. **Casual Indonesian register** (*gak, nggak, enggak, Pak Tua, imut*) mixed with English 40K terms (*space marine, Codex Astartes, Primaris, Deathwatch, Lord of Change*). The tone is friendly storyteller, not dry lore reader.

---

## 3. Art direction and animation technique

### The overall look: a 2.5D hybrid
- **Environments are 3D**, low-poly with flat/toon shading, a hand-painted texture feel and **ink-style outlines** on characters. Lighting is real 3D (volumetric spotlight cones in the apothecarion at 1:30 and 7:50, bloom, fog, depth of field). It sits close to the "Arcane"/"Into the Spider-Verse"-lite and indie-game toon pipelines (Blender Grease Pencil, or an Unreal/Blender toon shader).
- **Characters** are rigged models with 2D-styled faces: bold black outlines, flat cel colours, a single shadow tone, painted highlights on the power armour (white rim strokes on pauldrons) and **hand-drawn facial features** (scars, the brow studs at 0:00, stubble).
- **Two character styles in one film:** this is the most distinctive design decision.
  1. **Chibi / "ball-head" style** for childhood (0:18–1:47 and the 13:28 flashback): a giant perfectly round orange head, tiny body, angry eyebrows, blue eyes, rosy cheek. It's comedic and cute, and it makes the "fearless angry kid" read instantly.
  2. **Semi-realistic comic-book style** for adults: heavy-jawed, angular faces, 40K-accurate armour (Ultramarine blue, gold trims, skull aquilas, the Mk X Primaris silhouette later on).
  The switch is the literal visual expression of *"Bocah imut tadi, tinggal kenangan"* ("That cute kid is just a memory now", 1:47). The morph happens through a white bloom dissolve at 1:46–1:48.
- **Silhouette figures** are used for unnamed or secondary characters: the parents at 0:30 and the Aeldari at 3:20–3:26 as solid dark-brown cut-outs, and Guilliman at 13:48–13:54 as a pure black silhouette. This saves animation budget, keeps the focus on Titus and avoids having to "design" iconic characters. Ghostly versions are used for the dead (the faded figure at 13:14).

### Animation timing (measured)
- **Character animation is on twos (12 drawings per second inside 24 fps).** At 14:02 the frame-difference pattern alternates large/near-zero (≈6.0 / 0.06 / 7.4 / 0.04 …), which is the classic hand-animation cadence.
- **Camera moves run on ones (every frame, 24 fps).** The Tarentus establishing push at 0:26–0:30 changes on every frame with a smooth ease-out. Smooth camera with stepped characters is the anime/Arcane trick that makes 3D feel hand-drawn.
- **Lots of held poses.** Many shots (the 7:28 Inquisitor close-up, for example) are near-static holds with only a slow camera drift, or one change such as the eyes igniting purple at 7:30. Animation is spent where the story needs it (fights, the wing reveal, explosions) and saved everywhere else.
- Typical character acting: subtle loops (breathing, head turns), walk cycles down corridors, a few key poses per shot. Big action is often sold with **cut + VFX + pose** rather than full-body choreography: the impact flash at 5:25, the slashes at 13:24, the knockdown at 13:34.

### Colour script (each act has its own palette)
| Section | Dominant palette | Mood |
|---|---|---|
| Crib / Tarentus (0:18–0:34) | Warm ochre, sand, pale twin moons in a cream sky | Childhood, poverty, warmth |
| War comes (0:34–1:12) | Desaturated olive and grey, rain, orange fires | Violence, mud |
| Galaxy map (1:14) | Deep navy, white stars, red markers | Scale |
| Chapter halls (1:46+, 3:14, 3:38, 9:30) | **Gold and amber with royal-blue banners** | The "home" colour of the Ultramarines |
| Apothecarion / surgery | Teal-black with cyan HUD and cold spotlights | Clinical body horror |
| Sorcerer fight (2:06–2:26) | Dark violet with **magenta-purple warp light** | Chaos = purple throughout |
| Graia (3:58–6:36) | Smoggy grey-beige, black smoke plumes, industrial silhouettes | Grimdark forge world |
| Warp rift (5:08+) | Grey world sliced by **violet twisters** | Contamination |
| Inquisition cell / Deathwatch (7:10–8:22) | Purple-black, with red Inquisition armour as accent | Prison |
| Jungle world (8:28–8:48) | Murky teal-green | *Space Marine 2* homage |
| Mechanicus / hive city (10:08–10:48) | Neon **green** screens | Tech |
| Funeral moon / Necron tomb (10:54–12:06) | Lavender-blue night, tombstone field, huge pale moon | Death |
| Warp realm (0:10, 12:10–12:20) | Icy white-blue crystal islands with blown-out highlights | Unreal, heaven/hell |
| Final mission (12:54–13:38) | Monochrome **steel blue** | Sacrifice, cold |
| Finale with Guilliman (13:48–14:40) | Gold returns, warm bloom | Reward, homecoming |

The recurring colour code: **purple = Chaos/Warp, green = machine/tech, gold = home/honour, cyan = HUD/science, red = Inquisition/danger.**

---

## 4. Characters (as shown on screen, with label times)

| Character | First labelled | Design notes |
|---|---|---|
| **Demetrian Titus** (protagonist) | throughout | Chibi child, then grizzled Ultramarine with brow studs (service studs, "they count the nails on your forehead", 9:47), then Deathwatch black armour with a silver pauldron (7:58–8:22), then Primaris, then the iron halo and Warden finale |
| **Metaurus** ("Pak Tua", the old man) | 1:00 (arrow label), again 13:02 | Older Ultramarine, beard, kneels to the child. Mentor and bookend character |
| **Captain Trajan** | 3:10 | Seen in sunset on the walls with a **"V" banner** (2nd Company) |
| **Aeldari** | 3:22, 3:24 | Faceless dark silhouettes |
| **Leandros** | 3:26, 4:26, 5:58 | Young Ultramarine, later revealed as the skull-helmed Chaplain (12:42) |
| **Marneus Calgar** | 3:42 | Chapter Master at the altar |
| **Sidonus** | 4:26 | Squadmate on Graia (with Leandros) |
| **Inquisitor Drogan** | 4:38 | Shown only as a **green hologram** |
| Titan "Invictus" | 5:26 | Blocky Titan firing a white-hot beam |
| **Nemeroth** | 5:18, 5:20 | Chaos sorcerer in Ultramarine-like armour with a purple cloak and a trident staff |
| **Inquisitor Thrax** | 6:14 | Red greatcoat, white hair |
| **2nd Lt. Mira** | 6:22 | Imperial Guard officer, green uniform |
| Red Inquisition retinue | 7:34 | Red armoured troops viewing the frozen Titus in stasis tubes |
| Hooded scribe | 7:40 | Seals the "WATCHER KEEP" document with red wax |
| **Chaplain** (skull helm) | 9:12 (labelled "CHAPLAIN") | Red-eyed skull helmet, black armour, gold rosarius. Same image as the cold open |
| **Acheran** | 9:34, 9:36, 13:42 | Squadmate |
| **Gadriel** | 9:40 | Sergeant who aims a gun at Titus (10:39) |
| **Chairon** ("si pendiam", the silent one) | 9:42, 13:42 | Heavy bolter, "frozen 10,000 years" |
| Tech-priest / astropath | 10:34–10:42 | Hooded, faceless, ghostly white glow when possessed |
| Lord of Change | 11:44 | Huge bird daemon with blue-red wings |
| **Guilliman** | 13:54 | Silhouette only, on a golden throne |
| Titus as **"WARDEN OF ULTRAMAR"** | 14:00 | Final label, iron halo behind his head |

**Labelling system:** a white bold uppercase name with a dark outline, plus a **hand-drawn curved white arrow** pointing at the character. Labels appear just before the voice-over says the name and hold about 2–4 s. It's the "annotation" look from explainer channels, and it works as a cheap but very effective way to teach a big cast.

---

## 5. Camera language

The camera is fully 3D, which allows dolly-like moves rather than the 2D pans of typical explainers.

| Shot type / move | Examples | Purpose |
|---|---|---|
| **Extreme wide establishing**, slow push or drift | Tarentus 0:24, Graia skyline 4:04, hive city 10:08, funeral moon 10:54 | Places each new world. Usually paired with the world's name in the voice-over |
| **Symmetrical one-point-perspective corridor** | Fortress halls 1:20, 1:54–2:04, 9:38; black corridor 2:34; laser corridor 11:34 | Signature shot. Characters walk toward or away from camera down a vanishing point: institution, destiny, rank |
| **Low-angle hero shot** | Titus with sword 0:00 / 14:02, Calgar 3:42, Primaris reveal 9:26–9:28 | Power, promotion |
| **High angle looking down** | Ritual chamber 2:52, Titus lying hurt 13:34 | Vulnerability |
| **Over-the-shoulder / foreground framing** | Child vs. Metaurus 1:04–1:12 (huge out-of-focus kid head in foreground), Titus vs. Ultramar map 13:56 | Relationship, scale contrast |
| **POV / subjective** | Sorcerer silhouette from the ground at 2:26; the knife-blade reflection at 0:02, 0:08, 0:14 | Disorientation |
| **Close-up "talking head"** with a slow push-in | Thrax 7:28, the Chaplain 9:14, Titus 14:02–14:16 | Revelation beats |
| **Space shots with orbital framing** | Tyranid hive ship vs. planet 2:44–2:50, red Mars-like Graia 4:14, asteroid prison 6:58 | Chapter-scale context |
| **Push-in through a hologram / HUD** | 19-organ scan 1:30–1:44, Mechanicus screen 10:16–10:18 | "Inside the data" moments |
| **Depth of field / focus pull** | 6:28–6:36 (background blurred behind Titus), 14:18–14:22 rack-defocus to the end card | Draws the eye, eases into the outro |
| **Static lock-off** | Chapter cards, UI scenes, the 0:18 crib | Calm before a beat |

The camera almost never shakes. Impact is sold through **flash frames and VFX** instead of handheld movement.

---

## 6. Editing, pacing and transitions

- **Shot count:** cut detection at a sensitive threshold found ~254 visual changes (this includes flashes and big VFX), so roughly **200–230 real shots** and an **average shot length of ~3.5–4 s**. Shots follow the voice-over sentence by sentence, usually one image per line.
- **Hard cuts** dominate, and most land on voice-over phrase starts.
- **Chapter-card transition grammar** (measured, and identical every time): picture, then ~0.35–0.6 s fade to black, then the chapter card holds ~1.2 s, then ~0.5 s black, then the next scene. Chapter IV, V, VI and VIII cards measure as one ~2.2 s black block (the dim card text falls under the detector's black threshold). The clockwork consistency reads as "a book turning a page".
- **Knife-blade wipe** (0:02, 0:08, 0:14 in the cold open): a giant diagonal combat-knife blade sweeps across frame with the next scene **reflected or visible inside the steel**. It's a custom match-transition built from the hero prop.
- **White flash / bloom dissolves**: kid to adult (1:46–1:48), warp gate (12:06–12:08), the sorceress's blast (13:16–13:18). These are used for transformations and time jumps.
- **Ghosted cross-dissolves**: during 2:06 a purple ghosting overlaps two shots. At 13:12–13:14 a dark ghost figure dissolves in.
- **Dip to black for a shocking line**: a hard silence plus black at 0:14.7–0:15.4 (before the skull reveal) and 8:24–8:26.
- **Flashback insert**: 13:28 re-uses the 0:48 child-with-sword shot, about 1 s long, as the voice-over says "the same sword…".
- **Counters as transitions**: the "0 YEARS / 3 YEARS / 26 YEARS / 96 YEARS" counter (7:04–7:18) compresses a century into about 14 s, with **red slash marks crossing out icons** on the wall (a cell-tally motif).
- **Map as a progress bar**: the Ultramar map counter climbs **66 / 500 → 460 / 500** (13:56–13:58) as glowing connection lines spread across the systems.

---

## 7. GFX / VFX inventory

| Effect | Where | Notes |
|---|---|---|
| Rain (streaked line particles), smoke plumes (stylised puffy 2D-like volumes), embers and fire | 0:42–1:12, Graia throughout | Smoke is drawn as soft-edged dark cartoon clouds, not simulation |
| Lightning bolt (2D drawn, white) | 0:38 behind the angry child | Comic emphasis, "fearless" |
| **Galaxy disk** with red markers and dotted orbit rings | 1:14–1:18 (with "THE IMPERIUM" title), 8:06–8:08 | At 8:08 a **magenta warp rift slashes across the galaxy** (the Great Rift) |
| **Holographic HUD**: corner brackets, wireframe torso, heart icons, "19 NEW ORGANS" | 1:30–1:44 | Cyan line art, then the torso fills with blue armour (black carapace) |
| Purple warp glow / spell beam / shockwave | 2:06–2:26 | Purple stained-glass windows, a white-hot portal, a silhouette outline glow at 2:26 (the soul leaving) |
| Tyranid ships firing streaks | 2:46–2:50 | White dash particles streaking toward the planet |
| Titan beam | 5:06–5:08, 5:24–5:28 | Thick white-violet laser with bloom; **screen-wide flash** at ~5:25.8 (frame-difference spike of 31, then decay) |
| **Warp twisters** | 5:10–5:56 | Vertical twisting purple vortex columns, the motif of Chaos breaking in |
| Psychic / energy swirl | 4:50–4:52 | Spiralling white-purple light ribbons around Titus (the power source explodes in his hand) |
| Melee slash trails | 5:34 (white arc), 13:24 (icy blue crystalline slash) | Single-frame smears plus glow |
| Blue crystals | 5:58 | Warp-crystal shards around Leandros |
| Stasis / psychic interrogation rings | 7:10 (purple lightning rings around Titus) | |
| Stasis tubes with frost | 7:34–7:38 | Frosted glass, misty volumetrics |
| Green Mechanicus screens and UI | 10:10–10:22 | Data bars, and a gold laurel ring around a cyan relic icon (10:18) |
| Laser grid / scan lines | 11:18–11:30 (white laser bars, rotating ring around the relic), 11:34 (green laser corridor) | |
| Necron obelisk with **cyan beam network** | 11:40–11:58 | Beams linking pylons, and a purple crystal warp tear |
| Warp portals | 11:56–12:00 | Magenta spiral portals spawning enemies |
| Warp realm | 0:10, 12:10–12:20 | Floating crystal islands, light shafts, god-ray burst at 12:18 |
| Halo / iron halo | 14:00+ | Gold spiked ring with the Ultramarine "U" sigil behind Titus |
| White-out flash | 12:08, 13:18 | Full-frame white with vignette |

---

## 8. On-screen text and typography (complete list)

**Typefaces** (my identification from the frames, not confirmed):
- Chapter titles and the end-card headline: a **rounded blackletter / gothic display face** (close to *Pirata One*), white with a soft warm glow.
- "CHAPTER I…IX" overline: a **cream/gold serif in widely tracked small caps**.
- Channel handle **"@borninlore"**: an italic old-style serif with the red wax-seal "B" logo.
- UI pop-ups: a serif title (gold) with a humanist sans body.
- Character labels: a bold uppercase sans with a dark stroke and hand-drawn arrows.

**Every text element:**

| Time | Text | Style |
|---|---|---|
| 0:06 | "17 YEARS" | Dark slate plaque, serif caps (stasis counter teaser) |
| 0:26 | "TARENTUS" | Small spaced serif caps, lower-left, fades in |
| 0:48 | "◆ SECRET LEVEL (2024)" | **Source tag**: dark rounded pill, thin gold outline, gold diamond bullet, tracked serif caps, lower-left |
| 1:00 | "METAURUS" | Label + arrow |
| 1:16 | "THE IMPERIUM" | Large spaced serif caps over the galaxy, bottom-centre |
| 1:26 | "◆ WHITE DWARF 498" | Source tag (the magazine issue the lore comes from) |
| 1:32 | "19 / NEW ORGANS" | Cyan HUD numerals |
| 1:52 | "CHAPTER I / It Should Kill You / @borninlore" | Chapter card |
| 2:06 | "◆ SPACE MARINE (2011)" | Source tag |
| 2:34–2:40 | Parchment scroll unrolls (top-right): "Born in Lore / subscribe for the next life", then "ring the bell" + bell icon + a red stamped "SUBSCRIBED" | Animated subscribe reminder in the channel's parchment-and-wax-seal style |
| 2:42 | "CHAPTER II / His Captain's Shadow" | Chapter card |
| 2:46 | "TYRANIDS" | Label |
| 3:10 | "CAPTAIN TRAJAN" | Label |
| 3:22, 3:24 | "AELDARI" | Label |
| 3:26 | "LEANDROS" | Label |
| 3:42 | "MARNEUS CALGAR" | Label |
| 3:57 | "CHAPTER III / Crown of Miracles" | Chapter card |
| 4:26 | "SIDONUS", "LEANDROS" | Double label |
| 4:38 | "INQUISITOR DROGAN" | Label |
| 5:00 | "CHAPTER IV / Heretic" | Chapter card |
| 5:18 | "NEMEROTH" | Label |
| 5:26 | "TITAN INVICTUS" | Label |
| 5:58 | "LEANDROS" | Label |
| 6:14 | "INQUISITOR THRAX" | Label |
| 6:22 | "2ND LT. MIRA" | Label |
| 6:38–6:44 | Comment-section mock-up: **"Which character should be born next?"**, "Add a comment…" with a blinking cursor, then rows typing in: "@borninlore ✓ follow for the next life [📌 Pinned]", "Hollow Knight · Hollow Knight ♥1.2K", "Leon Kennedy · Resident Evil ♥488", reply "@borninlore ✓ don't forget to follow [creator]" | Dark UI card, gold border |
| 6:46–6:54 | Checklist card: **"Keep the lore going"**, ☐→☑ "Become a channel member", tiers "Lore Keeper $2.99 / month" and "Lore Legend $9.99 / month", "Members-only posts every month · Tap JOIN next to Subscribe", then ☑ "Like the video", ☑ "Subscribe" | Boxes tick in time with the voice-over |
| 6:56 | "CHAPTER V / No One" | Chapter card |
| 7:04 | "0 YEARS" | Counter plaque |
| 7:12–7:18 | "3 YEARS" → "26 YEARS" → "96 YEARS" | Counter, tilted plaque, with red slash marks |
| 7:42 | "WATCHER KEEP" (header on a parchment), red wax seal | Diegetic prop |
| 8:25 | "CHAPTER VI / Rebuilt" | Chapter card |
| 8:28 | "◆ SPACE MARINE 2 (2024)" | Source tag |
| 9:12 | "CHAPLAIN" | Label |
| 9:34, 9:36 | "ACHERAN" | Label |
| 9:40 | "GADRIEL" | Label |
| 9:42 | "CHAIRON" | Label |
| 9:52 | "CHAPTER VII / The Relic Returns" | Chapter card |
| 11:32 | "CHAPTER VIII / Into the Warp" | Chapter card |
| 12:52 | "CHAPTER IX / Not Yet, Old Man" | Chapter card |
| 12:54–12:58 | "◆ SECRET LEVEL (2024)" + Instagram follow card: "@borninlore · on Instagram [Follow]" → "[Following ✓]", "Don't miss the next life." | Social cross-promo |
| 13:02 | "METAURUS" | Label |
| 13:32 | **"DIE WELL, BROTHERS."** | Subtitle-style quote in spaced serif caps with quotation marks, bottom-centre |
| 13:40 | "◆ 500 WORLDS: TITUS (20…)" (year cut off) | Source tag |
| 13:42, 13:44 | "ACHERAN", "CHAIRON" (double label on two tiny figures) | Label |
| 13:54 | "GUILLIMAN" | Label |
| 13:56 | "ULTRAMAR", "66 / 500" → "460 / 500" | Holographic map UI |
| 14:00 | "WARDEN OF ULTRAMAR" | Label |
| 14:24–14:40 | End card: **"Would you still / die for their colors?"** (blackletter with an underline swash), "Who should be born next? / Tell me in the comments." (italic serif), "the next life" above a **dashed placeholder box** (YouTube end-screen video slot), wax-seal "B" + "subscribe" (end-screen subscribe slot), "@borninlore · YouTube · Instagram". Footer disclaimer: *"Unofficial fan-made story. Not affiliated with or endorsed by Games Workshop, Saber Interactive or Focus Entertainment."* | Titus stands right-of-frame in a soft-focus golden hall |

**Watermark:** "B @borninlore" (small, semi-transparent) is present on almost every frame. It **changes corner between shots** (top-left, top-right, bottom-right), which makes cropping or re-uploading harder and keeps it from covering the action.

**Source tags** cite each lore source as it's used: *Secret Level* (2024), *White Dwarf 498*, *Space Marine* (2011), *Space Marine 2* (2024), *500 Worlds: Titus*. This builds credibility with lore-savvy viewers.

---

## 9. Sound: voice-over, music and SFX

### Voice-over
- **Language: Indonesian.** A single **adult male narrator** in a deep register (fundamental energy sits low in the spectrogram, with clear formants up to ~3 kHz). The delivery is intimate storytelling, with short pauses between sentences.
- **Continuous coverage:** narration runs from 0:00 to ~14:22.3 with almost no gaps longer than ~1 s. The only real breathing room is at the chapter cards and the 0:14.7 dramatic silence.
- **Mix position:** voice-over is centred and dominant, and the music bed sits roughly **25–30 dB under the voice** in pauses. RMS holds at about −17 dBFS for every 10-second window (extremely steady). The narration is clearly compressed and levelled.
- **One quoted line in English-style phrasing** is subtitled on screen ("DIE WELL, BROTHERS.", spoken as *"Mati dengan terhormat, saudara-saudara"*). It's the only dialogue line that gets a text treatment.

### Music
- A **continuous underscore** with strong **sub-bass (20–100 Hz) energy** across the whole runtime: cinematic drones, low strings or synth pads, and booms that give the "epic" weight under a calm narrator.
- **0:17–0:23 music box / lullaby:** the spectrogram shows a clean **descending stepped melody at ~1.5–3 kHz**, a tinkling music-box texture under "But now, you're still a baby", ending in a hard cut at ~23.5 s when the narration moves to Tarentus. It's a clever tonal shift for the crib scene.
- **Outro (14:22–14:40):** the voice-over ends and the music plays alone with sustained harmonic chords (visible as stable horizontal bands), then a **fade with a low-pass sweep** around 14:39, ending in silence.
- Section-level loudness is flat (LRA 2.8 LU). The soundtrack doesn't swell into big dynamic peaks. Intensity comes from the music's density and timbre, not its volume.

### SFX (inferred from spectrogram transients synced to picture)
- Broadband high-frequency bursts (5–12 kHz) at visual events: **UI pops, clicks and swooshes** on the comment and checklist cards (6:38–6:54, each tick and each comment row) and on the scroll unroll (2:34). There are whooshes on the knife-blade wipes.
- Impact and boom layers on the flashes (5:25.8 Titan beam, 12:08 and 13:18 white-outs), the slashes (5:34, 13:24) and explosions (4:50).
- **Silence as an effect:** the true digital silence at 0:14.7–0:15.4 before the skull-chaplain image, and a near-silent beat at 8:35.4–8:36.0 right before "Your ship is shot down". During the mid-roll ask (6:38–6:53) the gaps between lines repeatedly drop below −40 dB, so the music bed is pulled way down there and the UI clicks stand out.
- Ambience beds: rain and thunder in the war scene (0:38–0:58), wind and industry on Graia, and a temple or choir-like texture in the halls (my inference from the tonal content, not certain).

---

## 10. English version of the script (condensed, beat by beat)

*(Translated from the Indonesian transcript. Times mark where each line starts.)*

**Cold open.** 0:00 "If you were born as Demetrian Titus, you'd save a world from a million orks. 0:05 Your reward: a century frozen in a cell. 0:08 Then you'd walk into hell and kill a sorcerer with the relic that dragged you down. 0:13 And the man who reported you, watching you, skull mask. 0:17 But right now, you're still a baby. 0:19 No armour yet, no pistol yet, not even a sword yet. Forty-first millennium."
**Prologue.** 0:25 "Tarentus, a dry agri-world with two sister worlds in its sky. 0:30 You're the only child of a simple family. Something filled your childhood with pain and anger. 0:37 Nobody says what, but you never knew fear. 0:41 Then one rainy day, war comes. 0:45 You don't run. You're on the battlefield, 0:48 dragging a giant sword nearly as big as you, 0:51 until a real giant in blue armour blocks your path. 0:56 You don't slow down. 0:57 'Move aside, old man!' 0:59 That giant is Metaurus, a Space Marine of the Ultramarines. 1:03 Instead of moving, he kneels and chooses you. 1:06 But an angry boy who has never known fear worries him. What will a soul like that become? 1:13 He takes you anyway. 1:15 Out there is the Imperium, a human empire of a million worlds, always at war. 1:20 So it turns children into Space Marines, trimming away their fear year after year. 1:26 In you, there's nothing to trim. 1:28 Then comes the surgery. 1:30 Nineteen new organs: 1:32 a second heart, ribs fused into armour, blood that clots in seconds. 1:38 Last, the black carapace, which wires your armour into your nerves until it's a second skin. 1:44 You pass every trial. Years pass. 1:47 That cute kid is only a memory."
**Ch I: It Should Kill You.** 1:50 "Fifty years later you're a full Space Marine in the Ultramarines' 2nd Company. War feels as natural as breathing. 2:00 The old veteran who took you under his wing is now your closest friend. 2:05 Your force is sent against Chaos, dark gods of the Warp, a hell beneath reality. 2:11 You face one of their sorcerers. 2:15 His power kills your brothers one by one until only you stand. 2:20 You charge anyway and drive your sword into his chest. 2:24 As he dies, his last blast hits you. 2:27 It should have killed you. It didn't. 2:31 You wake on a surgery table and no one can explain why. 2:35 So your own brothers start to whisper. 2:39 Again and again you have to defend yourself."
**Ch II: His Captain's Shadow.** 2:42 "You're about 80 when the Tyranids come, 2:46 a swarm from beyond the galaxy that devours planets down to bare rock. 2:51 They attack the Ultramarines' home world, but your company is too far away to help. 2:56 When you return, home has been saved at a horrifying price: 3:01 a full company of your brothers, gone. 3:04 So the chapter rebuilds. 3:06 Whatever your brothers once whispered, your new captain trusts you, and for nearly a century you are his right hand. 3:14 Everyone wants you to be a captain too. 3:16 You refuse. You'd rather serve him. 3:19 Then, on a burning world, 3:21 ancient elf-like aliens drag off a young Ultramarine as a prisoner. 3:26 His name is Leandros. 3:28 Your captain chases them into an ambush. 3:31 He dies. 3:32 You lead the counter-attack and bring both home: 3:35 Leandros alive, and your captain's body. 3:38 At home, your captain is buried, 3:41 and the Chapter Master, Marneus Calgar, lord of the Ultramarines, 3:45 makes you captain in his place. 3:48 You never wanted it. 3:50 A captain died for Leandros, and you got his rank. 3:54 Remember that name well."
**Ch III: Crown of Miracles.** 3:57 "Ten years later: 3:58 Graia, a planet that is one giant factory. 4:02 It builds Titans, walking war machines taller than towers. 4:07 And now a million orks surround it, 4:09 green monsters who live for war and want those Titans. 4:13 The Imperium won't burn this world; 4:16 its factories are too valuable. 4:18 So until the fleet arrives, someone has to hold a million orks. 4:22 That duty falls to you. 4:24 Your oldest friend is at your side. 4:26 So is Leandros. 4:28 When you jetpack onto an ork warship, 4:31 Leandros quotes your holy book of war: 4:33 'The Codex Astartes does not support this action.' 4:36 Then an Inquisitor arrives, 4:38 an agent of the Imperium's secret police. 4:40 His weapon could wipe out the orks. 4:43 It only needs a power source, 4:44 far behind enemy lines. 4:46 So you go and get it. 4:48 The moment you grip it, 4:50 it explodes in your hand. 4:52 Raw Warp energy washes through you. 4:55 It should have killed you. 4:57 Again, it didn't. 4:59 And Leandros sees it."
**Ch IV: Heretic.** 5:02 "Back at the front line, the Inquisitor plugs the power source into his weapon and fires. 5:08 But instead of killing orks, it tears open the Warp. 5:11 Daemons pour out, 5:13 because the Inquisitor had been dead from the start. 5:17 A daemon was wearing his body, 5:19 serving a Chaos sorcerer who wanted that power source. 5:22 You fight two armies. 5:24 You kill the ork warlord, and the Titan's fire holds the breach. 5:29 The sorcerer says only a bond with the Warp explains how you survived. 5:34 He wants you on his side. You refuse. 5:37 Then he appears behind your oldest friend and kills him, 5:41 just like that, 5:42 and takes the power source. 5:45 You chase him up a tower into the clouds. 5:48 As he turns into a daemon, 5:50 you leap and you fall together. 5:52 He dies. 5:54 The power source shatters, the rift closes and Graia is saved. 5:58 But Leandros saw everything. 6:00 Your book warns that only allies of Chaos survive its touch. 6:05 Leandros believes every word. 6:07 So he reports you. 6:09 The Inquisition lands. They bow to no one 6:13 and can arrest anyone, 6:15 even this world's hero. 6:17 If you resist, they'll investigate all your men and every soldier at your side. 6:23 So you surrender, swearing to find out why Chaos can't take you. 6:28 Your last words to Leandros: 6:30 'The Codex is a set of rules. 6:32 How you live it is the real test. 6:36 And you failed.'"
**Mid-roll.** 6:38 "Let's pause for a second. 6:40 You asked for Titus in the comments, and here he is. 6:43 Who's next? Write the name below. 6:46 If you want videos like this to keep going, 6:49 support us as a channel member on YouTube 6:51 with the Join button. 6:52 Every month there's a members-only post. 6:55 Likes and subscribes help too."
**Ch V: No One.** 6:58 "The next hundred years, your home is a cell at the edge of the galaxy. 7:02 In the interrogation cell the Inquisitor freezes you in stasis, where time stops. 7:08 Psychic lashes, brain scans. 7:12 The Inquisitor finds no taint on you but keeps you anyway. 7:16 He has already branded six Space Marine chapters as traitors. 7:19 At home, your Chapter Master demands your return, 7:23 again and again. The answer never comes. 7:27 Then one day, the Inquisitor himself is possessed by a daemon. 7:31 His own knights destroy him. 7:34 Searching his station, 7:36 a team finds about 20 Space Marines frozen in his cells. 7:39 You're one of them. 7:41 The leading Inquisitor could have buried the scandal. 7:44 Instead he sends you to the Deathwatch, 7:47 the Inquisition's alien hunters. 7:49 There, you're declared clean. 7:51 But in a century 7:53 there's no word from home. 7:54 Convinced you've shamed your chapter, you choose to stay. 7:58 You scrape the emblem off your armour and paint your shoulder black. 8:02 Your new name? Nullus. It means no one."
**Ch VI: Rebuilt.** 8:06 "Meanwhile a Warp rift splits the galaxy in two. 8:10 And the Ultramarines' gene-father, the Primarch, 8:13 a demigod, wakes from a ten-thousand-year sleep, 8:17 bringing a bigger kind of Space Marine: 8:20 Primaris. 8:21 One day you'll become one too, 8:24 but not by your choice. 8:26 Almost a century later, 8:28 a Tyranid swarm is devouring a jungle world. 8:31 Your Deathwatch team must fire a virus bomb into its sky. 8:36 Your ship is shot down. 8:38 One by one your team dies. 8:40 You launch the bomb anyway. 8:43 Then a carnifex, 8:45 a tank-sized Tyranid, tears your body apart. 8:48 You're ready to die. 8:49 But your old chapter has come for the same swarm. 8:53 Crossing the Warp, 8:54 their chief psyker senses a soul he knows. 8:57 Yours. 8:58 Your wounds are fatal. 8:59 So, without asking you, 9:01 the Chapter Master orders the only thing that can save you: 9:05 the surgery that makes you Primaris. 9:08 You wake on their ship, 9:09 bigger than before, 9:11 facing a Chaplain, 9:13 the chapter's priest, 9:14 in a skull helm. 9:15 Now you're Primaris. 9:17 You ask to go back to the Deathwatch. 9:19 He refuses: if you want redemption, face your brothers. 9:23 Then he asks the old oath: 9:26 'What do you fear?' 'I fear failure.' 9:29 You return to your old company, not as captain but as lieutenant, 9:33 under a man who was still a recruit when you were arrested."
**Ch VII: The Relic Returns.** 9:37 "Your new squad doesn't trust you: 9:39 Gadriel, a sergeant who lost his command because of you, 9:43 and the silent one, frozen for ten thousand years. 9:47 They count the studs on your forehead. 9:49 Your service record is over 200 years. 9:53 Your first mission takes you back to that jungle world. 9:57 A Chaos agent kills the head of a secret project of the Imperium's Tech-Priests, 10:02 the machine worshippers. 10:03 Near something pulled from their ship's wreck, you black out. 10:07 You track his apprentice to a nearby hive world and open the project files. 10:11 In short, the power source from Graia has been rebuilt. 10:15 It was destroyed, say the Tech-Priests, but the Primarch approved it. 10:20 Then the Thousand Sons attack: 10:22 traitor sorcerers whose soldiers are empty armour full of dust. 10:27 They want the relic. 10:29 To warn the Chapter Master you need an astropath, 10:32 a psyker who sends messages by thought. 10:35 But she screams that you're a traitor who lured her to her death. 10:39 Gadriel aims at you. 10:41 Then the silent one shoots her. 10:43 As a boy, ten thousand years ago, 10:45 he watched Chaos burn his home world. 10:48 He knows its smell. 10:50 Their sorcerer was speaking through her. 10:52 Next, the project moves to a funeral moon: 10:55 91 quadrillion recorded corpses. 10:58 The Thousand Sons follow. 10:59 Your answer: a warship buried there 4,000 years ago. 11:03 It can't fly, but it can ram. 11:07 Before landing, Gadriel apologises. 11:10 You tell him: 11:11 once, a young man under you doubted you. 11:14 You brushed it off and paid the price. 11:16 You don't say his name. 11:18 In the tomb beneath the graveyard, 11:20 the apprentice fires up a weapon to wipe out everything touched by Chaos. 11:25 But the sorcerer controlled the project from the start. 11:29 He kills the apprentice and takes the relic."
**Ch VIII: Into the Warp.** 11:33 "The tomb belongs to the Necrons, 11:35 ancient machine skeletons. 11:37 One of their obelisks erupts and tears the Warp. 11:41 Out come the sorcerer's army 11:44 and a Lord of Change, 11:46 a towering bird-headed daemon. 11:48 Your squad shuts down the small obelisks feeding the rift. 11:52 When the Chapter Master lands with his army, 11:55 the tide turns. 11:56 So the sorcerer flees into the Warp and freezes everyone in place, 12:01 everyone except you, your squad and the Chapter Master. 12:05 You follow him into hell itself. 12:08 There, the sorcerer absorbs the relic's power. 12:12 While the Chapter Master fights him, 12:14 you seize the relic that took a century of your life and turn it back on him. 12:18 He absorbs too much, then explodes. 12:21 Back on the ship, the Chapter Master honours you before everyone with the Laurels of Victory. 12:27 In private, he apologises for taking so long to bring you home. 12:31 At the door, the Chaplain is waiting. 12:34 'The stain of suspicion,' he says, 'never fully fades. 12:38 Waver once and I will show no mercy.' 12:42 Then he takes off his skull helm. 12:44 He is Leandros, the man who reported you, watching you all this time."
**Ch IX: Not Yet, Old Man.** 12:53 "Then you're sent on a suicide mission: 12:56 a world fallen to Chaos and an idol that must be destroyed. 13:01 Beside you, the old man who chose you all those years ago. 13:05 There, a sorceress freezes time 13:08 and turns each warrior's worst fear against him. 13:11 Two of you die. 13:13 And the old man's fear: the boy he chose turning to Chaos. 13:17 Then she reaches into your mind 13:19 and finds nothing. 13:21 No fear. 13:22 You break free and cut her down with your sword, 13:26 the same sword you once dragged across the battlefield. 13:30 The ship above opens fire. 13:32 'Die well, brothers,' 13:34 says the old man. 'Your duty is done.' 13:37 You drag him out anyway. 13:39 'Not yet, old man.' 13:40 Then your captain and the silent one seal themselves in a city held by an alien cult to contain it. 13:46 Neither ever comes out. 13:48 So at home you're made captain of your old company. 13:52 Again. 13:53 And the Primarch gives you a near-impossible duty: 13:56 rebuild Ultramar, your chapter's realm, 13:59 into 500 worlds. 14:00 You are its Warden. 14:02 Why could Chaos never take you? 14:05 No one ever said. 14:06 Maybe the answer was always there, 14:09 in the boy who never knew fear. 14:11 The only thing you ever feared was failure. 14:14 So answer honestly: your own side froze you for a century. 14:18 Would you still die for their colors? 14:20 Who's born next? 14:22 Write it in the comments."

*(Whisper also produced "Terima kasih" at 14:39 over the outro music. This is very likely a known Whisper hallucination on music-only audio, not real speech.)*

---

## 11. What makes it work: a production formula you can reuse

1. **Second-person biography** ("If you were born as X") with a flash-forward cold open that spoils three striking beats as hooks.
2. **Nine named chapter cards**, each with a short, ironic or emotional title, plus clockwork black-card transitions.
3. **One picture per sentence** at ~3.5–4 s average shot length, labels with arrows for every named character, and source tags citing the canon.
4. **2.5D pipeline**: 3D toon environments and camera moves at 24 fps, stepped character animation on twos, silhouettes for secondary characters, and VFX doing the heavy lifting for action.
5. **A colour code** per faction or state (purple Chaos, gold home, green tech, cyan HUD, red Inquisition).
6. **Callback writing**: plant a line or prop in the first 90 s and pay it off in the final chapter (sword, "old man", fear, Leandros).
7. **Diegetic-styled CTAs**: a parchment subscribe scroll, a fake comment section that asks "who's next?", a ticking membership checklist, an Instagram follow card, and an end card that turns the story's moral question into the comment prompt.
8. **Narration-first mix** at −14 LUFS and LRA under 3 LU: voice always intelligible, with a sub-heavy cinematic bed and sparse, sharp UI and impact SFX.

## Limits of this analysis
- I sampled every 2 s and inspected every cut, title and UI moment at full resolution. I didn't visually inspect all ~21,100 frames one by one.
- SFX and music descriptions come from spectrogram and loudness evidence synced to the picture, not from separated stems. Instruments are inferred.
- Font names are visual matches, not confirmed.
- Transcript names are machine-transcribed: "Leandroz" is Leandros, "Grya/Greya" is Graia, "Nulus" is Nullus, "Hagen" is "agen" (agent), "Rasuki Diamond" is *dirasuki daimon* (possessed by a daemon), "Simurit" is *si murid* (the apprentice).
