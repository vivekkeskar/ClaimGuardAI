import pytest

from fastapi import HTTPException
from uuid import uuid4
from backend.services.rate_limiter import check_rate_limit


@pytest.mark.parametrize("endpoint,limit", [
    ("login", 5),
    ("register", 3),
    ("verify", 3),
    ("upload", 5),
    ("evaluate", 1)
])
def test_rate_limit(endpoint, limit):

    key = f"{endpoint}:{uuid4().hex}"

    for _ in range(limit):
        check_rate_limit(key, limit)

    with pytest.raises(HTTPException) as error:
        check_rate_limit(key, limit)

    assert error.value.status_code == 429
    assert int(error.value.headers["Retry-After"]) > 0


def test_user_isolation():

    user1 = uuid4().hex
    user2 = uuid4().hex

    check_rate_limit(user1, 1)

    with pytest.raises(HTTPException):
        check_rate_limit(user1, 1)

    check_rate_limit(user2, 1)
