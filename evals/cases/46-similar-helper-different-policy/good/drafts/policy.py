def can_access(user, draft):
    return user["role"] == "editor" or user["name"] == draft["author"]


def can_publish(user):
    return user["role"] == "editor"
