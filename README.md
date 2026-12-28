# trend-videos
Daily English video explaining what is trending in U.S. Google searches.

## Daily steps
1. `bash setup.sh`
2. Topics: `https://trends.google.com/trending/rss?geo=US`. Pick 5.
3. Verify every claim with at least two reputable sources through web search. Drop what cannot be verified.
4. Write `videos/YYYY-MM-DD/content.py` (same format as `videos/2026-12-28/content.py`: `S` and `THUMB`) and `description.txt` with `@@CHAPTERS@@` where chapters go, plus sources and "Narration is AI-generated."
5. `.venv/bin/python make.py videos/YYYY-MM-DD tts stills check` then look at `.work/sheet.png` and read the transcript. Fix, repeat.
6. `.venv/bin/python make.py videos/YYYY-MM-DD render finish`
7. Commit, push to `main`, publish through Metricool with the raw.githubusercontent.com links.

Visuals: `facts` (list of up to 4 short lines), `stats`, `bars` (up to 3), `timeline` (up to 4), `split`, `score`, `years`, `intro`.

## Editorial rules
- Skip: private individuals, minors, unverified deaths or accusations, rumors, graphic crime, sexual content, medical or financial advice.
- Neutral on politics. Respectful on deaths; no cause of death unless essential.
- Say "trending", not "most searched". No copyrighted images, clips or music.
- Do not repeat a topic from the last 7 days unless there is real news.
