from fastapi import APIRouter, HTTPException, Request
from backend.services.rate_limiter import check_rate_limit

from backend.auth.schemas import (
    RegisterRequest,
    LoginRequest,
    TokenResponse
)

from backend.auth.service import register_user, login_user

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register", status_code=201)
def register(request: RegisterRequest, http_request: Request):

    ip = http_request.client.host if http_request.client else "unknown"
    check_rate_limit(f"register-global:{ip}", 30)
    check_rate_limit(
        f"register:{ip}:{request.email.lower()}", 3
    )

    try:
        user = register_user(
            request.full_name,
            request.email,
            request.password
        )

        return {
            "message": "Registration successful",
            "user": user
        }

    except ValueError as error:
        raise HTTPException(
            status_code=409 if str(error) == "Email already registered" else 400,
            detail=str(error)
        )


@router.post("/login", response_model=TokenResponse)
def login(request: LoginRequest, http_request: Request):

    ip = http_request.client.host if http_request.client else "unknown"
    check_rate_limit(f"login-global:{ip}", 60)
    check_rate_limit(
        f"login:{ip}:{request.email.lower()}", 5
    )

    result = login_user(
        request.email,
        request.password
    )

    if not result:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    return result


from fastapi import Depends
from backend.auth.dependencies import get_current_user


@router.get("/me")
def get_profile(user: dict = Depends(get_current_user)):
    return {
        "id": user["id"],
        "full_name": user["full_name"],
        "email": user["email"]
    }
