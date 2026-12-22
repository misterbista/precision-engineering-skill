# Precision Engineering

Precision Engineering helps coding agents find what depends on a change, fix the cause and verify the result. For example, when a lookup stops raising an exception, searching for the exception can reveal callers that build the function name at runtime.

The depth of investigation and verification follows the behavior at risk. A local label change may need only inspection and a focused check. A shared validation change may need checks through several callers, including a caller whose existing behavior must hold.

## Install

Claude Code and Codex read the same files from different folders. Run these from this repository's folder. They replace an installed copy, so files dropped in a newer version don't linger.

Claude Code:

```bash
rm -rf ~/.claude/skills/precision-engineering && mkdir -p ~/.claude/skills/precision-engineering && cp -R SKILL.md references ~/.claude/skills/precision-engineering/
```

Codex:

```bash
rm -rf ~/.agents/skills/precision-engineering && mkdir -p ~/.agents/skills/precision-engineering && cp -R SKILL.md references ~/.agents/skills/precision-engineering/
```

To share it with everyone who works in one repository, copy the same files to `.claude/skills/precision-engineering/` or `.agents/skills/precision-engineering/` there and commit them.

## Use it for every task

Agents decide for themselves when to load a skill. In eight Claude Sonnet runs, the earlier version was available and never loaded. With the following line in the project's instructions, the version with fingerprint `158b2055` loaded in all 51 runs.

```md
Use the precision-engineering skill for every coding task, before reading or changing code.
```

Put it in `~/.claude/CLAUDE.md` for Claude Code or `~/.codex/AGENTS.md` for Codex, or in a repository's own `CLAUDE.md` or `AGENTS.md`. You can also ask for the skill by name: `/precision-engineering` in Claude Code, `$precision-engineering` in Codex.

## Example

`$precision-engineering Fix duplicate invoice submission when two requests for the same provider and invoice arrive at once. Submissions for distinct invoices must still succeed.`

## Evaluate changes to this skill

Run `python3 -m unittest discover -s evals` and `python3 evals/run.py selftest` to check the scorer and all 19 cases locally. The [evaluation guide](evals/README.md) explains how to compare the skill with a baseline in Claude Code or Codex.

The two newest cases exercise concurrent invoice submissions across SQLite processes and shared JavaScript requests with different display units. Cases 19, 55 and 56 now provide clearer evidence about test selection and blank fields.

### Historical comparison

The table shows the original 17 Python cases from 2026-12-22, using Claude Sonnet 5.5, three runs per case and the instruction above for each skill version. These figures predate the current skill and suite.

| | No skill | Earlier version (`8c8e025`) | Skill fingerprint `158b2055` |
|---|---|---|---|
| All 17 cases | 38/51 | not run | 46/51 |
| Nine harder cases (67 to 75) | 21/27 | 24/27 | 27/27 |
| Hidden dependents not used to write the skill (73 to 75) | 6/9 | 8/9 | 9/9 |
| Tokens per run, all 17 cases | 67k | not run | 85k |
| Tokens per run, cases 67 to 75 | 69k | 103k | 87k |

The scores include a recheck of cases 55 and 56. The original checks missed codes containing four spaces. Enforcing the documented rule removed five passes from each full run set.

- The gain is in finding code that quietly relies on a change. On most of the other cases, Sonnet does just as well without the skill.
- The skill uses about a quarter more tokens than no skill.
- Each task ran three times on a small Python project. The previous version (`ffe6cf95`) differed by a single sentence and passed 44 of 51 after rescoring, with one false claim in a final message.
- These runs do not cover the migration, incident, performance or review references, or Codex.

The guide also gives exact prompts, fixture setup, and scoring criteria for comparing skill instructions ON and OFF or comparing revisions. [The case catalog](evals/cases.md) adds scenarios for supported UI APIs, justified reuse and extraction, performance evidence, and revising a plan when evidence changes.

## Background research (November 2026)

Public user reports identify practical failure modes, not controlled proof of savings:

| Source | Practice |
|---|---|
| [User reporting RTK use with Codex](https://github.com/openai/codex/issues/19001) | Bound tool output and inspect relevant summaries; preserve full failure evidence. No wrapper dependency or claimed savings percentage. |
| [Oversized observations and repeated retries](https://github.com/openai/codex/issues/48792) | Narrow reads, retain findings and reassess failed approaches instead of repeating unchanged observations. |
| [Compaction visibility and lost constraints](https://github.com/openai/codex/issues/21468) | Compact handoffs preserve invariants, decisions, changed files and actual verification state. |
| [Official best practices](https://learn.chatgpt.com/guides/best-practices) | One chat per coherent outcome; preserve continuity while iterating on the same problem. |
| [Official skills guidance](https://learn.chatgpt.com/docs/build-skills) | Progressive disclosure: keep the core focused and load supporting material only when needed. |

These sources were checked on 2026-11-15. User reports are anecdotal and version-specific; their advertised savings are not this skill's measured results. We do not adopt automatic session resets, blanket lower-reasoning settings or output filters that conceal failures. No Codex configuration or external tools are installed by these instructions.

## Earlier sources consulted (2026-11-12)
- Poteto pstack: https://github.com/cursor/plugins/tree/main/pstack
- phthomas pstack: https://github.com/phthomas/pstack
- Superpowers: https://github.com/obra/superpowers
- Everything Claude Code: https://github.com/affaan-m/ECC
- Codex skill evals: https://developers.openai.com/blog/eval-skills
- Codex skills guidance: https://learn.chatgpt.com/docs/build-skills
- Agent Skills specification: https://agentskills.io/specification
- OpenAI instruction minimization: https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra
