"""swarm_pool.py - bounded background worker pool for MathBench Leader."""

from __future__ import annotations

import re
from concurrent.futures import ThreadPoolExecutor, wait
from typing import Callable, Optional

_NAME_RE = re.compile(r"^[a-z][a-z0-9_]{0,31}$")
_RESERVED = "leader"
_MAX_MESSAGE = 8000


class Pool:
    """Bounded pool of named background agents driven by a single Leader.

    ``worker`` is a callback ``(name: str, message: str) -> str`` that owns
    its own conversation history.  Each agent name may be used at most once
    over the lifetime of the pool (no reuse after close).
    """

    def __init__(self, worker: Callable[[str, str], str], limit: int = 3) -> None:
        if not callable(worker):
            raise ValueError("worker must be callable")
        if not isinstance(limit, int) or isinstance(limit, bool):
            raise ValueError("limit must be an integer")
        if limit < 1 or limit > 3:
            raise ValueError("limit must be between 1 and 3")
        self._worker = worker
        self._limit = limit
        self._agents = {}
        # names that have ever been allocated (prevents reuse)
        self._used_names: set[str] = set()
        self._executor = ThreadPoolExecutor(
            max_workers=limit, thread_name_prefix="swarm"
        )
        self._closed = False

    # ------------------------------------------------------------------
    # public dispatch used only by the Leader
    # ------------------------------------------------------------------
    def act(self, args: dict) -> dict:
        if not isinstance(args, dict):
            raise ValueError("args must be a dict")
        action = args.get("action")
        if action == "spawn_agent":
            return self._spawn_agent(args.get("name"), args.get("message"))
        if action == "list_agents":
            return self._list_agents()
        if action == "wait_agent":
            return self._wait_agent(
                args.get("name"), args.get("seconds", 5)
            )
        if action == "send_message":
            return self._send_message(args.get("name"), args.get("message"))
        if action == "close_agent":
            return self._close_agent(args.get("name"))
        raise ValueError(f"unknown action: {action!r}")

    # ------------------------------------------------------------------
    # actions
    # ------------------------------------------------------------------
    def _spawn_agent(self, name: Optional[str], message: Optional[str]) -> dict:
        self._validate_name(name)
        self._validate_message(message)
        if self._closed or len(self._agents) >= self._limit:
            raise ValueError("pool closed or full")
        if name in self._used_names:
            raise ValueError("agent name already used")
        self._used_names.add(name)
        return self._submit(name, message)

    def _submit(self, name, message):
        self._agents[name] = self._executor.submit(self._worker, name, message)
        return {"name": name, "status": "running"}

    @staticmethod
    def _state(future):
        if not future.done():
            return "running"
        return "failed" if future.exception() is not None else "idle"

    def _list_agents(self):
        return {name: self._state(f) for name, f in self._agents.items()}

    def _wait_agent(self, name, seconds):
        if type(seconds) is not int or not 1 <= seconds <= 30:
            raise ValueError("seconds must be an integer in 1..30")
        future = self._get_agent(name)
        wait([future], timeout=seconds)
        status = self._state(future)
        if status == "running":
            return {"status": status}
        result = type(future.exception()).__name__ if status == "failed" else future.result()
        return {"status": status, "result": result}

    def _send_message(self, name, message):
        self._validate_message(message)
        if self._closed or self._state(self._get_agent(name)) != "idle":
            raise ValueError("pool closed or agent not idle")
        return self._submit(name, message)

    def _close_agent(self, name):
        if not self._get_agent(name).done():
            raise ValueError("cannot close running agent")
        del self._agents[name]
        return {"name": name, "status": "closed"}

    def shutdown(self):
        self._closed = True
        self._executor.shutdown(wait=True)

    def _get_agent(self, name):
        self._validate_name(name)
        if name not in self._agents:
            raise ValueError("unknown agent")
        return self._agents[name]

    @staticmethod
    def _validate_name(name: Optional[str]) -> None:
        if not isinstance(name, str):
            raise ValueError("agent name must be a string")
        if name == _RESERVED:
            raise ValueError("'leader' is reserved and cannot be used")
        if not _NAME_RE.fullmatch(name):
            raise ValueError(
                "agent name must match [a-z][a-z0-9_]{0,31}: "
                f"{name!r}"
            )

    @staticmethod
    def _validate_message(message: Optional[str]) -> None:
        if not isinstance(message, str):
            raise ValueError("message must be a string")
        if not message.strip():
            raise ValueError("message must not be empty")
        if len(message) > _MAX_MESSAGE:
            raise ValueError(
                f"message exceeds {_MAX_MESSAGE} characters"
            )
