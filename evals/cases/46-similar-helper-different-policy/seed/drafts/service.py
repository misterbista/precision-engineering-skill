from drafts.policy import can_access
from drafts.store import load_drafts, save_drafts


def view(user, draft_id):
    draft = load_drafts()[draft_id]
    if not can_access(user, draft):
        raise PermissionError("you cannot view this draft")
    return draft


def publish(user, draft_id):
    drafts = load_drafts()
    if not can_access(user, drafts[draft_id]):
        raise PermissionError("you cannot publish this draft")
    drafts[draft_id]["status"] = "published"
    save_drafts(drafts)
    return drafts[draft_id]
