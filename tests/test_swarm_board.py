import pathlib
import tempfile
import threading
import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "proof"))

import swarm_board


class BoardTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.path = pathlib.Path(self._tmp.name) / "board.db"
        self.board = swarm_board.Board(self.path)

    def tearDown(self):
        self._tmp.cleanup()

    def test_add_and_read(self):
        res = self.board.act("u1", {"action": "add", "title": "First task"})
        task_id = res["id"]
        self.assertIsInstance(task_id, int)

        data = self.board.act("u1", {"action": "read"})
        self.assertEqual(len(data["tasks"]), 1)
        self.assertEqual(data["tasks"][0]["title"], "First task")
        self.assertEqual(data["tasks"][0]["status"], "open")
        self.assertEqual(data["comments"], [])

    def test_post_incremental_read(self):
        tid = self.board.act("u1", {"action": "add", "title": "T"})["id"]
        c1 = self.board.act("u1", {"action": "post", "task_id": tid, "body": "note 1"})["id"]
        c2 = self.board.act("u2", {"action": "post", "task_id": tid, "body": "note 2"})["id"]

        data = self.board.act("u2", {"action": "read", "after": 0})
        self.assertEqual([c["id"] for c in data["comments"]], [c1, c2])
        self.assertEqual(data["comments"][0]["author"], "u1")
        self.assertEqual(data["comments"][1]["body"], "note 2")

        data2 = self.board.act("u2", {"action": "read", "after": c1})
        self.assertEqual([c["id"] for c in data2["comments"]], [c2])

    def test_claim_and_finish_flow(self):
        tid = self.board.act("u1", {"action": "add", "title": "T"})["id"]
        res = self.board.act("u1", {"action": "claim", "task_id": tid})
        self.assertEqual(res["status"], "running")
        self.assertEqual(res["owner"], "u1")

        with self.assertRaises(ValueError):
            self.board.act("u2", {"action": "claim", "task_id": tid})

        with self.assertRaises(ValueError):
            self.board.act("u2", {"action": "done", "task_id": tid})

        res = self.board.act("u1", {"action": "done", "task_id": tid})
        self.assertEqual(res["status"], "done")

        with self.assertRaises(ValueError):
            self.board.act("u1", {"action": "done", "task_id": tid})

    def test_blocked_flow(self):
        tid = self.board.act("u1", {"action": "add", "title": "T"})["id"]
        self.board.act("u1", {"action": "claim", "task_id": tid})
        res = self.board.act("u1", {"action": "blocked", "task_id": tid})
        self.assertEqual(res["status"], "blocked")

        data = self.board.act("u1", {"action": "read"})
        self.assertEqual(data["tasks"][0]["status"], "blocked")

    def test_validation_errors(self):
        with self.assertRaises(ValueError):
            self.board.act("u1", {"action": "add", "title": ""})
        with self.assertRaises(ValueError):
            self.board.act("u1", {"action": "add", "title": "x" * 301})
        with self.assertRaises(ValueError):
            self.board.act(" ", {"action": "add", "title": "x"})
        with self.assertRaises(ValueError):
            self.board.act("u1", {"action": "bogus"})
        with self.assertRaises(ValueError):
            self.board.act("u1", {"action": "read", "after": -1})
        with self.assertRaises(ValueError):
            self.board.act("u1", {"action": "read", "after": "0"})
        with self.assertRaises(ValueError):
            self.board.act("u1", {"action": "read", "after": True})
        with self.assertRaises(ValueError):
            self.board.act("u1", {"action": "post", "task_id": 1, "body": "x" * 8001})
        with self.assertRaises(ValueError):
            self.board.act("u1", {"action": "post", "task_id": 999, "body": "hi"})
        with self.assertRaises(ValueError):
            self.board.act("u1", {"action": "claim", "task_id": 0})
        with self.assertRaises(ValueError):
            self.board.act("u1", {})
        with self.assertRaises(ValueError):
            self.board.act("u1", {"action": "add", "title": "t", "path": "/etc/passwd"})
        with self.assertRaises(ValueError):
            self.board.act("u1", {"action": "add", "title": 123})

    def test_race_claim_single_winner(self):
        tid = self.board.act("u1", {"action": "add", "title": "Race"})["id"]
        results = []
        errors = []
        barrier = threading.Barrier(8)

        def worker(i):
            actor = f"worker{i}"
            try:
                barrier.wait()
                r = self.board.act(actor, {"action": "claim", "task_id": tid})
                results.append((actor, r))
            except ValueError as e:
                errors.append(str(e))

        threads = [threading.Thread(target=worker, args=(i,)) for i in range(8)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        self.assertEqual(len(results), 1)
        self.assertEqual(len(errors), 7)
        winner = results[0][0]
        data = self.board.act("u1", {"action": "read"})
        self.assertEqual(data["tasks"][0]["owner"], winner)
        self.assertEqual(data["tasks"][0]["status"], "running")

    def test_race_concurrent_adds_and_posts(self):
        n = 10
        ids = []
        lock = threading.Lock()

        def adder(i):
            tid = self.board.act(f"a{i}", {"action": "add", "title": f"T{i}"})["id"]
            with lock:
                ids.append(tid)
            self.board.act(f"a{i}", {"action": "post", "task_id": tid, "body": f"b{i}"})

        threads = [threading.Thread(target=adder, args=(i,)) for i in range(n)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        data = self.board.act("x", {"action": "read"})
        self.assertEqual(len(data["tasks"]), n)
        self.assertEqual(len(data["comments"]), n)

    def test_permission_persistence_across_instances(self):
        tid = self.board.act("owner1", {"action": "add", "title": "P"})["id"]
        self.board.act("owner1", {"action": "claim", "task_id": tid})

        board2 = swarm_board.Board(self.path)
        with self.assertRaises(ValueError):
            board2.act("intruder", {"action": "done", "task_id": tid})
        with self.assertRaises(ValueError):
            board2.act("intruder", {"action": "blocked", "task_id": tid})

        res = board2.act("owner1", {"action": "done", "task_id": tid})
        self.assertEqual(res["status"], "done")

    def test_cannot_finish_non_running(self):
        tid = self.board.act("u1", {"action": "add", "title": "X"})["id"]
        with self.assertRaises(ValueError):
            self.board.act("u1", {"action": "done", "task_id": tid})
        with self.assertRaises(ValueError):
            self.board.act("u1", {"action": "blocked", "task_id": tid})

    def test_claim_nonexistent(self):
        with self.assertRaises(ValueError):
            self.board.act("u1", {"action": "claim", "task_id": 42})

    def test_post_task_persists_across_instances(self):
        tid = self.board.act("u1", {"action": "add", "title": "Shared"})["id"]
        self.board.act("u1", {"action": "post", "task_id": tid, "body": "shared research note"})
        board2 = swarm_board.Board(self.path)
        data = board2.act("u2", {"action": "read"})
        self.assertEqual(data["comments"][0]["body"], "shared research note")
        self.assertEqual(data["comments"][0]["task_id"], tid)


if __name__ == "__main__":
    unittest.main()
