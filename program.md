# Doctor Who Poll Predictor — autoresearch

This is an autonomous experiment to predict the DWM (Doctor Who Magazine) poll rankings
using only structural features of the stories (doctor number, year, broadcast order).

## Setup

To set up a new experiment, work with the user to:

1. **Agree on a run tag**: propose a tag based on today's date (e.g. `apr6`). The branch `autoresearch/<tag>` must not already exist.
2. **Create the branch**: `git checkout -b autoresearch/<tag>` from current master.
3. **Read the in-scope files**:
   - `program.md` — these instructions.
   - `dwm_stories.csv` — 241 Doctor Who stories with: chronological_order, story, doctor_number, year.
   - `predict.py` — the file you modify.
   - `score.py` — the scoring oracle. Read the function signatures and docstrings ONLY. Do NOT read the file body past the docstring, and do NOT attempt to infer or access the ground truth data it references.
4. **Initialize results.tsv**: Create with just the header row (the baseline is recorded after the first run).
5. **Confirm and go**.

## What you are doing

You are trying to predict how Doctor Who fans ranked 241 stories in a poll.
Rank 1 = the story fans rated best, rank 241 = the story fans rated worst.

**You do NOT know the poll results.** Your only feedback is the `normalized_score`
returned by `score.py` after each run (higher is better, max 1.0).

## Experimentation

**What you CAN do:**
- Modify `predict.py` — this is the only file you edit.
- Use any algorithm or heuristic based on the features in `dwm_stories.csv`:
  - `chronological_order` — broadcast order (1 = first ever, 241 = most recent in dataset)
  - `story` — story title (string only — do not use external knowledge about Doctor Who)
  - `doctor_number` — which Doctor (1–11 in this dataset)
  - `year` — year of broadcast (1963–2013)
- Use any standard library Python module (no third-party packages).

**What you CANNOT do:**
- Modify `score.py` or `dwm_stories.csv`. These are read-only.
- Read or infer the contents of `../dwm_poll_order.csv` or `../dwm_chronological.csv`. These are forbidden.
- Read the body of `score.py` beyond function signatures and docstrings.
- Use any knowledge about Doctor Who beyond what is in `dwm_stories.csv`.
- Import third-party packages.

**The goal**: maximise `normalized_score` (higher is better).

**The first run**: Run `predict.py` as-is to establish a random baseline.

## Running an experiment

```
python predict.py
```

The script prints:
```
score:            <int>
max_score:        1205
normalized_score: <float>
```

Redirect output to a log file:
```
python predict.py > run.log 2>&1
```

Extract the key metric:
```
grep "^normalized_score:" run.log
```

## Logging results

Log to `results.tsv` (tab-separated, NOT comma-separated).

Header and columns:
```
commit	normalized_score	status	description
```

1. git commit hash (short, 7 chars)
2. normalized_score (e.g. 0.023451)
3. status: `keep`, `discard`, or `crash`
4. short description of the heuristic tried

Example:
```
commit	normalized_score	status	description
a1b2c3d	0.016700	keep	baseline random shuffle
b2c3d4e	0.021300	keep	sort by doctor_number descending
c3d4e5f	0.018200	discard	sort by year ascending
```

Note: do NOT commit results.tsv — leave it untracked.

## The experiment loop

LOOP FOREVER:

1. Check the current git state (branch/commit).
2. Modify `predict.py` with an experimental heuristic.
3. `git commit`
4. Run: `python predict.py > run.log 2>&1`
5. Read results: `grep "^normalized_score:" run.log`
6. If grep is empty, run crashed. Check `tail -n 30 run.log` for the traceback.
7. Log to `results.tsv`.
8. If `normalized_score` improved, keep the commit (advance the branch).
9. If equal or worse, `git reset --hard HEAD~1` to discard.

**Timeout**: each run should complete in under 10 seconds. If it hangs, kill it and treat as crash.

**NEVER STOP**: Do not pause to ask the human whether to continue. Run indefinitely until manually interrupted.

**Simplicity criterion**: A tiny improvement that adds ugly complexity is not worth keeping.
A simplification that matches or beats the current best is always worth keeping.

## Heuristic ideas to explore

Features available: doctor_number, year, chronological_order, story title length/words.

Some directions (not exhaustive — be creative):
- Which Doctor era is rated highest on average?
- Do final stories of each Doctor's run score higher (regeneration stories)?
- Do stories from certain decades cluster at the top?
- Are longer story titles associated with quality?
- Does broadcast position within a Doctor's era matter (e.g. early vs late)?
- Can you score stories by how many "prestige" keywords appear in the title?
- Can combinations of features (e.g. doctor × year interaction) do better?
