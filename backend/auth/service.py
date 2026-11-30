from mysql.connector import IntegrityError, errorcode
from backend.database.db import get_db_connection
from backend.auth.security import (
    hash_password,
    verify_password,
    create_access_token
)


def register_user(full_name, email, password):
    full_name = full_name.strip()
    email = email.strip().lower()

    if len(full_name) < 2:
        raise ValueError("Invalid full name")

    hashed = hash_password(password)

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(
            """
            INSERT INTO users
            (full_name, email, password_hash)
            VALUES (%s, %s, %s)
            """,
            (full_name, email, hashed)
        )

        conn.commit()

        return {
            "id": cursor.lastrowid,
            "full_name": full_name,
            "email": email
        }

    except IntegrityError as error:
        conn.rollback()

        if error.errno == errorcode.ER_DUP_ENTRY:
            raise ValueError("Email already registered")

        raise

    finally:
        cursor.close()
        conn.close()


def login_user(email, password):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM users WHERE email = %s",
            (email.strip().lower(),)
        )

        user = cursor.fetchone()

        if not user:
            return None

        if not verify_password(
            password, user["password_hash"]
        ):
            return None

        if not user["is_active"]:
            return None

        return {
            "access_token": create_access_token(user["id"]),
            "token_type": "bearer"
        }

    finally:
        cursor.close()
        conn.close()
