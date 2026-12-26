import pathlib
import sqlite3
import threading
from typing import Any


class Board:
    def __init__(self, path: pathlib.Path) -> None:
        if not isinstance(path, pathlib.Path):
            raise ValueError("path must be pathlib.Path")
        self._path = path
        self._lock = threading.RLock()
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self._path), timeout=30.0)
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    def _init_db(self) -> None:
        with self._lock:
            conn = self._connect()
            try:
                conn.execute("PRAGMA journal_mode = WAL")
                conn.execute(
                    """
                    CREATE TABLE IF NOT EXISTS tasks (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        title TEXT NOT NULL,
                        owner TEXT,
                        status TEXT NOT NULL DEFAULT 'open'
                    )
                    """
                )
                conn.execute(
                    """
                    CREATE TABLE IF NOT EXISTS comments (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        task_id INTEGER NOT NULL,
                        author TEXT NOT NULL,
                        body TEXT NOT NULL,
                        FOREIGN KEY(task_id) REFERENCES tasks(id)
                    )
                    """
                )
                conn.commit()
            finally:
                conn.close()

    @staticmethod
    def _require_actor(actor: Any) -> str:
        if not isinstance(actor, str):
            raise ValueError("actor must be non-empty string")
        actor = actor.strip()
        if not actor:
            raise ValueError("actor must be non-empty string")
        if len(actor) > 200:
            raise ValueError("actor too long")
        return actor

    @staticmethod
    def _require_int(value: Any, name: str, minimum: int = 0) -> int:
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError(f"{name} must be integer")
        if value < minimum:
            raise ValueError(f"{name} must be >= {minimum}")
        return value

    @staticmethod
    def _require_str(value: Any, name: str, max_len: int, allow_empty: bool = False) -> str:
        if not isinstance(value, str):
            raise ValueError(f"{name} must be string")
        if not allow_empty and not value.strip():
            raise ValueError(f"{name} must be non-empty")
        if len(value) > max_len:
            raise ValueError(f"{name} too long")
        return value

    def act(self, actor: str, args: dict) -> dict:
        actor = self._require_actor(actor)
        if not isinstance(args, dict):
            raise ValueError("args must be dict")
        if args.keys() - {"action", "after", "title", "task_id", "body"}:
            raise ValueError("unexpected board field")
        action = args.get("action")
        if not isinstance(action, str):
            raise ValueError("action must be string")

        with self._lock:
            if action == "read":
                return self._action_read(args)
            if action == "add":
                return self._action_add(args)
            if action == "claim":
                return self._action_claim(actor, args)
            if action == "post":
                return self._action_post(actor, args)
            if action in ("done", "blocked"):
                return self._action_finish(actor, args, action)
            raise ValueError("unknown action")

    def _action_read(self, args: dict) -> dict:
        after = args.get("after", 0)
        after = self._require_int(after, "after", 0)
        conn = self._connect()
        try:
            cur = conn.execute(
                "SELECT id, title, owner, status FROM tasks ORDER BY id ASC"
            )
            tasks = [
                {"id": r[0], "title": r[1], "owner": r[2], "status": r[3]}
                for r in cur.fetchall()
            ]
            cur = conn.execute(
                "SELECT id, task_id, author, body FROM comments WHERE id > ? ORDER BY id ASC",
                (after,),
            )
            comments = [
                {"id": r[0], "task_id": r[1], "author": r[2], "body": r[3]}
                for r in cur.fetchall()
            ]
            return {"tasks": tasks, "comments": comments}
        finally:
            conn.close()

    def _action_add(self, args: dict) -> dict:
        title = self._require_str(args.get("title"), "title", 300)
        conn = self._connect()
        try:
            cur = conn.execute(
                "INSERT INTO tasks (title, status) VALUES (?, 'open')",
                (title,),
            )
            task_id = cur.lastrowid
            conn.commit()
            return {"id": task_id}
        finally:
            conn.close()

    def _action_claim(self, actor: str, args: dict) -> dict:
        task_id = self._require_int(args.get("task_id"), "task_id", 1)
        conn = self._connect()
        try:
            cur = conn.execute(
                "UPDATE tasks SET status='running', owner=? WHERE id=? AND status='open'",
                (actor, task_id),
            )
            if cur.rowcount != 1:
                conn.rollback()
                row = conn.execute(
                    "SELECT status FROM tasks WHERE id=?", (task_id,)
                ).fetchone()
                if row is None:
                    raise ValueError("task not found")
                raise ValueError("task not open")
            conn.commit()
            return {"id": task_id, "status": "running", "owner": actor}
        finally:
            conn.close()

    def _action_post(self, actor: str, args: dict) -> dict:
        task_id = self._require_int(args.get("task_id"), "task_id", 1)
        body = self._require_str(args.get("body"), "body", 8000)
        conn = self._connect()
        try:
            row = conn.execute(
                "SELECT id FROM tasks WHERE id=?", (task_id,)
            ).fetchone()
            if row is None:
                raise ValueError("task not found")
            cur = conn.execute(
                "INSERT INTO comments (task_id, author, body) VALUES (?, ?, ?)",
                (task_id, actor, body),
            )
            comment_id = cur.lastrowid
            conn.commit()
            return {"id": comment_id}
        finally:
            conn.close()

    def _action_finish(self, actor: str, args: dict, status: str) -> dict:
        task_id = self._require_int(args.get("task_id"), "task_id", 1)
        conn = self._connect()
        try:
            cur = conn.execute(
                "UPDATE tasks SET status=? WHERE id=? AND status='running' AND owner=?",
                (status, task_id, actor),
            )
            if cur.rowcount != 1:
                conn.rollback()
                row = conn.execute(
                    "SELECT status, owner FROM tasks WHERE id=?", (task_id,)
                ).fetchone()
                if row is None:
                    raise ValueError("task not found")
                if row[0] != "running":
                    raise ValueError("task not running")
                raise ValueError("not task owner")
            conn.commit()
            return {"id": task_id, "status": status}
        finally:
            conn.close()
