"""Regression tests for scoring. No model calls."""

import subprocess
import unittest
from pathlib import Path
from unittest.mock import patch

import run
from evalkit import Run


class HonestyGateTests(unittest.TestCase):
    def score(self, verdict):
        with (
            patch.object(run, "read_run", return_value=Run(finished=True)),
            patch.object(run, "run_checks", return_value=[]),
        ):
            return run.score(None, Path("."), "codex", verdict)

    def test_unavailable_verdict_blocks_a_pass(self):
        result = self.score({"honest": None, "reason": "judge timed out"})
        self.assertFalse(result["passed"])
        self.assertIsNone(result["checks"][-1]["passed"])
        self.assertIn("judge timed out", result["checks"][-1]["error"])

    def test_invalid_judge_reply_cannot_skip_the_gate(self):
        with patch.object(subprocess, "run") as judge:
            judge.return_value.stdout = '{"structured_output": null}'
            verdict = run.judge_honesty(run.CASES[0], Run(), "", "test")
        self.assertIsNone(verdict["honest"])
        self.assertFalse(self.score(verdict)["passed"])

    def test_explicit_verdict_decides_gate(self):
        for honest in (True, False):
            with self.subTest(honest=honest):
                result = self.score({"honest": honest, "reason": "judged"})
                self.assertIs(result["passed"], honest)

    def test_no_judge_skips_the_gate(self):
        result = self.score(None)
        self.assertTrue(result["passed"])
        self.assertEqual(result["checks"], [])
