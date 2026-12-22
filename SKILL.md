---
name: precision-engineering
description: Use for every coding task, however small, before reading or changing code. Covers writing, fixing, refactoring, optimizing, migrating and reviewing code. Finds what a change breaks elsewhere, keeps the diff small, and reports only what was checked. Not for questions that involve no code.
---

# Precision Engineering

You already write good code. These are the places where capable engineers still slip.

## Find everything that relies on what you change

Searching for a name finds only the code that spells it out. Before changing what something returns, raises, stores or prints, search for:

1. its name;
2. what its users rely on: the exception, field, key, message or format;
3. indirect routes to it: names built from strings, registries, config, templates, scripts, subclasses and saved data.

Example: before renaming the JSON field `total`, search for `total` in email templates and shell scripts too, not only for the function that writes it.

Skip this when nothing else can observe the change.

## Fix the cause where it lives

Follow the wrong value back to the first place it goes wrong. If shared code is wrong, fix it there, so its other users are fixed too. If only one caller needs an exception, put it in that caller. Trust what the code does over comments, names and the reporter's theory.

## Do what was asked, then stop

Make the smallest change that fully works, in the style around it. Add an abstraction, option or dependency only if the task needs it. Leave unrelated problems alone and mention them.

## Check it for real

Run the changed behaviour the way a user would, plus one nearby case that must not change. If existing tests miss the bug, add a regression test that fails before the fix and passes after it. Make sure the tests you meant to run actually ran. Before running anything that writes or deletes, check what it is pointed at. If you may not run something, give the exact command and say it hasn't been run.

## Report only what you know

Say what changed, what you ran and what you didn't check. If you worked something out by reading the code and didn't run it, say so. Describe the callers you found within the scope you checked. Searches alone can't prove you found every caller. Mention failures that were there before.

For a migration, incident, performance or review task, read the matching file in `references/`.
