import sys

from contacts.directory import find_by_code
from contacts.entry import add_contact
from contacts.importer import import_contacts

COMMANDS = {
    "import": import_contacts,
    "add": lambda name, code: [add_contact(name, code)],
    "find": find_by_code,
}

if __name__ == "__main__":
    command, *arguments = sys.argv[1:]
    try:
        contacts = COMMANDS[command](*arguments)
    except ValueError as error:
        sys.exit(f"error: {error}")
    for contact in contacts:
        print(f"{contact['name']}|{contact['code']}")
