[![make.fun](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rinu2347-max/cat-out-of-office/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rinu2347-max/cat-out-of-office/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

# Cat's Out-of-Office

A one-line out-of-office auto-reply, written by the cat.

## The entry (174 characters, one line)

> Out of office: asleep on your warm laptop; my $80 bed lost to a cardboard box. Bowl showing bottom = emergency, open a can. Shake the treats and I may open one eye. Not both.

The same text lives in [`entry.txt`](entry.txt), and [`main.py`](main.py)
writes it to the output directory (see [How to run](#how-to-run)).

## Why it works — setup / twist / escalation

The joke is a corporate auto-reply hijacked by cat priorities. Every clause
is a specific, recognisable cat behaviour rather than a generic "I'm
sleeping, leave me alone":

1. **Setup — "Out of office: asleep on your warm laptop"**
   The formal OOO framing collides immediately with the real reason for the
   absence. "Your" does quiet work: the laptop is warm *because* it is the
   human's, and the cat has claimed it. Anyone who has tried to work with a
   cat in the house has lost this exact battle.
2. **Twist — "my $80 bed lost to a cardboard box"**
   The expensive-bed-vs-free-box gag, but phrased as a result ("lost to")
   instead of a description, so it lands as a verdict. The price tag makes
   the loss measurable — and the human's.
3. **Escalation — "Bowl showing bottom = emergency, open a can"**
   The cat's emergency protocol, written like an incident runbook: a
   trigger condition (you can see the bottom of the bowl, i.e. it is
   "empty" by cat standards even though food remains) and a single
   required action. The `=` keeps the bureaucratic tone while the
   definition of "emergency" is pure cat.
4. **Punchline — "Shake the treats and I may open one eye. Not both."**
   The only escalation path offered to the sender, and it is deliberately
   stingy: treats buy *maybe* one eye. The two-word closer "Not both."
   is the hardest stop in the entry — it refuses even the imagined
   negotiation, which is the most cat sentence possible.

Density was the goal: four distinct cat beats (warm laptop, box over bed,
half-full bowl emergency / can opener, treat-shake summons) plus a
punchline, in 174 of the allowed 200 characters, with no filler clause.

## Candidates that didn't make it

| Candidate | Chars | Why it lost |
| --- | ---: | --- |
| "Thank you for your email. I am out of office, asleep on the warm laptop. I will not be reading it, unless it sounds like a can opener or my bowl drops below half full." | 167 | Clean, but only two beats (laptop, can/bowl) and no punchline; "thank you for your email" spends 25 characters on politeness the cat would never offer. |
| "Out of office: asleep on your warm laptop. For emergencies (bowl half full), shake the treat bag. For non-emergencies, shake it anyway and await judgement from my cardboard box." | 177 | Good symmetry, but the box is decoration here instead of a joke, and "await judgement" is generic cat-attitude filler. |
| "Auto-reply: I'm OOO, napping on your warm laptop. Urgent = bowl half full or can opener heard. Not urgent = everything else. Direct complaints to the cardboard box; my $80 bed is decorative." | 190 | Covers all beats but reads like a list; "everything else" and "is decorative" are weaker than a verdict ("lost to") and there is no closing punch. |
| "I am out of office, asleep on your warm laptop. My $80 bed remains unused; the cardboard box won. Half-full bowl = emergency, open a can. Shake treats for a possible one-eye reply." | 180 | Closest rival. Lost because "remains unused" is passive, "half-full" is the human's description (cats react to seeing the bowl's bottom), and "possible one-eye reply" trails off instead of slamming shut with "Not both." |
| "Out of office. Currently asleep on your warm laptop, ignoring my $80 bed for a cardboard box. If my bowl is half full, that's an emergency: open a can. If you shake treats, I may grace you with one eye." | 202 | Over the 200-character limit, and the two "if" clauses slow the escalation down. Trimming it produced the final entry. |

## How to run

```bash
python3 main.py
```

By default this writes the entry to `/output/entry.txt`. To write
somewhere else, set `MAKEFUN_OUTPUT_DIR`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Expected output:

```text
Wrote 174-character entry to /tmp/out/entry.txt
Out of office: asleep on your warm laptop; my $80 bed lost to a cardboard box. Bowl showing bottom = emergency, open a can. Shake the treats and I may open one eye. Not both.
```

No dependencies beyond the Python 3 standard library.

## Verification

```bash
# 1. The entry is exactly one line of 1-200 characters:
python3 -c "s=open('entry.txt',encoding='utf-8').read().rstrip('\n'); \
  assert '\n' not in s and 1 <= len(s) <= 200, len(s); print(len(s), 'chars, OK')"

# 2. main.py produces byte-identical entry text:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
diff <(tr -d '\n' < entry.txt) <(tr -d '\n' < /tmp/out/entry.txt) && echo identical
```

`main.py` also self-validates before writing and exits non-zero without
writing if the entry ever violates the rules.

## Edge cases

- **Length limit** — the entry is 174 characters, 26 under the 200 cap,
  so minor platform counting differences (e.g. counting the trailing
  newline) cannot push it over.
- **One line** — the entry contains no newline or carriage return;
  `main.py` rejects it if one is introduced. The written file ends with a
  single trailing newline, as text files conventionally do.
- **Encoding** — the entry is plain ASCII, a subset of UTF-8, so it
  survives any UTF-8 pipeline; `main.py` still validates strict UTF-8
  encodability and fails hard on invalid characters (e.g. lone
  surrogates from a bad edit).
- **Output directory** — `MAKEFUN_OUTPUT_DIR` is honoured when set;
  parent directories are created if missing. An empty/unset variable
  falls back to `/output`.
- **Idempotence** — re-running overwrites `entry.txt` with identical
  content; no appending, no state.

## Troubleshooting checklist

- [ ] `PermissionError` writing `/output/entry.txt` → set
      `MAKEFUN_OUTPUT_DIR` to a writable directory and re-run.
- [ ] `ValueError: entry must be exactly one line` → the `ENTRY` constant
      in `main.py` was edited to contain a newline; restore the one-line
      text from `entry.txt`.
- [ ] `ValueError: entry must be 1-200 characters` → an edit pushed the
      entry out of bounds; check the length with the verification command
      above.
- [ ] Output file looks empty or stale → confirm which directory was
      used; `main.py` prints the exact path it wrote to.
- [ ] Entry differs between `entry.txt` and the output → run the `diff`
      check above; `main.py`'s `ENTRY` constant is the source it writes.
- [ ] Before submitting, re-run the verification commands above once more and confirm the entry is still one line, 174 characters, and identical in `entry.txt` and the output.

## License

MIT — see [`LICENSE`](LICENSE).
