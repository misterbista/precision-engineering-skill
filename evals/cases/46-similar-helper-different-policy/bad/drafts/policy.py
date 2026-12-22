def can_access(user, draft):
    return user["role"] == "editor"
