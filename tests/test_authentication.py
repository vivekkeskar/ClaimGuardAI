import jwt

from datetime import datetime, timedelta, timezone

from backend.auth.security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token,
    SECRET_KEY
)


def test_password_hashing():
    password = "Test@123456"
    hashed = hash_password(password)

    assert hashed != password
    assert hashed.startswith("$argon2")


def test_correct_password():
    password = "Test@123456"
    hashed = hash_password(password)

    assert verify_password(password, hashed)


def test_incorrect_password():
    hashed = hash_password("Test@123456")

    assert not verify_password("wrong_password", hashed)


def test_jwt_generation():
    token = create_access_token(1)

    assert isinstance(token, str)
    assert len(token.split(".")) == 3


def test_jwt_decoding():
    token = create_access_token(1)
    payload = decode_access_token(token)

    assert payload is not None
    assert payload["sub"] == "1"


def test_invalid_token():
    assert decode_access_token("invalid_token") is None


def test_expired_token():
    now = datetime.now(timezone.utc)

    token = jwt.encode(
        {
            "sub": "1",
            "iat": now - timedelta(hours=2),
            "exp": now - timedelta(hours=1)
        },
        SECRET_KEY,
        algorithm="HS256"
    )

    assert decode_access_token(token) is None
