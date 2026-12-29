"""Apply queued visitor moves, then redraw the cluster and the README.

Reads a JSON array of issues ({number, title, user}) on stdin and prints one
JSON line per issue ({number, reply}). Titles and logins are untrusted: a title
must match the pattern below exactly and is never passed to a shell.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import draw
import raft

STATE = Path(__file__).with_name("state.json")
TITLE = re.compile(r"raft\|(?:(crash|restart)\|([1-5])|(write))")
LOGIN = re.compile(r"[A-Za-z0-9-]{1,39}")
MAX_ENTRIES = 400  # no log compaction here, so start again after this many


def parse(title: str) -> tuple[str, int | None] | None:
    m = TITLE.fullmatch(title)
    if not m:
        return None
    return (m[1], int(m[2])) if m[1] else (m[3], None)


def author(login: str | None) -> str:
    return login if login and LOGIN.fullmatch(login) else "someone"


def load() -> raft.Cluster:
    return raft.Cluster(json.loads(STATE.read_text())) if STATE.exists() else raft.Cluster.boot()


def main() -> None:
    cluster = load()
    for issue in json.load(sys.stdin):
        move = parse(issue["title"])
        if move is None:
            reply = "That title isn't a move I understand. Use the buttons on the profile page."
        else:
            if max(len(n.log) for n in cluster.nodes.values()) >= MAX_ENTRIES:
                cluster = raft.Cluster.boot()
            reply = cluster.apply(*move, author(issue["user"]))
            reply = f"{reply[0].upper()}{reply[1:]}.\n\n[Back to the cluster](https://github.com/{draw.REPO})"
        print(json.dumps({"number": issue["number"], "reply": reply}))
    STATE.write_text(json.dumps(cluster.to_dict(), separators=(",", ":")) + "\n")
    draw.write_all(cluster)


if __name__ == "__main__":
    main()
