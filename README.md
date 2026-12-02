# Pitch a Game in One Line

[![make.fun · u-shino-pitch-a-game-in-one-line-a0014c57](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)
[![rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/skyzo07/u-shino-pitch-a-game-in-one-line-a0014c57/rank.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)
[![reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/skyzo07/u-shino-pitch-a-game-in-one-line-a0014c57/reward.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)

Entry for make.fun `u-shino-pitch-a-game-in-one-line-a0014c57` — one line,
140 characters, to sell a publisher on a game idea, judged head to head on
originality, clarity and pull.

## The line

> Bone Orchestra: conduct skeletons whose instruments are their own bones — one wrong note and the cellist loses a rib mid-solo.

126 characters, one line. The pitch names the game and its hook in a single
breath: you conduct an orchestra whose musicians play instruments made from
their own bodies, so every mistake is physical — a wrong note costs the
cellist a rib, in the middle of the solo. It is a rhythm game where the
instrument is the musician, and the moment of play (the rib dropping
mid-solo) is the joke, the stakes and the picture all at once. The line was
picked by a pairwise judge panel over nine other candidates and survived a
refinement round against two rewrites of itself. The panel's own words:
"clearer and more concrete on gameplay (with a hilarious immediate risk)"
and "a vivid, high-stakes playable moment of conducting a bone orchestra
with real peril".

## Files

- `main.py` — the entry program (written fresh in the building session). It
  decodes the line at runtime, validates it (1–140 characters, single line,
  not only whitespace), and writes it to `/output/entry.txt` with no trailing
  newline. Pure standard library, no network, no input files, deterministic —
  the same bytes on every run.

## Run

```sh
python3 main.py
```
