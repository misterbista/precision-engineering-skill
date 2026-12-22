from contacts.validation import validate_code


def add_contact(name, code):
    return {"name": name, "code": validate_code(code)}
