# Üç Vuruş (Three Knocks)
Six-episode vertical mini-series, 1080x1920, 24 fps. English voices, Turkish on-screen subtitles. Original story and characters.

- `episode-1.mp4` ... `episode-6.mp4`: finished episodes
- `epN.tr.srt`, `epN.en.srt`: subtitle files
- `script.py`: story, dialogue (English and Turkish), shots, sound cues
- `audio.py`: voices, tone of each character (`TONE`), music, effects
- `art.js`: characters and places; `render.js`: frames to video
- `check_audio.py N`: transcribes the voices and lists lines that were not understood

Build: `bash ../../setup.sh`, then `./build.sh` (all) or `./build.sh 3` (one episode).
For English subtitles on screen, set `LANG='en'` in `art.js`.
