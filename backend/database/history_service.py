import json
from backend.database.db import get_db_connection


def save_history(user_id, claim, result):

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO claim_history
            (user_id, claim, result, execution_time)
            VALUES (%s, %s, %s, %s)
            """,
            (
                user_id,
                claim,
                json.dumps(result),
                result.get("execution_time", 0)
            )
        )

        conn.commit()
        return cursor.lastrowid

    finally:
        cursor.close()
        conn.close()


def get_history(user_id):

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(
            """
            SELECT id, claim, result,
                   execution_time, created_at
            FROM claim_history
            WHERE user_id = %s
            ORDER BY created_at DESC, id DESC
            """,
            (user_id,)
        )

        records = cursor.fetchall()

        for record in records:
            if isinstance(record["result"], str):
                record["result"] = json.loads(
                    record["result"]
                )

        return records

    finally:
        cursor.close()
        conn.close()


def delete_history(user_id):

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            DELETE FROM claim_history
            WHERE user_id = %s
            """,
            (user_id,)
        )

        conn.commit()
        return cursor.rowcount

    finally:
        cursor.close()
        conn.close()
