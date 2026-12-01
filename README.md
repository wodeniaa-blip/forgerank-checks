# ForgeRank checks

The checks that catch what a demo misses.

Most AI-built products pass the demo and fail the user. This repo is the small
set of checks worth running before you charge anyone money — the same shape of
check behind a $13,250 detour ledger.

**Two of the three checks below are supposed to fail.** That is the feature.
A check that never goes red is not a check, it is decoration.

## 60 seconds, watch it go red

```bash
git clone https://github.com/wodeniaa-blip/forgerank-checks
cd forgerank-checks
python checks/verify.py
```

You should see:

```
  PASS  SMOKE   16 assertions
  FAIL  REPLAY  same event credited twice (1 event(s), first: evt_8842)
  FAIL  PACK    credits drift: page 80 vs PACKS 75

  2 of 3 checks failed.
```

No dependencies. Python 3.10+. Exit code is `1` when anything fails, which is
what a CI step wants.

## What each check catches

| Check | Catches | What it costs when missing |
|---|---|---|
| `SMOKE` | the data is the shape the code assumes | a deploy that 500s on the first real user |
| `REPLAY` | the same webhook delivered twice, granting twice | double-granted credits, and a refund |
| `PACK` | the number printed on the page disagreeing with the pack table | a chargeback you lose |

The sample data in `data/sample_orders.csv` contains one duplicated event
(`evt_8842`) and one credit mismatch (`80` on the page, `75` in the table).
Both are deliberate.

## Why this exists

I built a small SaaS with AI, in public. Nineteen detours cost $13,250, priced
at $50/hour, every row sourced. These checks are what each detour taught me to
run first.

- The full ledger: https://forgerankai.com/detour-ledger
- The method, 33 chapters: https://forgerankai.com/book

## Using it on your own project

Copy `checks/verify.py` and rewrite the three `check_*` functions against your
own data. Keep the output format:

```
  PASS|FAIL  NAME  detail
```

Keep the exit code honest. Keep at least one check that fails until you have
earned the green.

Two templates are included, free:

- `templates/price-card.md` — the four floors a price has to clear
- `templates/gate-checklist.md` — a gate is binary, or it is a review

## Tests

```bash
python -m unittest discover -s tests -v
```

The tests assert the demo fails in exactly the documented way. If someone
"fixes" the sample data so everything passes, CI fails — because a demo that
always passes has stopped proving anything.

## Contributing

If one of these caught a real bug or saved you a refund, open an issue and say
which one. I add the good ones and credit you.

## License

MIT for the code. The templates are free to use, including in client work.
