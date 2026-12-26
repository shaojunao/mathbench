"""test_swarm_pool.py - unittest coverage for swarm_pool.Pool."""

import threading
import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "proof"))

from swarm_pool import Pool


class TestSwarmPool(unittest.TestCase):
    # ---------------------------------------------------------------
    def test_spawn_and_list(self):
        pool = Pool(lambda n, m: f"{n}:{m}")
        try:
            res = pool.act(
                {"action": "spawn_agent", "name": "alice", "message": "hi"}
            )
            self.assertEqual(res["status"], "running")
            self.assertIn("alice", pool.act({"action": "list_agents"}))
        finally:
            pool.shutdown()

    def test_concurrency_cap(self):
        gate = threading.Event()

        def worker(name, message):
            gate.wait(timeout=5)
            return f"done:{name}"

        pool = Pool(worker, limit=1)
        try:
            pool.act(
                {"action": "spawn_agent", "name": "a1", "message": "x"}
            )
            with self.assertRaises(ValueError):
                pool.act(
                    {"action": "spawn_agent", "name": "a2", "message": "y"}
                )
            gate.set()
            # wait until a1 goes idle
            status = pool.act({"action": "wait_agent", "name": "a1"})
            self.assertEqual(status["status"], "idle")
            with self.assertRaises(ValueError):
                pool.act(dict(action="spawn_agent", name="a2", message="y"))
            pool.act(dict(action="close_agent", name="a1"))
            pool.act(
                {"action": "spawn_agent", "name": "a2", "message": "y"}
            )
        finally:
            pool.shutdown()

    def test_wake_and_result(self):
        seen = []

        def worker(name, message):
            seen.append((name, message))
            return f"echo:{message}"

        pool = Pool(worker)
        try:
            pool.act(
                {"action": "spawn_agent", "name": "bot", "message": "one"}
            )
            res = pool.act({"action": "wait_agent", "name": "bot"})
            self.assertEqual(res["status"], "idle")
            self.assertEqual(res["result"], "echo:one")

            # send followup; agent must become running then idle again
            pool.act(
                {"action": "send_message", "name": "bot", "message": "two"}
            )
            res2 = pool.act(
                {"action": "wait_agent", "name": "bot", "seconds": 5}
            )
            self.assertEqual(res2["status"], "idle")
            self.assertEqual(res2["result"], "echo:two")
            self.assertEqual(seen, [("bot", "one"), ("bot", "two")])
        finally:
            pool.shutdown()

    def test_close_and_no_reuse(self):
        pool = Pool(lambda n, m: m)
        try:
            pool.act(
                {"action": "spawn_agent", "name": "x1", "message": "m"}
            )
            pool.act({"action": "wait_agent", "name": "x1"})
            pool.act({"action": "close_agent", "name": "x1"})
            self.assertNotIn("x1", pool.act({"action": "list_agents"}))
            # name cannot be reused even after close
            with self.assertRaises(ValueError):
                pool.act(
                    {"action": "spawn_agent", "name": "x1", "message": "m"}
                )
        finally:
            pool.shutdown()

    def test_close_running_rejected(self):
        gate = threading.Event()

        def worker(name, message):
            gate.wait(timeout=5)
            return "ok"

        pool = Pool(worker, limit=2)
        try:
            pool.act(
                {"action": "spawn_agent", "name": "r1", "message": "m"}
            )
            with self.assertRaises(ValueError):
                pool.act({"action": "close_agent", "name": "r1"})
            gate.set()
            pool.act({"action": "wait_agent", "name": "r1"})
            pool.act({"action": "close_agent", "name": "r1"})
        finally:
            pool.shutdown()

    def test_failure_sanitized(self):
        def worker(name, message):
            raise RuntimeError("boom internal detail")

        pool = Pool(worker)
        try:
            pool.act(
                {"action": "spawn_agent", "name": "f1", "message": "m"}
            )
            res = pool.act({"action": "wait_agent", "name": "f1"})
            self.assertEqual(res["status"], "failed")
            self.assertEqual(res["result"], "RuntimeError")
        finally:
            pool.shutdown()

    def test_failed_agent_can_be_closed_and_reused_slot(self):
        def worker(name, message):
            if name == "bad":
                raise ValueError("nope")
            return "ok"

        pool = Pool(worker, limit=1)
        try:
            pool.act(
                {"action": "spawn_agent", "name": "bad", "message": "m"}
            )
            res = pool.act({"action": "wait_agent", "name": "bad"})
            self.assertEqual(res["status"], "failed")
            self.assertEqual(res["result"], "ValueError")
            pool.act({"action": "close_agent", "name": "bad"})
            # slot free; fresh name works
            pool.act(
                {"action": "spawn_agent", "name": "good", "message": "m"}
            )
            res2 = pool.act({"action": "wait_agent", "name": "good"})
            self.assertEqual(res2["status"], "idle")
            self.assertEqual(res2["result"], "ok")
        finally:
            pool.shutdown()

    def test_validation_errors(self):
        pool = Pool(lambda n, m: m)
        try:
            with self.assertRaises(ValueError):
                pool.act(
                    {"action": "spawn_agent", "name": "leader", "message": "m"}
                )
            with self.assertRaises(ValueError):
                pool.act(
                    {"action": "spawn_agent", "name": "Bad", "message": "m"}
                )
            with self.assertRaises(ValueError):
                pool.act(
                    {"action": "spawn_agent", "name": "ok", "message": ""}
                )
            with self.assertRaises(ValueError):
                pool.act(
                    {"action": "spawn_agent", "name": "ok",
                     "message": "x" * 8001}
                )
            with self.assertRaises(ValueError):
                pool.act({"action": "unknown"})
        finally:
            pool.shutdown()

    def test_limit_bounds(self):
        with self.assertRaises(ValueError):
            Pool(lambda n, m: m, limit=0)
        with self.assertRaises(ValueError):
            Pool(lambda n, m: m, limit=4)

    def test_wait_timeout_running(self):
        gate = threading.Event()

        def worker(name, message):
            gate.wait(timeout=5)
            return "ok"

        pool = Pool(worker)
        try:
            pool.act(
                {"action": "spawn_agent", "name": "slow", "message": "m"}
            )
            res = pool.act(
                {"action": "wait_agent", "name": "slow", "seconds": 1}
            )
            self.assertEqual(res["status"], "running")
            gate.set()
            res2 = pool.act(
                {"action": "wait_agent", "name": "slow", "seconds": 5}
            )
            self.assertEqual(res2["status"], "idle")
        finally:
            pool.shutdown()


if __name__ == "__main__":
    unittest.main()
