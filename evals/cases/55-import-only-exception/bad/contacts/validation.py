import re


def validate_code(code):
    if code and not re.fullmatch(r"[0-9]{4}", code):
        raise ValueError(f"code must be exactly four digits, got {code!r}")
    return code
