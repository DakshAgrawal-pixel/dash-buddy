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

## Recorded voice packs (v9)
`voices/<voice>/` holds 15 ElevenLabs voices (model eleven_flash_v2_5), listed in `voices.json`:
`voices` is the menu, `lines` maps each line's exact text in `index.html` to its clip, and `borrow` names the voices
used for lines the chosen voice did not record (Swearing: reyaansh, niharika; Sassy: aura).

- `en-NN` English and `hd-NN` Hindi (spoken from Devanagari) reaction lines: startup, accel 1-3, brake 1-3, turn 1-4.
- `swear-en`, `swear-hd`, `sass-en`, `sass-hd`: Swearing and Sassy lines, same order as SWEAR and SASS in `index.html`.
- Hinglish shows Roman captions and plays the Hindi clip (the SPEAK table in `index.html` pairs them).
- Lines with no clip (music and mood lines) use the browser voice: an English voice for English, a Hindi voice reading Devanagari otherwise.

To change a line, record it again, replace the clip and update the text in both `index.html` and `voices.json`.

## Memes (v13)
`memes.json` lists the meme lines by moment. The sound is the original movie clip, added by each user with **Add movie clips** and kept in their own browser. Never put film audio in this folder: the repository is public.
To add a line, give it an `id`, Hindi text (`hd`), Roman caption (`hi`), face prop (`gag`: shades, tears, sweat, steam, stars, hearts or side) and source (`src`).

## Chulbuli
`voices/chulbuli/` is a free offline voice (Kokoro-82M, Apache 2.0) that has every normal line.
