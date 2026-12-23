# Dash Buddy

A small robot companion that sits on a car dashboard. It shows animated eyes on a screen, reacts to the car's motion (braking, turns, bumps) and has a beat-reactive music mode that follows the audio in the cabin.

This repository holds the browser **digital twin**: a simulator of Dash Buddy's eyes, moods and reactions that runs on any phone or laptop.

**Live simulator:** https://dakshagrawal-pixel.github.io/dash-buddy/

## Test it on your phone in a car
1. Open the link above in Chrome (Android) or Safari (iPhone).
2. Tap **Use phone sensors**.
3. Allow motion (and microphone, for music mode) when asked.
4. Mount the phone on the dashboard and drive. Sensors only work over https, which GitHub Pages provides.

## Faces
Eyebrows on every face. Moods: idle, happy (music playing), curious (gentle turns, head tilts), uneasy, surprised (speed bumps), scared (hard brake or launch), relieved, angry (sharp turns), dizzy (three sharp turns in 20 s), sleepy (40 s of nothing) and vibe mode with six music looks.

## Lips, memes and memory
- **Lip sync:** each voice clip is analysed for loudness and vowel shape, and the mouth follows it as it plays. No voice, no lip movement.
- **Bollywood memes:** 43 lines matched to the moment (hard brake, pothole, horn, smooth driving...), each with a face prop, listed in [audio/memes.json](audio/memes.json). You add your own clips on your device; no film audio is in this repository.
- **Drive recorder:** phone drives are saved on the phone, and can be shared, replayed here, and used to suggest settings.
- **Smooth-driving score**, praise after five calm minutes, a chai break reminder after two hours.
- Works offline after the first visit. Tests: `node tests/browser-test.js`.

## Full-screen face on a spare phone
Mount the phone in landscape on the windshield, screen facing the seats, and pick **Windshield** as the mount. Turn on sensors, mic and sound, then tap **Full-screen face**. The screen stays awake. Double-tap or long-press the face to exit. Settings are remembered on that phone.

## Sounds and voice
By default Dash Buddy talks with recorded cartoon-robot voice clips (browser speech and effects-only are also in the Voice menu), with a crunchy effect for each moment (startup, brake, accel, turn, vibe). Recorded clips replace them: see [audio/README.md](audio/README.md), or use **Load my clips** on the page to try files locally.

## Project handoff and backup
Everything needed to resume this project (status, decisions, voice-pack sources, raw audio) is in [HANDOFF.md](HANDOFF.md) and [project-backup/](project-backup/).

## Roadmap
- Port the logic to an ESP32 in C++ with an MPU6050 IMU and a small display
- Tune the limits from real recorded drives
- Design and print the housing
