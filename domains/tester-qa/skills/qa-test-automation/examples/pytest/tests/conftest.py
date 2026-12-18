"""Shared fixtures. Each test gets fresh data; nothing leaks between tests."""
import sqlite3

import pytest


@pytest.fixture
def db(tmp_path):
    """A throwaway SQLite database per test (tmp_path is unique per test)."""
    conn = sqlite3.connect(tmp_path / "test.db")
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT UNIQUE NOT NULL)")
    yield conn
    conn.close()


@pytest.fixture
def make_user(db):
    """Factory fixture: create users with sensible defaults, override only what matters."""
    counter = {"n": 0}

    def _make(email=None):
        counter["n"] += 1
        email = email or f"user{counter['n']}@example.com"
        cur = db.execute("INSERT INTO users (email) VALUES (?)", (email,))
        return cur.lastrowid

    return _make
