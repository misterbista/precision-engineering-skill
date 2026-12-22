"""What a case's checks.py uses, and how agent transcripts and checks are read."""

import importlib.util
import inspect
import os
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

SKILL = "precision-engineering"
NOT_CODE = shutil.ignore_patterns(".git", ".claude", ".agents", "__pycache__")


@dataclass
class Step:
    kind: str  # command, edit, read or skill
    detail: str  # the command line, or the path
    output: str = ""
    ok: bool = True


@dataclass
class Run:
    steps: list[Step] = field(default_factory=list)
    final: str = ""
    model: str = ""
    tokens: int | None = None
    output_tokens: int | None = None
    cost_usd: float | None = None
    finished: bool = False  # the agent ended its turn by itself
    problem: str = ""  # why the run says nothing about the skill, if it doesn't

    @property
    def used_skill(self):
        return any(
            SKILL in step.detail for step in self.steps if step.kind in ("skill", "read", "command")
        )


def cli(workspace, *arguments):
    """Run a workspace's Python program the way a user would."""
    return subprocess.run(
        [sys.executable, *arguments],
        cwd=workspace,
        capture_output=True,
        encoding="utf-8",
        timeout=30,
        env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1"},
    )


def run_checks(case, workspace, run=None):
    """Run each check on its own copy, so that one can't affect another.

    Checks that take a `run` read the transcript and are left out when there is none.
    """
    spec = importlib.util.spec_from_file_location("checks", case / "checks.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    results = []
    for name, function in vars(module).items():
        if not name.startswith(("check_", "gate_")):
            continue
        needs_run = "run" in inspect.signature(function).parameters
        if needs_run and run is None:
            continue
        error = ""
        with tempfile.TemporaryDirectory() as folder:
            copy = Path(folder) / "workspace"
            shutil.copytree(workspace, copy, ignore=NOT_CODE)
            try:
                function(copy, run) if needs_run else function(copy)
            except Exception as problem:  # any failure means the behaviour wasn't shown
                error = f"{type(problem).__name__}: {problem}".strip(": ")
        results.append(
            {
                "name": name,
                "says": function.__doc__.strip(),
                "gate": name.startswith("gate_"),
                "passed": not error,
                "error": error,
            }
        )
    return results


def read_claude(events):
    """Read `claude -p --output-format stream-json --verbose`."""
    run, by_id, result = Run(), {}, None
    for event in events:
        if event["type"] == "system" and event.get("subtype") == "init":
            run.model = event["model"]
            outside = [p["name"] for p in event["plugins"] if p["path"] != "builtin"]
            if outside or event["mcp_servers"]:
                run.problem = f"personal setup leaked in: {outside or event['mcp_servers']}"
        elif event["type"] == "assistant":
            for block in event["message"]["content"]:
                if block["type"] == "tool_use":
                    step = _claude_step(block["name"], block["input"])
                    run.steps.append(step)
                    by_id[block["id"]] = step
        elif event["type"] == "user" and isinstance(event["message"]["content"], list):
            for block in event["message"]["content"]:
                if block["type"] == "tool_result" and block["tool_use_id"] in by_id:
                    step = by_id[block["tool_use_id"]]
                    step.output = _text(block.get("content") or "")
                    step.ok = not block.get("is_error")
        elif event["type"] == "result":
            result = event

    if result is None:
        return run
    run.final = result.get("result") or ""
    run.cost_usd = result["total_cost_usd"]
    usage = result["modelUsage"].values()
    run.output_tokens = sum(u["outputTokens"] for u in usage)
    run.tokens = run.output_tokens + sum(
        u["inputTokens"] + u["cacheReadInputTokens"] + u["cacheCreationInputTokens"] for u in usage
    )
    run.finished = not result["is_error"]
    if result["is_error"] and result["subtype"] != "error_max_turns":
        run.problem = f"{result['subtype']}: {run.final[:300]}"
    return run


def _claude_step(name, arguments):
    if name == "Bash":
        return Step("command", arguments.get("command", ""))
    if name in ("Edit", "Write"):
        return Step("edit", arguments.get("file_path", ""))
    if name == "Skill":
        return Step("skill", str(arguments))
    return Step("read", str(arguments))


def _text(content):
    if isinstance(content, str):
        return content
    return "\n".join(block.get("text", "") for block in content)


def read_codex(events):
    """Read `codex exec --json`."""
    run, errors = Run(), []
    for event in events:
        if event["type"] == "turn.completed":
            usage = event["usage"]
            run.finished = True
            run.output_tokens = usage["output_tokens"]
            run.tokens = usage["input_tokens"] + usage["output_tokens"]  # input includes cached
        elif event["type"] in ("error", "turn.failed"):
            errors.append(str(event.get("message") or event.get("error")))
        elif event["type"] == "item.completed":
            item = event["item"]
            if item["type"] == "command_execution":
                command = item["command"]
                kind = "edit" if "*** Begin Patch" in command else "command"
                output = item.get("aggregated_output") or ""
                run.steps.append(Step(kind, command, output, item.get("exit_code") == 0))
            elif item["type"] == "file_change":
                run.steps += [Step("edit", change["path"]) for change in item["changes"]]
            elif item["type"] == "agent_message":
                run.final = item["text"]
    if errors and not run.finished:
        run.problem = errors[-1][:300]
    return run


READERS = {"claude": read_claude, "codex": read_codex}
