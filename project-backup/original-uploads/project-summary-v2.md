# Dashboard Buddy: project summary and notes

Paste this as the first message of a new chat inside the Dashboard Buddy project, and add the simulator file (Dash-Buddy-simulator-v2.html) as a project file.

## The idea
A small robot companion fixed to the car dashboard, built by Daksh (mechanical engineering student, Udaipur, India). A screen shows animated eyes. A gyro and accelerometer sense motion, a speaker plays funny sounds and phrases, and a mic listens to music. The body is fixed; only the head is meant to wobble with the motion. It is also a resume project: software simulation first, then an embedded port.

## Reactions
- Gentle driving: relaxed, with a small nervous look
- Hard braking or launch: scared eyes, scream, shaking
- Sharp turn: angry eyes, phrases like "What the hell, man!"
- Bass-heavy music: eyes dance through six looks (happy arcs, sunglasses, stars, side glance, wink, equalizer bars), head sways, music notes float up. Colors are green, cyan, amber and lime. No pink.

## Where we are
- Browser digital twin (v2) is built and published as a Claude artifact. It has the animated face, a G-force pad, scenario buttons, beat detection, tuning sliders that export ESP32 constants, and a phone-sensor mode.
- Tested only in a headless browser. Not yet tested with real sound, a real song, the real microphone, or a real phone.
- Phone sensors and the mic do not work inside the published page. Use the standalone HTML file in Chrome for the mic. Phone sensors need the file hosted on an https address (GitHub Pages or Netlify Drop).
- Simulators like Isaac Sim, MuJoCo and PyBullet are not needed, because the body is fixed.

## Next steps
1. Host the simulator over https, test the phone gyro in the car, tune the limits.
2. Optional: record real drive data from the phone and replay it in the simulator, add a spring-style head wobble.
3. Port the reaction logic to C++ on an ESP32 with an MPU6050.
4. Design and print the housing (Fusion 360 or SolidWorks).
5. Put the code on GitHub.

## Parts and budget (India, prices seen on 5 Dec 2026; stock changes)
| Part | Price | Link |
|---|---|---|
| ESP32 dev board | Rs 450-900 | https://robocraze.com/products/smartelex-esp32-wroom-32e-devkit-with-headers (Rs 875, sold out when checked) |
| MPU6050 gyro and accelerometer | Rs 150-250 | https://www.robocraze.com/motion-processing-unit-mpu-6050 (Rs 154, sold out), https://robu.in/?p=2846 |
| Round 1.28 inch display (GC9A01) | Rs 450-600 | https://robu.in/product/goldenmorning-gc9a01-7p-240x240-spi-1-28-inch-round-display-module (Rs 459, out of stock) |
| Speaker amplifier (MAX98357A) | about Rs 270 | https://probots.co.in/max98357-i2s-3w-class-d-amplifier-module-for-raspberry-pi-esp32.html (out of stock when checked) |
| Microphone (INMP441) | Rs 115 | https://robocraze.com/products/inmp441-mems-high-precision-omnidirectional-microphone-module-i2s (in stock) |
| Small 3W 4 ohm speaker | Rs 100-150 | rough guess, not checked |
| Wires, perfboard, USB cable | Rs 150-300 | rough guess |
| 3D printing the housing | Rs 300-800 | rough guess |

Total roughly Rs 2,000 to Rs 3,500. Power it from a 12V-to-USB car charger.

## Resume line
Designed a sensor-driven animatronic dashboard companion. Built and tuned the motion-reaction and beat-detection logic in a browser digital twin first, then ported it to an ESP32 with an MPU6050 and a display.

## Links
- Live simulator (Claude artifact): https://claude.ai/artifact/H2BGVUp1neB8R6EnCpAYbF
- Google Drive folder "Dashboard Buddy": https://drive.google.com/drive/folders/1jyoEeEnEe6DQEK12AAcQYAzJrzgKiF0T
