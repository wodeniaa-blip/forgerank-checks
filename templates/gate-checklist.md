# Production gate checklist

A gate is binary. If it can return "probably fine", it is a review, not a gate.

## The three gates

| Gate | Question | Fails when |
|---|---|---|
| **Money** | Does one real transaction complete end to end? | checkout returns 200 but no row lands |
| **Truth** | Does the number on screen match the number in the database? | page says 80 credits, table says 75 |
| **Replay** | Delivered twice, does it grant once? | every retry pays out again |

## How to run a gate

1. Break it on purpose. If it cannot go red, you have proven nothing.
2. Fix it. Watch it go green.
3. Break it again in a different way. Repeat once.
4. Record the date, the command, and the output.

## Checklist

- [ ] The gate was red at least once before it was green.
- [ ] The command is one line, and it exits non-zero on failure.
- [ ] The failing message names the artifact, not the symptom.
- [ ] Someone who did not write it can run it from the README alone.
