import os
import jwt

from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
from pwdlib import PasswordHash

load_dotenv()

SECRET_KEY = os.getenv("JWT_SECRET_KEY")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60")
)

if not SECRET_KEY:
    raise ValueError("JWT secret key is missing")

password_hasher = PasswordHash.recommended()


# Password Hashing
def hash_password(password: str):
    return password_hasher.hash(password)


# Password Verification
def verify_password(password: str, hashed_password: str):
    return password_hasher.verify(password, hashed_password)


# JWT Token Generation
def create_access_token(user_id: int):
    now = datetime.now(timezone.utc)

    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": now + timedelta(
            minutes=ACCESS_TOKEN_EXPIRE_MINUTES
        )
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


# JWT Token Verification
def decode_access_token(token: str):
    try:
        return jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
            options={"require": ["sub", "iat", "exp"]}
        )
    except jwt.InvalidTokenError:
        return None


if __name__ == "__main__":
    password = "TestPassword123!"
    hashed = hash_password(password)

    assert verify_password(password, hashed)
    print("Password hashing successful!")

    assert not verify_password("wrong_password", hashed)
    print("Invalid password rejected successfully!")

    token = create_access_token(1)
    print("JWT token generated successfully!")

    decoded = decode_access_token(token)
    assert decoded["sub"] == "1"
    print("JWT token verified successfully!")

    assert decode_access_token("invalid_token") is None
    print("Invalid token rejected successfully!")

    print("All security tests passed!")
