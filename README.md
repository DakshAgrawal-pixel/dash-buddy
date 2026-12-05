# Dash Buddy

A small robot companion that sits on a car dashboard. It shows animated eyes on a screen, reacts to the car's motion (braking, turns, bumps) and has a beat-reactive music mode that follows the audio in the cabin.

This repository holds the browser **digital twin**: a simulator of Dash Buddy's eyes, moods and reactions that runs on any phone or laptop.

**Live simulator:** https://dakshagrawal-pixel.github.io/dash-buddy/

## Test it on your phone in a car
1. Open the link above in Chrome (Android) or Safari (iPhone).
2. Tap **Use phone sensors**.
3. Allow motion (and microphone, for music mode) when asked.
4. Mount the phone on the dashboard and drive. Sensors only work over https, which GitHub Pages provides.

## Sounds and voice
By default Dash Buddy talks in synthesised robot chirps, with a crunchy effect for each moment (startup, brake, accel, turn, vibe). Recorded clips replace them: see [audio/README.md](audio/README.md), or use **Load my clips** on the page to try files locally.

## Roadmap
- Port the logic to an ESP32 in C++ with an MPU6050 IMU and a small display
- Optional drive-data replay and spring head wobble in the simulator
- Design and print the housing
