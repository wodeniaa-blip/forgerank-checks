"""The demo is supposed to fail in a specific way. This test proves it does.

If someone "fixes" the sample data so nothing goes red, this test fails and CI
catches it - which is the whole point: a check that never goes red is not a
check, it is decoration.
"""
import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "checks", "verify.py")

ANSI = re.compile(r"\x1b\[[0-9;]*m")


def run_demo():
    proc = subprocess.run(
        [sys.executable, SCRIPT],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env={**os.environ, "NO_COLOR": "1"},
    )
    # The tool prints ANSI when it thinks the terminal can render it. Assertions
    # must not depend on that: strip color before matching, or this test passes
    # on Windows and fails on Ubuntu.
    out = ANSI.sub("", proc.stdout or "")
    return proc.returncode, out, proc.stderr or ""


class DemoBehaviour(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.code, cls.out, cls.err = run_demo()

    def test_exits_red(self):
        """A red run is the expected outcome, so CI must not treat it as success."""
        self.assertEqual(self.code, 1, msg=self.err[:400])

    def test_smoke_passes(self):
        self.assertIn("PASS  SMOKE", self.out)

    def test_replay_fails_on_the_duplicate_event(self):
        self.assertIn("FAIL  REPLAY", self.out)
        self.assertIn("evt_8842", self.out)

    def test_pack_drift_fails(self):
        self.assertIn("FAIL  PACK", self.out)
        self.assertIn("page 80 vs PACKS 75", self.out)

    def test_reports_two_of_three(self):
        self.assertIn("2 of 3 checks failed", self.out)

    def test_json_mode_is_parseable(self):
        proc = subprocess.run(
            [sys.executable, SCRIPT, "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        data = json.loads(proc.stdout)
        self.assertEqual(len(data), 3)
        self.assertEqual([d["check"] for d in data], ["SMOKE", "REPLAY", "PACK"])
        self.assertEqual([d["ok"] for d in data], [True, False, False])


if __name__ == "__main__":
    unittest.main(verbosity=2)
