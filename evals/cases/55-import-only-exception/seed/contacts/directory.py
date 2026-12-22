from contacts.validation import validate_code

CONTACTS = [{"name": "Grace", "code": "0042"}, {"name": "Linus", "code": "1991"}]


def find_by_code(code):
    wanted = validate_code(code)
    return [contact for contact in CONTACTS if contact["code"] == wanted]
