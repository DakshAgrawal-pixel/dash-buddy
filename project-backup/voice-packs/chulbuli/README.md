# How the Chulbuli voice was made
Kokoro-82M v1.0 (Apache 2.0), speaker `hf_beta`, run offline: no account, no credits. Then pitched up 13% and levelled with ffmpeg.

1. `extract.js` pulls every line out of `index.html` and `audio/memes.json` into `lines.json`.
2. `gen.py` (uses `koko.py`) speaks them to WAV. Model: `kokoro-multi-lang-v1_0` from the sherpa-onnx releases page. Python: `misaki phonemizer-fork espeakng-loader onnxruntime soundfile`.
3. `enc.py` makes the MP3s and adds the voice to `audio/voices.json`.

Paths inside the scripts point at the machine they ran on; change them first.
