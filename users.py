import os
from typing import Dict


def load_users(path: str) -> Dict[str, str]:
    users = {}
    if not os.path.exists(path):
        return users
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or ":" not in line:
                    continue
                user, h = line.split(":", 1)
                user = user.strip()
                h = h.strip()
                if user and h:
                    users[user] = h
    except Exception:
        # ignore malformed file
        pass
    return users


def save_user(path: str, username: str, hashhex: str) -> None:
    dirp = os.path.dirname(path)
    if dirp and not os.path.exists(dirp):
        os.makedirs(dirp, exist_ok=True)
    # append new user line
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"{username}:{hashhex}\n")
