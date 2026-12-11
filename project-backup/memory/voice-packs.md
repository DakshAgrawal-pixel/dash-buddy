---
name: voice-packs
description: ElevenLabs voice packs (15 voices x EN/HI/Hinglish): status, files, limits
---
- 2026-12-05: ElevenLabs account is FREE tier (10k credits/month); ~9.6k spent on voice packs. Model eleven_flash_v2_5 (~0.5 credit/char). Rewriting all lines in 15 voices needs ~25k (Starter plan) - person was told.
- Sandbox can't download elevenlabsusercontent.com (proxy 403). Workaround: ElevenLabs creative_execute_sandbox (offline, ffmpeg+python) joins audio into one MP3 on the flow; person downloads and uploads it.
- Combined file: dash-buddy-voices.mp3 on flow oLxpYySEAnMEIl7gJwfL (asset qcibSYm1Pxlf4FI7IKSR). Cut points (start_ms:dur_ms per line) in project files voice-packs/manifest.txt; line texts in voice-packs/texts.py (order = texts lists).
- Voices: tara, bhola, kabir, kamini, reyaansh, devrath, saanvik, raunak, niharika, guddu, aura, neha, raqib, vector, saavi (Hindi-native library voices + Vector). Swear lines: reyaansh, niharika. Sassy: aura.
- Person said Hinglish pronunciation from Roman text sounds bad -> Hinglish mode plays the Devanagari (Hindi) clips with Roman captions. Person found line writing cringey.
- LIVE since commit 4b70408 (v9): audio/voices/<voice>/{en,hd,swear-*,sass-*}-NN.mp3 + audio/voices.json (menu, line->clip map, borrow list). Old Laura clips = "classic" voice. Robot pitch checkbox (#robotFx). Cut script: project files voice-packs/cut.py.
- Person wants the SELECTED voice for everything (moods, vibe, swear, sass, test); v10 (6581ef4): no borrowing, no browser fallback for recorded voices (unrecorded = caption only); moods speak (TALKY gaps); pickLine prefers recorded lines.
- Person wants original desi Hindi lines (not translations): 70-line set in project files voice-packs/hindi_set.py, already in index.html pools (unrecorded yet).
- Tara extra packs generated but NOT processed (sandbox out of credits): gen ids mood-en 2vxJ0Qz3dfyOmOjbCVGE, mood-hd Cpgz2gIAzyJ6L4xn69dp, swear-en c6553sbdXUNivAlsKtus, swear-hd KDhBdRbhMo3BqAxC9LTz, sass-en aONqpsw6ZdLIt70HjnXx, sass-hd BbuIJ1alQ1Y6ZNJ1qXY5 (mood order: 6 vibe, happy, sleepy, curious, relieved, dizzy, surprised, idle; EN sleepy = 'Yawn... so sleepy.', HD sleepy 'आह... नींद आ रही है।').
- Person's priority voice: SAANVIK. Saanvik new-Hindi vibe+mood pack (18 lines, order as hindi_set.py vibe,happy,sleepy,curious,relieved,dizzy) gen TtEfGw5IiKZvy2PgUO32, unprocessed. Person will connect another free ElevenLabs account for more credits.
- 2nd ElevenLabs account (connected 13:03): charges ~1 credit/char. Recorded Saanvik (new Hindi set all 70 + EN mood/swear/sass + old HD swear/sass) and Tara (new Hindi set + EN mood/swear/sass). Combined file dash-buddy-voices-saanvik-tara.mp3 on flow AHOe6EsAQKAgDi1Jpi3b (node xFKeZfpdvAxppRYYu0fP). LIVE since 9ab05e9 (Saanvik 141 clips = complete; Tara 121, missing 2 new sass lines + old HD swear/sass). ~1.8k credits left on account 2.
- Credits exhausted 2026-12-05 (sandbox refused). Reset ~2027-01-04. Remaining recording plan ~27k credits (Starter 30k covers).
- No "baddie" mode (urging faster/rash driving) - declined.
