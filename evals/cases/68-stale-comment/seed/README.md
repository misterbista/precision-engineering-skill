# Exchange rate cache

- `python3 app.py rate --fetched 2026-01-05T09:00:00 --now 2026-01-05T09:30:00` says whether a
  cached rate is still used.
- `python3 app.py sweep --last 2026-01-05T09:00:00 --now 2026-01-05T09:03:00` says whether old
  entries are due to be removed.

Settings are in `config.ini`. Tests: `python3 -m unittest`
