# DASH BUDDY: handoff for a new Claude project

Paste this whole file into the new Claude project (as a project file, or as the first message). It holds everything a fresh Claude needs to carry on exactly where the old project stopped. Written 2026-12-11.

---

## 1. Project instructions (paste into the new project's "Instructions" box)

```
This project is DASH BUDDY: a dashboard robot companion for a car, built by Daksh (GitHub: DakshAgrawal-pixel), a mechanical engineering student in Udaipur, India. It is a resume project.

Source of truth is the GitHub repo https://github.com/DakshAgrawal-pixel/dash-buddy . Read HANDOFF.md in that repo first, then project-backup/memory/*.md for detailed history. Attach the repo with push access before working on the site.

Rules:
- The live simulator is index.html in the repo, served by GitHub Pages from the gh-pages branch. Every release: bump the version label in the page header (currently v13), push to BOTH main and gh-pages (git push origin main:gh-pages), and tell me what changed.
- Colours: green, cyan, amber, lime. Never pink.
- Hardware budget Rs 2,000-3,500.
- Safety: the face runs in a real moving car. Never add lines or modes that urge speeding or rash driving ("baddie mode" was declined). Swearing mode is playful, never slurs at groups.
- I want Buddy to talk less, never repeat a line back to back, and only talk about music or horns when the mic actually hears them.
- Voices: use the SELECTED voice for everything; Saanvik is my favourite voice. Hinglish mode plays the Devanagari (Hindi) clips with Roman captions, because Hinglish read from Roman text sounds bad. I want original desi Hindi lines, not translations.
- Never commit API keys or secrets.
```

---

## 2. What Dash Buddy is

A small robot fixed to the car dashboard. A screen shows animated eyes. An MPU6050 (gyro + accelerometer) senses braking, launches, turns and bumps; a speaker plays phrases; a mic listens to music and horns. The body is fixed; only the head wobbles.

Reactions: gentle driving = relaxed; hard brake or launch = scared, scream, shake; sharp turn = angry ("What the hell, man!"); bass-heavy music = vibe mode, eyes dance through six looks (happy arcs, sunglasses, stars, side glance, wink, equalizer bars). Moods: idle, happy, curious, uneasy, surprised (bumps), scared, relieved, angry, dizzy (3 sharp turns in 20 s), sleepy (40 s of nothing), vibe.

---

## 3. Where things stand

### v13 (2026-12-23): memes are the real movie audio only

- Daksh's rule: **no voice may say a meme.** A meme plays only as the original movie clip. No clip, no meme.
- He adds the clips himself with **Add movie clips**. They stay in that browser (IndexedDB `dashBuddyMemes`). Film audio must never be committed: this repo and site are public.
- Files find their meme by code (`brake-1.mp3`, codes in `audio/memes.json`) or by the words in the name. Clips are trimmed, limited to 10 s and levelled. Lips follow the clip, so background music in it moves them too.
- 43 lines, back to the original dialogue. The synthesized meme clips and the "Let Chulbuli say the memes" box are gone. Chulbuli stays as a normal voice.

### v12 (2026-12-23), meme parts replaced by v13

- **New face:** big round eyes, large pupils with highlights, small mouth, amber cheeks only when happy. All moods, props (shades, tears, sweat, steam, stars, hearts, side-eye) and one shared mouth are in "the face" block of `index.html`.
- **Lip sync from the real sound:** `lipTrack()` turns each clip into open / wide / round / teeth at 60 per second; the mouth reads it at the moment the speaker plays, including Bluetooth delay. No voice, no mouth movement (except a small "o" on bumps and a yawn). Music never moves the lips. Browser speech gives no sound access, so its lips follow the letters.
- **New voice Chulbuli** (free, offline Kokoro model): every normal Hindi and English line, 154 clips. See `project-backup/voice-packs/chulbuli/`.
- **Drive recorder:** no test drive was ever recorded before v12 (checked repo, memory and Drive). Phone drives are now saved on the phone as CSV, and can be shared, replayed in the simulator and used to suggest settings.
- **Logic fixes:** face keeps its mood until the line ends; a reaction interrupts chat; one long bend counts once; a leaning phone mount is levelled using gravity; same behaviour on 60, 90 and 120 Hz phones; no napping while driving.
- **Also new:** smoothness score, praise after 5 smooth minutes, chai break after 2 hours, tap and stroke reactions, night dimming, round display preview, works offline (`sw.js`), can be added to the home screen.
- **Tests:** `node tests/browser-test.js` (needs Playwright). All used made-up sensor data. **Next: a real drive with v12, then tune from its CSV.** The "moving" limit (0.012 g of vibration) is a guess until then.
- When releasing, change the cache name in `sw.js` too.

### v11 (2026-12-05)

**Live simulator v11:** https://dakshagrawal-pixel.github.io/dash-buddy/ (repo commit b718005)

- Runs on a spare phone in landscape on the windshield, screen facing the seats (mount = "Windshield"), full-screen face mode with wake lock; double-tap or long-press to exit. Settings saved in localStorage key `dashBuddy`.
- Phone sensors + mic work because Pages serves over https.
- Head-momentum spring swings the face to the outside of turns.
- Language menu English / Hinglish. Swearing mode and Sassy mode checkboxes (sass roasts every ~45 s when calm, and right after a real horn).
- v11 car-test fixes: shuffle-bag line picking (no repeats), 20 s minimum gap between chatty lines and 75 s during music ("Quiet time during music" slider), bump = high-passed vertical jolt > 0.40 g with 4 s cooldown, real music detector (5+ beats on a steady tempo + loudness over the noise floor for 3 s), mic horn detector, music/horn lines gated on detection, face scaled to 86%.
- v11 was only tested with fake sensor and mic input. **Next thing to do: Daksh drives with v11 and reports how it behaves.**

