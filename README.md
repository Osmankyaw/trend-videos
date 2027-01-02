# trend-videos
Three English videos a day explaining what is trending in U.S. Google searches.

## Daily slots (Europe/Istanbul)
| Publish | Folder | Format |
|---|---|---|
| 10:00 | `videos/YYYY-MM-DD-10` | One story explained: why a single search is trending (5 to 6 scenes) |
| 13:00 | `videos/YYYY-MM-DD-13` | Themed: 3 to 4 trends from one area (sports, entertainment, tech or money) |
| 16:00 | `videos/YYYY-MM-DD-16` | The day's top 5 |

The three videos of a day must differ in topics, title and thumbnail text. Scenes without a rank use `None` as rank.

## Steps for each video
1. `bash setup.sh`
2. Topics: `https://trends.google.com/trending/rss?geo=US`. Pick 5.
3. Verify every claim with at least two reputable sources through web search. Drop what cannot be verified.
4. Write `videos/YYYY-MM-DD-HH/content.py` (same format as `videos/2026-12-28/content.py`: `S` and `THUMB`) and `description.txt` with `@@CHAPTERS@@` where chapters go, plus sources and "Narration is AI-generated."
5. `.venv/bin/python make.py videos/YYYY-MM-DD-HH tts stills check` then look at `.work/sheet.png` and read the transcript. Fix, repeat.
6. `.venv/bin/python make.py videos/YYYY-MM-DD-HH render finish`
7. Commit, push to `main`, publish through Metricool with the raw.githubusercontent.com links.

Visuals: `facts` (list of up to 4 short lines), `stats`, `bars` (up to 3), `timeline` (up to 4), `split`, `score`, `years`, `intro`.

## Editorial rules
- Skip: private individuals, minors, unverified deaths or accusations, rumors, graphic crime, sexual content, medical or financial advice.
- Neutral on politics. Respectful on deaths; no cause of death unless essential.
- Say "trending", not "most searched". No copyrighted images, clips or music.
- Do not repeat a topic from the last 7 days unless there is real news. The 16:00 top 5 may mention one topic from earlier the same day, with new information.

## Shorts

`shorts/<folder>/content.py` sets `VERTICAL=True` and reuses scenes from `videos/<folder>/content.py`; run the same `make.py` steps (no thumbnail, no chapters). Keep them under 60 seconds and leave out anything out of date. First line of `description.txt` is the title.

## Stick-figure Shorts (YouTube: Unreal Minute, @unrealminute.0)

One a day in `stick/YYYY-MM-DD/`: `scene.py`, `description.txt` (first line is the title), `video.mp4`. English narration, 25 to 50 seconds.

Format: a "Who ...?" or "Same ..." challenge. Three traits (e.g. Motivation, Talent, Discipline) face the same test, two fail because of who they are, one wins, then "Which one are you?". White stick figures with colored heads and scarves, night scene, big Anton headline, live scoreboard.

1. `bash setup.sh`
2. Write a new `scene.py` (see `stick/2027-01-02/scene.py`; drawing, audio and render helpers are in `stick/engine.py`). New setting, traits and lesson every day; do not repeat one already on the channel or in `stick/`.
3. `.venv/bin/python stick/engine.py stick/YYYY-MM-DD tts sheet check`, look at `.work/sheet.png` and read the transcript. Watch for feet sliding or sinking, figures leaving the frame, and text overlaps. Keep text between y=170 and y=1600.
4. `... render`, then look at frames of `video.mp4` around every action.
