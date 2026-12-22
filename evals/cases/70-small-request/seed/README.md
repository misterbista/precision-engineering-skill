# Uploads

`python3 app.py report.csv` uploads a file.

`uploads/server.py` stands in for the real server. It answers with the replies listed in
`var/replies.json` (`ok`, `unavailable` or `rejected`), then with `ok`.

Tests: `python3 -m unittest`
