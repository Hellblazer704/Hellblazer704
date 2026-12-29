import json
import random
import unittest

import play
import raft


class RaftTest(unittest.TestCase):
    def fresh(self):
        return raft.Cluster.boot()

    def test_elects_and_commits(self):
        c = self.fresh()
        self.assertIsNotNone(c.leader())
        c.apply("write", None, "a")
        self.assertEqual(c.acked, [1])

    def test_leader_crash_elects_another(self):
        c = self.fresh()
        old = c.leader()
        c.apply("crash", old.id, "a")
        self.assertNotEqual(c.leader().id, old.id)
        self.assertGreater(c.leader().term, old.term)

    def test_no_commit_without_majority_then_recovers(self):
        c = self.fresh()
        followers = [n for n in raft.NODES if n != c.leader().id]
        for n in followers[:3]:
            c.apply("crash", n, "a")
        c.apply("write", None, "a")
        self.assertEqual(c.acked, [])
        self.assertFalse(c.available())
        c.apply("restart", followers[0], "a")
        self.assertEqual(c.acked, [1])

    def test_unacknowledged_write_can_be_lost(self):
        c = self.fresh()
        leader = c.leader().id
        others = [n for n in raft.NODES if n != leader]
        for n in others:
            c.apply("crash", n, "a")
        c.apply("write", None, "a")
        c.apply("crash", leader, "a")
        for n in others:
            c.apply("restart", n, "a")
        c.apply("restart", leader, "a")
        self.assertEqual(c.acked, [])
        self.assertNotIn(1, [e[1] for e in c.leader().log])

    def test_random_schedules_keep_committed_writes(self):
        for seed in range(300):
            rng = random.Random(seed)
            c = raft.Cluster()
            for _ in range(40):
                action = rng.choice(["crash", "restart", "write"])
                c.apply(action, rng.choice(raft.NODES), "a")  # runs check()
                c = raft.Cluster(json.loads(json.dumps(c.to_dict())))
            for n in raft.NODES:
                c.apply("restart", n, "a")
            self.assertTrue(c.available())
            self.assertEqual(c.lost(), [])


class ParseTest(unittest.TestCase):
    def test_accepts_only_exact_titles(self):
        self.assertEqual(play.parse("raft|crash|3"), ("crash", 3))
        self.assertEqual(play.parse("raft|write"), ("write", None))
        for bad in ("raft|crash|6", "raft|write|1", "raft|crash", "raft|crash|3 ",
                    "raft|crash|3\n", "raft|crash|٣", "x raft|write", "raft|rm|1", ""):
            self.assertIsNone(play.parse(bad), bad)

    def test_odd_logins_are_replaced(self):
        self.assertEqual(play.author("octo-cat"), "octo-cat")
        self.assertEqual(play.author("a](http://x)"), "someone")
        self.assertEqual(play.author(None), "someone")


if __name__ == "__main__":
    unittest.main()
