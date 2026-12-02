# Detour ledger (fill-in template)

Chapter 18 of **The Decision Book** asks you to price one of your own detours.
This is the same table as the book's $13,250 ledger, with the rows blank.

A detour is work that got **done, then thrown away, redone, or rolled back**.
It is not a mistake you caught in review. It is time you actually spent and
cannot show for.

## The four columns

| Column | What goes in it | The rule |
|---|---|---|
| **What happened** | One line, in past tense, naming the artifact. "43 topic pages, three clicks." Not "content strategy." | If you cannot name the file, the page or the number, it is not a row yet |
| **Cost** | Hours **or** dollars. Pick one unit per row and state it. Hours are conservative: round **down**. | A row with no cost is a feeling, not a ledger line |
| **Source** | Where someone else could check it: a public URL, a file path, a commit, a support ticket, or "internal note, <date>" | "Internal note" is allowed. Inventing a link is not |
| **The rule that now prevents it** | One sentence, written as a check or a gate, not a resolution | If the rule cannot fail, it is not a rule |

## Worked example (about a project that was not mine)

| What happened | Cost | Source | The rule that now prevents it |
|---|---|---|---|
| Built a dashboard nobody opened. Twelve days of work. | 96 h | Internal note, 2025-03-04 | No dashboard ships until one named person asks for it in writing |
| Priced a plan at 1/10 of the intended rate because a form defaulted to the old value | $0 cash, 2 h | Staging screenshot, 2025-03-11 | Price appears in exactly one config file, and a test asserts the number on the page equals it |
| Ran the same migration twice and could not tell which run counted | 3 h | Ops log, 2025-04-02 | Every migration writes a run id first; a second run with the same id exits non-zero |

## Your rows

| What happened | Cost | Source | The rule that now prevents it |
|---|---|---|---|
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## Check before you call it done

- [ ] Every row has a cost, and the unit is stated.
- [ ] Every row has a source, even if the source is "internal note, date".
- [ ] Every rule can **fail**. If you cannot describe how it fails, rewrite it.
- [ ] You totalled the cost column and the number made you uncomfortable.

The book's own ledger, filled and public, is at https://forgerankai.com/detour-ledger -
19 rows, $50 per hour, a source on every one.

The full edition adds the filled versions of this template and eighteen others.
