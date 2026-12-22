---
name: precision-engineering
description: Use before reading or changing code for any coding task, including debugging, refactoring, migration, performance work and review. Trace indirect callers, preserve existing behaviour outside the request and verify the result. Skip questions that involve no code.
---

# Precision Engineering

Identify what must change and what must still work. Scale the investigation to what other code or users can observe.

Read the relevant guides before choosing a fix or reviewing a change. More than one can apply.

- [Incidents and concurrency](references/incident.md) for races, simultaneous requests, duplicate delivery, retries and production incidents.
- [Migration](references/migration.md) for changes to stored data, schemas or contracts across versions.
- [Performance](references/performance.md) for measuring and improving speed or resource use.
- [Code review](references/review.md) for assessing a change. Leave the files untouched unless asked to edit them.

## Trace the contract

Before changing what something returns, raises, stores or prints, check three kinds of dependency.

1. Its name and direct callers.
2. What callers rely on, such as an exception, field, key, message or format.
3. Indirect uses through generated names, registries, configuration, templates, scripts, subclasses and saved data.

For example, before renaming a JSON field, search templates and scripts for the field itself. Check whether older records must still load. Skip searches that cannot affect the decision.

## Fix the cause

Follow the wrong value back to the first place it goes wrong. Test the reporter's theory against the code. Fix a shared rule at its owner. Keep a caller-specific exception in that caller.

Make the smallest complete change in the surrounding style. Reuse an existing implementation when its rules fit. Check unfamiliar APIs against the installed version. Preserve unrelated edits.

## Verify the result

Before running anything that writes or deletes, confirm the effective target is authorized. Use disposable data for destructive checks.

Exercise the changed behaviour through its normal entry point and check a nearby case that must stay unchanged. For a shared change, cover each distinct contract at risk. If existing tests miss a bug, add a regression test that fails for the original reason and passes after the fix. Confirm the intended tests ran against the final code. For filtered runs, check which tests passed.

## Report the evidence

Say what changed, what you ran and any material gaps. Distinguish inspection from execution. Describe callers within the scope you checked. Searches alone can't prove you found them all. Identify pre-existing failures when you have baseline evidence. If a check was blocked, give the command and say it remains unrun.
