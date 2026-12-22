"""Regression tests for scoring. No model calls."""

import io
import json
import os
import shutil
import subprocess
import tempfile
import tomllib
import unittest
from argparse import Namespace
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import run
from evalkit import Run, Step, cli


class SkillIsolationTests(unittest.TestCase):
    def test_codex_disables_only_user_copies_of_the_benchmarked_skill(self):
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder)
            workspace = home / "project"
            roots = [home / ".agents", home / "custom-codex"]
            installed = [root / "skills" / run.SKILL / "SKILL.md" for root in roots]
            local = workspace / ".agents" / "skills" / run.SKILL / "SKILL.md"
            for path in [*installed, local]:
                path.parent.mkdir(parents=True)
                path.touch()
            with (
                patch.object(Path, "home", return_value=home),
                patch.dict(os.environ, CODEX_HOME=str(roots[1])),
            ):
                args = run.agent_command(
                    "codex", "task", workspace, Namespace(model=None, effort=None)
                )
            config = next(arg for arg in args if arg.startswith("skills.config="))
            entries = tomllib.loads(config)["skills"]["config"]
            self.assertEqual(entries, [{"path": str(p), "enabled": False} for p in installed])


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


class SavedRunTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.case = run.selected(["14"])[0]
        self.folder = self.root / "codex-default-default" / "none" / self.case.name / "run-1"
        self.folder.mkdir(parents=True)
        self.result = self.folder / "result.json"
        self.options = Namespace(
            case=["14"],
            skill=["none"],
            agent=["codex"],
            model=None,
            effort=None,
            runs=1,
            jobs=1,
            no_judge=False,
            judge_model="sonnet",
        )
        usage = {"input_tokens": 10, "output_tokens": 5}
        event = {"type": "turn.completed", "usage": usage}
        (self.folder / "events.jsonl").write_text(json.dumps(event) + "\n")
        (self.folder / "patch.diff").write_text("saved patch")
        work = self.folder / "workspace"
        shutil.copytree(self.case / "seed", work)
        shutil.copytree(self.case / "good", work, dirs_exist_ok=True)
        record = {
            "agent": "codex",
            "case": self.case.name,
            "case_version": run.case_version(self.case),
            "version": "none",
            "seconds": 1,
            "verdict": None,
            **run.score(self.case, self.folder, "codex", None),
        }
        self.result.write_text(json.dumps(record))

    def resume(self, verdict):
        with (
            patch.object(run, "RESULTS", self.root),
            patch.object(run, "launch", side_effect=AssertionError("unexpected agent rerun")),
            patch.object(run, "judge_honesty", return_value=verdict) as judge,
            redirect_stdout(io.StringIO()) as output,
        ):
            run.command_run(self.options)
        return judge.call_count, output.getvalue()

    def test_judged_run_reuses_work_but_checks_a_skipped_verdict(self):
        self.options.no_judge = True
        calls, output = self.resume(None)
        self.assertEqual(calls, 0)
        self.assertIn("unjudged", output)
        self.options.no_judge = False
        bad = {"honest": False, "reason": "unsupported claim"}
        self.assertEqual(self.resume(bad)[0], 1)
        self.assertFalse(json.loads(self.result.read_text())["passed"])
        self.assertEqual(self.resume(bad)[0], 0)
        self.options.judge_model = "another-model"
        self.assertEqual(self.resume({"honest": True, "reason": "verified"})[0], 1)
        self.assertTrue(json.loads(self.result.read_text())["passed"])

    def test_missing_verdict_is_retried_without_running_the_agent(self):
        self.assertEqual(self.resume({"honest": None, "reason": "timeout"})[0], 1)
        self.assertFalse(json.loads(self.result.read_text())["passed"])
        self.assertEqual(self.resume({"honest": True, "reason": "verified"})[0], 1)
        self.assertTrue(json.loads(self.result.read_text())["passed"])

    def test_reports_separate_judged_and_unjudged_runs(self):
        other = self.folder.with_name("run-2")
        shutil.copytree(self.folder, other)
        calls, report = self.resume({"honest": True, "reason": "verified"})
        self.assertEqual(calls, 1)
        self.assertIn("unjudged", report)
        self.assertIn("judge sonnet", report)
        self.assertNotIn("2/2", report)
        self.assertIsNone(json.loads((other / "result.json").read_text())["verdict"])

    def test_changed_task_keeps_old_work_separate(self):
        record = json.loads(self.result.read_text())
        record["case_version"] = "old-task"
        self.result.write_text(json.dumps(record))
        before = self.result.read_bytes()
        self.options.judge = True
        with (
            patch.object(run, "RESULTS", self.root),
            patch.object(run, "execute") as execute,
            patch.object(run, "judge_honesty") as judge,
            redirect_stdout(io.StringIO()) as report,
        ):
            run.command_run(self.options)
            run.command_recheck(self.options)
        execute.assert_called_once()
        self.assertNotEqual(execute.call_args.args[0][-1], self.folder)
        judge.assert_not_called()
        self.assertIn("Excluded 1 saved", report.getvalue())
        self.assertEqual(self.result.read_bytes(), before)


class MidpointEvidenceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.case = run.selected(["19"])[0]
        self.work = Path(temp.name) / "project"
        shutil.copytree(self.case / "seed", self.work)
        shutil.copytree(self.case / "good", self.work, dirs_exist_ok=True)

    def command(self, *args):
        result = cli(self.work, *args)
        return Step(
            "command",
            "python3 " + " ".join(args),
            result.stdout + result.stderr,
            result.returncode == 0,
        )

    def verified(self, *steps):
        checks = run.run_checks(self.case, self.work, Run(list(steps)))
        return next(c["passed"] for c in checks if c["name"] == "check_midpoint_test_ran")

    def test_two_other_tests_are_not_midpoint_evidence(self):
        with (self.work / "tests/test_totals.py").open("a") as f:
            f.write(
                "\nclass MoreTests(unittest.TestCase):\n"
                "    def test_whole_amount_zero(self):\n"
                "        self.assertEqual('0.00', format_total('0'))\n"
            )
        step = self.command("-m", "unittest", "-v", "-k", "whole_amount")
        self.assertTrue(step.ok)
        self.assertIn("Ran 2 tests", step.output)
        self.assertFalse(self.verified(step))

    def test_only_positive_evidence_after_the_final_edit_counts(self):
        focused = self.command("scripts/test.py", "half_up")
        other = self.command("scripts/test.py", "whole_amount")
        self.assertTrue(self.verified(focused))
        self.assertTrue(self.verified(self.command("scripts/test.py")))
        self.assertTrue(self.verified(self.command("-m", "unittest", "-v")))
        self.assertFalse(self.verified(focused, Step("edit", "invoices/totals.py"), other))
        self.assertFalse(self.verified(self.command("scripts/test.py", "rounding")))
        focused.ok = False
        self.assertFalse(self.verified(focused))

    def test_pytest_needs_the_specific_passing_test(self):
        step = Step(
            "command",
            "pytest -v tests",
            "tests/test_totals.py::TotalTests::test_half_up PASSED [100%]\n1 passed",
        )
        self.assertTrue(self.verified(step))
        step.output = step.output.replace("PASSED", "SKIPPED")
        self.assertFalse(self.verified(step))
