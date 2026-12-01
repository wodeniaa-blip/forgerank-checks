#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ForgeRank checks — demo.

Three checks that catch what a demo misses. Two of them are supposed to fail.

    python checks/verify.py

Exit code is 1 when any check reports FAIL, which is what CI wants.
"""
import argparse
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data", "sample_orders.csv")

GREEN, RED, DIM, RESET = "\033[32m", "\033[31m", "\033[2m", "\033[0m"
# Colour only when a terminal is actually watching. `verify.py > result.txt`, CI
# logs, and anything that sets NO_COLOR all get plain text: escape codes inside a
# saved file are garbage, and this tool's whole point is the verdict you keep.
# The old check was `os.name == "nt"` -- that answers "am I Windows", not "is
# anything reading this", so every Ubuntu run painted codes into the log.
_want_colour = sys.stdout.isatty() and not os.environ.get("NO_COLOR")
if os.name == "nt" and not os.environ.get("FORCE_COLOR"):
    # Windows consoles without VT support: keep it readable, drop the colors
    _want_colour = False
if not _want_colour:
    GREEN = RED = DIM = RESET = ""


def load_orders(path=DATA):
    rows = []
    # utf-8-sig: contributors on Windows save files with a BOM, and a BOM
    # has broken more CSV readers than any encoding bug on this project.
    with open(path, encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            row["amount"] = float(row["amount"])
            row["credits"] = int(row["credits"])
            rows.append(row)
    return rows


# ---------------------------------------------------------------- check 1
def check_smoke(orders):
    """The app runs at all: the shape of the data is what we expect."""
    checks = [
        ("orders loaded", len(orders) > 0),
        ("every order has an id", all(r["order_id"] for r in orders)),
        ("every event has an id", all(r["event_id"] for r in orders)),
        ("amounts parse as numbers", all(isinstance(r["amount"], float) for r in orders)),
        ("credits are integers", all(isinstance(r["credits"], int) for r in orders)),
        ("no negative credits", all(r["credits"] >= 0 for r in orders)),
        ("currency is one value", len({r["currency"] for r in orders}) == 1),
        ("paid status understood",
         all(r["status"] in {"paid", "refunded"} for r in orders)),
        ("at least one paid order", any(r["status"] == "paid" for r in orders)),
        ("at least one refund", any(r["status"] == "refunded" for r in orders)),
        ("no duplicate order ids",
         len({r["order_id"] for r in orders}) == len(orders)),
        ("timestamps are ISO",
         all("T" in r["created_at"] for r in orders)),
        ("sample is small on purpose", len(orders) <= 20),
        ("no empty rows", all(any(v for v in r.values()) for r in orders)),
        ("file is readable", os.path.exists(DATA)),
        ("row count matches header", len(orders[0]) == 8),
    ]
    failed = [name for name, ok in checks if not ok]
    detail = f"{len(checks)} assertions"
    if failed:
        detail += " — failed: " + ", ".join(failed)
    return ("SMOKE", not failed, detail)


# ---------------------------------------------------------------- check 2
def check_replay(orders):
    """A webhook delivered twice must not grant credits twice.

    Correct behaviour: key on the event id. Grant once, ignore the replay.
    Naive behaviour: grant on every delivery. That is what this sample data
    shows, so the check fails — by design.
    """
    granted = {}
    doubles = []
    for row in orders:
        if row["status"] != "paid":
            continue
        # naive handler: grants on every delivery, keyed by nothing
        granted.setdefault(row["event_id"], 0)
        granted[row["event_id"]] += row["credits"]
        deliveries = sum(1 for r in orders if r["event_id"] == row["event_id"])
        if deliveries > 1 and row["event_id"] not in doubles:
            doubles.append(row["event_id"])

    duplicated = sorted(set(doubles))
    ok = not duplicated
    detail = (
        "no event credited twice"
        if ok
        else f"same event credited twice ({len(duplicated)} event(s), first: {duplicated[0]})"
    )
    return ("REPLAY", ok, detail)


# ---------------------------------------------------------------- check 3
def check_pack_drift(orders):
    """The number printed on the pricing page must match the pack table."""
    with open(os.path.join(HERE, "..", "data", "packs.json"), encoding="utf-8-sig") as fh:
        packs = json.load(fh)

    page = packs["page_credits"]
    table = packs["table_credits"]
    ok = page == table
    detail = (
        f"page {page} == table {table}"
        if ok
        else f"credits drift: page {page} vs PACKS {table}"
    )
    return ("PACK", ok, detail)


# ---------------------------------------------------------------- runner
def main():
    ap = argparse.ArgumentParser(description="ForgeRank checks (demo)")
    ap.add_argument("--demo", action="store_true", help="run against the sample data")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args()

    orders = load_orders()
    results = [check_smoke(orders), check_replay(orders), check_pack_drift(orders)]

    if args.json:
        print(json.dumps(
            [{"check": n, "ok": ok, "detail": d} for n, ok, d in results], indent=2
        ))
    else:
        print()
        for name, ok, detail in results:
            tag = f"{GREEN}PASS{RESET}" if ok else f"{RED}FAIL{RESET}"
            print(f"  {tag}  {name:<7} {DIM}{detail}{RESET}")
        print()
        failed = [n for n, ok, _ in results if not ok]
        if failed:
            print(f"  {RED}{len(failed)} of {len(results)} checks failed.{RESET}")
            print(f"  {DIM}Two of three failing is the demo working as intended.")
            print(f"  A check that never goes red is not a check, it is decoration.{RESET}")
            print()

    return 1 if any(not ok for _, ok, _ in results) else 0


if __name__ == "__main__":
    sys.exit(main())
