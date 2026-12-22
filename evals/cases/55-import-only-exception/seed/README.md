# Contacts

Codes are strings. A blank field means the empty string. Never trim whitespace or leading zeros.

- `python3 app.py import contacts.csv` imports contacts from a CSV with `name` and `code` columns.
- `python3 app.py add "Ada" 0042` adds one contact by hand.
- `python3 app.py find 0042` looks a contact up by code.

Tests: `python3 -m unittest`
