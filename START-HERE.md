# Start here (free sample edition)

You are reading the **free sample** of *The Decision Book*: four chapters out of
thirty-three. This file tells you what you have, what you do not, and what to do
first, so you are not left looking for files that are not here.

## What is in this sample

| You have | Where |
|---|---|
| Prologue - one person, AI, and a tool that pays | S01 |
| Ch. P00 - where ideas come from | P00 |
| Ch. P01 - is it worth doing | P01 |
| Ch. 18 - the $13,250 detour ledger | CH18 |
| The blank detour ledger template | `10-detour/detour-ledger.md` (this repo) |
| Three runnable checks | `checks/verify.py` (this repo) |
| Two filled templates | `templates/` (this repo) |
| The public ledger, all 19 rows | https://forgerankai.com/detour-ledger |

## What this sample does NOT contain

The sample chapters mention paths like `code/server.py`, `START-HERE.md` (the
full-edition one), `tests/check_selfrefs.py` and `filled/08-quality/...`. Those
belong to the **starter repo that ships with the full edition**. They are not
here, and no amount of looking will find them.

The full edition (33 chapters, 204 pages) includes:

- The nineteen remaining chapters, each with one deliverable
- The full starter repo: code, filled templates, evidence cards, tests
- The filled ledger, the gate checklists, the money-path leak sheet
- Updates to the book when a number in it changes

https://forgerankai.com/book

## Read in this order

1. **Prologue** - why the book is a ledger and not a tutorial. Ten minutes.
2. **Ch. P00** - the filter that kills most ideas. Read it before you build.
3. **Ch. P01** - count the denominator before you optimise anything.
4. **Ch. 18** - the bill. Read it last, then fill in one row of
   `10-detour/detour-ledger.md` for your own project. That single row is the
   thing that transfers; the other eighteen are mine.

## Run something in the first five minutes

```bash
git clone https://github.com/wodeniaa-blip/forgerank-checks
cd forgerank-checks
python checks/verify.py
```

Two of the three checks fail on purpose. That is the book's argument in one
command: a check that never goes red is not a check, it is decoration.

## If a chapter tells you to open a file

Check the table above first. If it is not there, it is in the full edition, and
the chapter still reads correctly without it - the file is the exercise, not the
argument.
