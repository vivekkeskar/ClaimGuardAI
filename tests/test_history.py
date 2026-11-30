import pytest

from uuid import uuid4
from backend.database.db import get_db_connection
from backend.database.history_service import (
    save_history,
    get_history
)


@pytest.fixture
def history_record():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM users ORDER BY id LIMIT 2")
    users = cursor.fetchall()

    cursor.close()
    conn.close()

    assert len(users) >= 2, "Two test users required"

    user1, user2 = users[0][0], users[1][0]

    claim = f"History test {uuid4().hex}"

    result = {
        "claim": claim,
        "execution_time": 0.1,
        "final_verdicts": {"verdicts": []}
    }

    record_id = save_history(user1, claim, result)

    try:
        yield user1, user2, record_id, claim
    finally:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM claim_history WHERE id = %s AND user_id = %s",
            (record_id, user1)
        )

        conn.commit()
        cursor.close()
        conn.close()


def test_history_saving(history_record):

    user1, _, record_id, _ = history_record

    assert record_id > 0


def test_history_retrieval(history_record):

    user1, _, record_id, claim = history_record

    records = get_history(user1)

    assert any(
        r["id"] == record_id and r["claim"] == claim
        for r in records
    )


def test_history_isolation(history_record):

    _, user2, record_id, _ = history_record

    records = get_history(user2)

    assert not any(
        r["id"] == record_id for r in records
    )


def test_history_deletion(history_record):

    user1, _, record_id, _ = history_record

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "DELETE FROM claim_history WHERE id = %s AND user_id = %s",
            (record_id, user1)
        )
        conn.commit()
    finally:
        cursor.close()
        conn.close()

    assert not any(
        r["id"] == record_id for r in get_history(user1)
    )
