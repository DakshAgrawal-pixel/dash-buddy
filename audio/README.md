# Voice clips

Put recorded clips here to replace the built-in robot sounds on the live site.

1. Name each file after its moment: `startup`, `brake`, `accel`, `turn` or `vibe` (for example `brake.mp3`, `brake-2.mp3`). With several clips for one moment, a random one plays each time.
2. List the files in `clips.json`, for example `"brake": ["brake.mp3", "brake-2.mp3"]`.

A moment with no clip uses the synthesised chirp sound. Short clips (under 2 seconds), MP3 or WAV, work best. The same files can later go on the ESP32's storage.

To try clips without uploading them, use **Load my clips** on the page.

## Robot voice lines
`voice/` holds one clip per spoken line, listed in `lines.json` (line text to file). They were recorded with an ElevenLabs voice (Laura) through vidIQ, then pitched up and given a light robot crunch with ffmpeg:

```
asetrate=44100*1.4,aresample=44100,atempo=0.82,aecho=0.8:0.6:6|11:0.35|0.25,acrusher=bits=9:mix=0.25:mode=log,highpass=f=180,loudnorm=I=-16:TP=-1.5
```

To change a line's words, record a new clip, put it in `voice/` and update `lines.json` and the line text in `index.html` together.
