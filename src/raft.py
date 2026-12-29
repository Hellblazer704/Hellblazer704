"""A small, deterministic Raft that lives in a profile README.

Five nodes, persistent logs, crash failures only. Time is a tick counter and
RPCs are delivered instantly, so a state plus an event always gives the same
result. Log compaction, membership changes and partitions are left out; see
https://github.com/Hellblazer704/raftkv for an implementation that does more.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field

NODES = (1, 2, 3, 4, 5)
QUORUM = len(NODES) // 2 + 1
SETTLE_TICKS = 60
ELECTION_TICKS = (10, 20)  # randomised per node, Raft section 5.2


@dataclass
class Node:
    # Durable: survives a crash.
    id: int
    term: int = 0
    voted_for: int | None = None
    log: list = field(default_factory=list)  # [term, write number, author]
    # Volatile: reset by a crash.
    up: bool = True
    role: str = "follower"
    commit: int = 0
    timer: int = 0

    def last(self) -> tuple[int, int]:
        """(term, index) of the last entry, for the section 5.4.1 check."""
        return (self.log[-1][0] if self.log else 0, len(self.log))


class Cluster:
    def __init__(self, state: dict | None = None):
        state = state or {}
        self.step = state.get("step", 0)
        self.writes = state.get("writes", 0)
        self.acked = state.get("acked", [])  # writes the cluster confirmed
        self.stats = state.get("stats", {"crashes": 0, "elections": 0})
        self.players = state.get("players", [])
        self.history = state.get("history", [])
        self.nodes = {n: Node(n) for n in NODES}
        for raw in state.get("nodes", []):
            self.nodes[raw["id"]] = Node(**raw)
        self.trace: list[str] = []
        self.rng = random.Random(0)

    @classmethod
    def boot(cls) -> "Cluster":
        """A new cluster that has already elected its first leader."""
        c = cls()
        c.rng = random.Random(0)
        for n in c.nodes.values():
            c._reset_timer(n)
        c._settle()
        return c

    def to_dict(self) -> dict:
        return {
            "step": self.step,
            "writes": self.writes,
            "acked": self.acked,
            "stats": self.stats,
            "players": self.players,
            "history": self.history,
            "nodes": [vars(n) for n in self.nodes.values()],
        }

    # -- queries -----------------------------------------------------------

    def live(self) -> list[Node]:
        return [n for n in self.nodes.values() if n.up]

    def leader(self) -> Node | None:
        leaders = [n for n in self.live() if n.role == "leader"]
        return max(leaders, key=lambda n: n.term) if leaders else None

    def available(self) -> bool:
        return self.leader() is not None and len(self.live()) >= QUORUM

    # -- events ------------------------------------------------------------

    def apply(self, action: str, node: int | None, author: str) -> str:
        """Run one visitor action, let the cluster settle, return a summary."""
        self.step += 1
        self.rng = random.Random(self.step)
        self.trace = []
        if action == "crash":
            self._crash(self.nodes[node])
        elif action == "restart":
            self._restart(self.nodes[node])
        elif action == "write":
            self._write(author)
        else:
            raise ValueError(f"unknown action {action!r}")
        self._settle()
        if author not in self.players:
            self.players.append(author)
        summary = "; ".join(self.trace) or "nothing changed"
        self.history = [[self.step, author, summary], *self.history][:6]
        return summary

    def _settle(self) -> None:
        for _ in range(SETTLE_TICKS):
            self._tick()
        self._acknowledge()
        self.check()

    def _crash(self, n: Node) -> None:
        if not n.up:
            self.trace.append(f"n{n.id} was already down")
            return
        was_leader = n.role == "leader"
        n.up, n.role, n.commit = False, "follower", 0
        self.stats["crashes"] += 1
        self.trace.append(f"crashed n{n.id}" + (", the leader" if was_leader else ""))
        if len(self.live()) == QUORUM - 1:
            self.trace.append("majority lost, writes stall")

    def _restart(self, n: Node) -> None:
        if n.up:
            self.trace.append(f"n{n.id} was already up")
            return
        n.up = True
        self._reset_timer(n)
        self.trace.append(f"restarted n{n.id}")

    def _write(self, author: str) -> None:
        leader = self.leader()
        if leader is None:
            self.trace.append("write refused, no leader")
            return
        self.writes += 1
        leader.log.append([leader.term, self.writes, author])
        self.trace.append(f"write #{self.writes} sent to n{leader.id}")

    # -- protocol ----------------------------------------------------------

    def _reset_timer(self, n: Node) -> None:
        n.timer = self.rng.randint(*ELECTION_TICKS)

    def _tick(self) -> None:
        for n in self.live():
            if n.role == "leader":
                self._replicate(n)
        for n in self.live():
            if n.role == "leader":
                continue
            n.timer -= 1
            if n.timer <= 0:
                self._campaign(n)

    def _campaign(self, c: Node) -> None:
        c.term += 1
        c.role, c.voted_for = "candidate", c.id
        self._reset_timer(c)
        votes = 1
        for peer in self.live():
            if peer is c:
                continue
            if peer.term > c.term:
                c.term, c.role, c.voted_for = peer.term, "follower", None
                return
            if peer.term < c.term:
                peer.term, peer.role, peer.voted_for = c.term, "follower", None
            if peer.voted_for in (None, c.id) and c.last() >= peer.last():
                peer.voted_for = c.id
                self._reset_timer(peer)
                votes += 1
        if votes >= QUORUM:
            c.role = "leader"
            # An entry of its own term lets the leader commit older ones
            # without breaking the section 5.4.2 rule.
            c.log.append([c.term, 0, ""])
            self.stats["elections"] += 1
            self.trace.append(f"n{c.id} elected in term {c.term} with {votes} votes")
            self._replicate(c)

    def _replicate(self, leader: Node) -> None:
        for peer in self.live():
            if peer is leader:
                continue
            if peer.term > leader.term:
                leader.term, leader.role = peer.term, "follower"
                leader.voted_for = None
                self._reset_timer(leader)
                return
            if peer.term < leader.term:
                peer.term, peer.voted_for = leader.term, None
            peer.role = "follower"
            self._reset_timer(peer)
            keep = 0
            for mine, theirs in zip(leader.log, peer.log):
                if mine[0] != theirs[0]:
                    break
                keep += 1
            peer.log[keep:] = [list(e) for e in leader.log[keep:]]
        index = len(leader.log)
        replicas = sum(len(n.log) >= index for n in self.live())
        if replicas >= QUORUM and leader.log and leader.log[-1][0] == leader.term:
            for n in self.live():
                n.commit = index

    def _acknowledge(self) -> None:
        leader = self.leader()
        if leader is None:
            return
        known = set(self.acked)
        for _, number, _ in leader.log[: leader.commit]:
            if number and number not in known:
                self.acked.append(number)
                self.trace.append(f"write #{number} committed")

    # -- safety ------------------------------------------------------------

    def lost(self) -> list[int]:
        """Acknowledged writes missing from the current leader's log."""
        leader = self.leader()
        if leader is None or leader.commit == 0:
            return []
        present = {entry[1] for entry in leader.log}
        return [w for w in self.acked if w not in present]

    def check(self) -> None:
        """Raise if a safety property from Raft figure 3 is broken."""
        terms = [n.term for n in self.live() if n.role == "leader"]
        if len(terms) != len(set(terms)):
            raise AssertionError("two leaders in one term")
        logs = [n.log for n in self.nodes.values()]
        for a in logs:
            for b in logs:
                for i in range(min(len(a), len(b)) - 1, -1, -1):
                    if a[i][0] == b[i][0]:
                        if a[: i + 1] != b[: i + 1]:
                            raise AssertionError("log matching violated")
                        break
        if self.lost():
            raise AssertionError(f"lost committed writes {self.lost()}")
