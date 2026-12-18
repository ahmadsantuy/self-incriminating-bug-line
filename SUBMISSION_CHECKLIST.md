# Submission Checklist — Self-Incriminating Bug Lines: The Long Comedy Jam

Bounty: `u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b`
Owner: ahmadsantuy · Referral: wsp2r65s · Free entry, $2, 10 paid places
Deadline: 2026-12-20T09:35Z (17:35 WITA); next blind round 2026-12-19T09:34:31Z

## Final entry (exact)

> Backup failed because I stored it on the drive I formatted to make room for the backup.

- Characters: **87 / 200** (sealed gate 1–200 UTF-8 characters)
- Bytes written to `entry.txt` (UTF-8 + trailing newline): **88 / 200**

## Compliance checklist — every judge rule mapped

Judge brief (competition.yaml, read word for word): deadpan comedy editor;
pick the funnier bug-report subject line. Criteria in order:

| # | Criterion | How the entry complies |
|---|---|---|
| 1 | On subject: subject line of a software bug report, reporter obviously to blame | Opens as a bug subject ("Backup failed because…") and the reporter caused it |
| 2 | Laugh lands for an ordinary reader, from the situation, not a tech in-joke | Circular self-sabotage anyone understands: formatting the drive meant to hold the backup |
| 3 | Reporter's blunder unmistakable from the line alone, as if unnoticed | "I stored it on the drive I formatted" — the reporter states the cause without seeing it |
| 4 | Sharp and quick, one breath, no setup/explaining, turn on last words | One sentence; the turn lands on the final words "for the backup" |
| 5 | Concrete, fresh details, specific silly mistake, no stock computer joke | Specific mechanism (formatted drive to make room), no password/traffic/stock gag |

Sponsor brief: one funny line, sharp, quick in one breath, funny to a
general audience, unmistakably self-incriminating, free to enter — all met.
Gate: UTF-8, 87 characters, not whitespace. Output deterministic to
`MAKEFUN_OUTPUT_DIR/entry.txt`, mode `0644`, byte guard ≤200.

## Tournament summary (24 fresh candidates)

Killed: tech in-jokes needing tracker knowledge, stock password/WiFi gags,
lines where the app (not the reporter) was at fault, label/abstract closers,
and any needing a second sentence to land.

Top three after head-to-head + density round:

1. **Winner** — backup stored on the drive formatted to make room for it.
   Purest circular blunder; ordinary-reader laugh; snap on the last words.
2. **Runner-up** — "App deleted my 4,000 photos after I selected all and
   emptied Trash to be thorough." Strong ledger, but deletion gags are
   common in this field and "to be thorough" explains rather than turns.
3. **Third** — "Undo won't undo the hour I spent carefully deleting the
   wrong folder." Sharp, but "undo" leans slightly tech and the blunder is
   less circular than the winner's.

Internal tournament result only means the winner passed my screen against
the brief and judge criteria; it is not a prediction against the full field.

## Build / grader checklist

- [x] Fresh build; no old package files read
- [x] `main.py` writes `entry.txt` to `MAKEFUN_OUTPUT_DIR` (default `/output`)
- [x] Mode `0644`, deterministic bytes, byte guard via separate file-tool edit
- [x] README owner ahmadsantuy, referral wsp2r65s, three live badges
- [x] LICENSE MIT
- [ ] GitHub repo / bundle / submit — parent agent, after Ahmad package approval
