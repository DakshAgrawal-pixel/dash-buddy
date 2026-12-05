# Voice clips

Put recorded clips here to replace the built-in robot sounds on the live site.

1. Name each file after its moment: `startup`, `brake`, `accel`, `turn` or `vibe` (for example `brake.mp3`, `brake-2.mp3`). With several clips for one moment, a random one plays each time.
2. List the files in `clips.json`, for example `"brake": ["brake.mp3", "brake-2.mp3"]`.

A moment with no clip uses the synthesised chirp sound. Short clips (under 2 seconds), MP3 or WAV, work best. The same files can later go on the ESP32's storage.

To try clips without uploading them, use **Load my clips** on the page.
