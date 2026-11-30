from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from backend.auth.security import decode_access_token
from backend.database.db import get_db_connection

bearer_scheme = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme)
):
    unauthorized = HTTPException(
        status_code=401,
        detail="Invalid or expired access token",
        headers={"WWW-Authenticate": "Bearer"}
    )

    if not credentials:
        raise unauthorized

    payload = decode_access_token(credentials.credentials)

    if not payload:
        raise unauthorized

    try:
        user_id = int(payload["sub"])
    except (ValueError, KeyError, TypeError):
        raise unauthorized

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(
            """
            SELECT id, full_name, email, is_active
            FROM users WHERE id = %s
            """,
            (user_id,)
        )

        user = cursor.fetchone()

        if not user or not user["is_active"]:
            raise unauthorized

        return user

    finally:
        cursor.close()
        conn.close()
