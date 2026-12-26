"""Offline solver integration tests."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "proof"))
import harness


class Script:
    model = "mock"

    def __init__(self, *steps):
        self.steps = iter(steps)
        self.calls = []

    def complete(self, system, messages, tools):
        self.calls.append((list(messages), {t["name"] for t in tools}))
        step = next(self.steps)
        if isinstance(step, str):
            return dict(text=step)
        return dict(tool_calls=[dict(id=str(i), name=name, input=args)
                                for i, (name, args) in enumerate(step)])

    def tool_result_messages(self, outputs):
        return [dict(role="tool", content=o["text"]) for o in outputs]


class SwarmFlow(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        monitor = patch.object(harness, "Monitor")
        monitor.start()
        self.addCleanup(monitor.stop)
        self.leader = Script(
            [("team", dict(action="spawn_agent", name="alice", message="derive")),
             ("team", dict(action="wait_agent", name="alice"))],
            "draft one",
            [("team", dict(action="send_message", name="alice", message="verify")),
             ("team", dict(action="wait_agent", name="alice"))],
            "draft two",
        )
        self.worker = Script(
            [("team", dict(action="list_agents")), ("board", dict(action="add", title="lemma"))],
            "lemma one", "confirmed",
        )
        self.run_case = harness.Run(Path(tmp.name), "question", self.leader, None, Script("review"))
        self.addCleanup(self.close)

    def close(self):
        if self.run_case.swarm:
            self.run_case.swarm.close()

    def test_continue(self):
        r = self.run_case
        r.solver_mode, r.researcher = "swarm", self.worker
        self.assertEqual(r.ask("draft1", "solve"), "draft one")
        self.assertEqual(r.ask("draft2", "revise"), "draft two")
        self.assertEqual(r.turns, 7)
        self.assertIn("team", self.leader.calls[0][1])
        self.assertNotIn("team", self.worker.calls[0][1])
        self.assertIn("Tool unavailable", str(self.worker.calls[1]))
        self.assertIn("lemma one", str(self.worker.calls[2]))
        self.assertIn("confirmed", str(self.leader.calls[-1]))
        self.assertEqual(r.swarm.board.act("leader", dict(action="read"))["tasks"][0]["title"], "lemma")
        r.ask("check1", "review")
        self.assertNotIn("board", r.referee.calls[0][1])
        self.assertNotIn("lemma one", str(r.referee.calls))
        stats = json.loads((r.d / "stats.json").read_text())
        self.assertEqual(stats["roles"]["researcher"]["calls"], 3)

    def test_limit_and_fresh_cleanup(self):
        r = self.run_case
        r.solver_mode, r.researcher, r.solver_session = "swarm", self.worker, "fresh"
        r.max_turns = 2
        with self.assertRaises(TimeoutError):
            r.ask("draft1", "solve")
        self.assertEqual(r.turns, 2)
        self.assertIsNone(r.swarm)

    def test_default(self):
        r = self.run_case
        r.solver = Script("alone")
        self.assertEqual(r.ask("draft1", "solve"), "alone")
        self.assertNotIn("team", r.solver.calls[0][1])
        self.assertIsNone(r.swarm)
