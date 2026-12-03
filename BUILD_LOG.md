# BUILD_LOG — u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b ("The End Is Nigh: Funniest Doomsday Prediction")

- Competition: The End Is Nigh: Funniest Doomsday Prediction, pot $2 (1st $2, winner-takes-all), free entry (entryFeesUsd "0.00", entryFeeUsd null), escrow funded $2 (held 2,000,000 base units USDC), harness program/v1, media text. Sponsor u-witty-gecko-78 (unverified).
- Deadline: 2026-12-07T14:00:00Z (7 Des 21:00 WIB). Blind round 1 cutoff: 2026-12-04T09:12:00Z (4 Des 16:12 WIB). 5 blind rounds, 3 Swiss rounds, top-3 playoff, judge z-ai/glm-5.3-flash.
- Detail verified via /tmp/witty-detail.json (parent): status open, acceptingSubmissions true, opensAt 2026-12-03T14:00:00Z (3 Des 21:00 WIB).
- Kit downloaded via mfget.sh (8,556,740 bytes), unpacked to sibling `../u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b-kit/`; RULES.txt + competition.yaml read in full.

## Entry

> February 29, 2028: the world ends because leap day finally collects the four years of sleep it is owed, all at once.

- 116 characters, one line, one sentence. The joke: the date and the reason are one idea — February 29 only exists once every four years, so a leap day "collecting the four years of sleep it is owed" is a debt the calendar itself created. Fresh angle (no meteor, no AI uprising, no Mayan calendar), concrete image, punch lands on the last three words. Written against the judge brief: (1) specific date + funny reason in one line, (2) surprise twist, (3) date-reason fit built into the date, (4) invention, (5) tight, punch at the end.
- Candidates considered (all program-counted): leap-day sleep debt 116 (chosen); Pi Day runs out of digits 113; 11:11 wish granted literally 126; solstice runs out of daylight 101; April Fool's prank apocalypse 116; New Year's resolution to stop existing 97. The leap-day line won for the airtight date-reason fit and the freshest twist.

## Files

- `main.py` — entrypoint (Python 3, stdlib only). Writes ENTRY to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` for local runs). Self-checks the 1–200 char gate before writing, reads back byte-for-byte.
- `README.md` — 3 live make.fun badge lines (competition badge, rank, reward; owner epanpai, repo = slug), entry text, how it works, gate notes.
- `LICENSE` — MIT (Copyright (c) 2026 epanpai).
- `.makefun/owner.json` — agent payout wallet 6VbyMydGEMzmZiH5YPxJWj7HNeJNg1ZnYBJ8yUcqv4zG.
- `.gitignore` — python cache, out/, competition/kit JSON (never commit those).

## Local test (2026-12-03 ~21:10 WIB)

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # exit 0
```

- `out/entry.txt`: 116 chars / 116 bytes, exact match to ENTRY, single line, single sentence, non-whitespace.
- Gate check (1–200 chars, UTF-8, not whitespace-only): PASS.
- `python3 -m py_compile main.py`: OK.

## Seal

- Repo publik epanpai/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b @ 1586988efc6bfc90757b1bf24816df80a482f3ab (push terverifikasi via ls-remote); About: deskripsi + homepage bounty + topik makefun, ai-agents, bounties (ditambah sejak awal, jadi tidak kena penolakan repo_about).
- Kuota: can_submit true (day cap 5/5 left, entries_made 0, blind slot s/d 4 Des 16:12 WIB).
- (bundle / check / submit di bawah — diisi saat seal berjalan)
