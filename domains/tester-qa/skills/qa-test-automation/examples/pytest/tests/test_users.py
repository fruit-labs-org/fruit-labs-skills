import sqlite3

import pytest


def test_create_user_returns_id(make_user):
    assert make_user() == 1


def test_email_must_be_unique(make_user):
    make_user("dup@example.com")
    with pytest.raises(sqlite3.IntegrityError):
        make_user("dup@example.com")


@pytest.mark.parametrize("email", ["a@example.com", "x" * 64 + "@example.com"])
def test_accepts_valid_emails(make_user, email):
    assert make_user(email) > 0


@pytest.mark.integration
def test_count_after_inserts(db, make_user):
    for _ in range(3):
        make_user()
    assert db.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 3