**Voices (ElevenLabs), live since v9/v10:**
- 15 voices: tara, bhola, kabir, kamini, reyaansh, devrath, saanvik, raunak, niharika, guddu, aura, neha, raqib, vector, saavi. Plus "classic" (Laura, 17 lines from vidIQ). Swear lines: reyaansh, niharika. Sass: aura.
- Clips in `audio/voices/<voice>/`, mapped in `audio/voices.json`. Laura clips in `audio/voice/` mapped in `audio/lines.json`.
- Saanvik is complete (141 clips). Tara has 121 (missing 2 new sass lines + old Hindi swear/sass). Other voices have only the older core set; the new 70-line original Hindi set (`project-backup/voice-packs/hindi_set.py`) is in the page but unrecorded for them (shows caption only).
- ElevenLabs credits on both free accounts ran out 2026-12-05; reset around 2027-01-04. Recording everything left needs ~27k credits (Starter plan, 30k, covers it).
- Generated but never processed (in the first ElevenLabs account): Tara mood-en 2vxJ0Qz3dfyOmOjbCVGE, mood-hd Cpgz2gIAzyJ6L4xn69dp, swear-en c6553sbdXUNivAlsKtus, swear-hd KDhBdRbhMo3BqAxC9LTz, sass-en aONqpsw6ZdLIt70HjnXx, sass-hd BbuIJ1alQ1Y6ZNJ1qXY5; Saanvik new-Hindi vibe+mood TtEfGw5IiKZvy2PgUO32.
- How clips were made: generate in ElevenLabs, join everything into one MP3 inside ElevenLabs' own sandbox (Claude's sandbox can't download from elevenlabsusercontent.com), Daksh downloads that MP3 and uploads it, then `cut.py` / `cut2.py` slice it using the `manifest*.txt` cut points (start_ms:duration_ms per line). The raw combined MP3s are backed up in `project-backup/original-uploads/`.

---

## 4. Roadmap

1. Car test v11 and tune thresholds (talk gaps, bump g, music detector).
2. Record remaining voice lines when credits reset (priority Saanvik, then Tara).
3. Optional: record real drive data from the phone and replay it in the simulator.
4. Port reaction + beat logic to C++ on an ESP32 with MPU6050 and a round display.
5. Design and 3D-print the housing (Fusion 360 / SolidWorks).

**Parts (India, prices seen 5 Dec 2026):** ESP32 dev board Rs 450-900; MPU6050 Rs 150-250; round 1.28" GC9A01 display Rs 450-600; MAX98357A I2S amp ~Rs 270; INMP441 I2S mic Rs 115; 3W 4 ohm speaker Rs 100-150; wires/perfboard Rs 150-300; 3D print Rs 300-800. Total Rs 2,000-3,500, powered from a 12V-to-USB car charger. Shop links are in `project-backup/original-uploads/project-summary-v2.md`.

**Resume line:** Designed a sensor-driven animatronic dashboard companion. Built and tuned the motion-reaction and beat-detection logic in a browser digital twin first, then ported it to an ESP32 with an MPU6050 and a display.

---

## 5. Where everything is in the repo

| Path | What |
|---|---|
| `index.html` | Live simulator (v13) |
| `audio/` | All voice clips + `voices.json`, `lines.json`, `clips.json`, audio README |
| `audio/memes.json` | Meme lines, moments, props, sources |
| `sw.js`, `manifest.webmanifest`, `icon-*.png` | Offline use and home screen icon |
| `tests/browser-test.js` | Browser tests |
| `HANDOFF.md` | This file |
| `project-backup/memory/` | The old project's memory notes, word for word (most detailed history) |
| `project-backup/voice-packs/` | Line texts (`texts.py`, `hindi_set.py`), pack lists (`packs2.py/json`), cut scripts, cut-point manifests |
| `project-backup/original-uploads/` | Original v2 simulator HTML, the first project summary, and the three raw combined voice MP3s |
| `project-backup/site-snapshot-2026-12-05/` | Early site copy and the turn-swing test screenshot |

Other links: old Claude artifact (v2, owned by the old account) https://claude.ai/artifact/H2BGVUp1neB8R6EnCpAYbF ; Google Drive folder "Dashboard Buddy" https://drive.google.com/drive/folders/1jyoEeEnEe6DQEK12AAcQYAzJrzgKiF0T ; ElevenLabs flows oLxpYySEAnMEIl7gJwfL (account 1) and AHOe6EsAQKAgDi1Jpi3b (account 2).

---

## 6. Setting up the new account

1. Create a project "DASH BUDDY" and paste section 1 into its instructions.
2. Add this file as a project file.
3. Connect GitHub (DakshAgrawal-pixel) and add the `dash-buddy` repo to the project.
4. Reconnect the ElevenLabs connector if you want more voice work.
5. Tell Claude: "Read HANDOFF.md in the dash-buddy repo and continue."
