
from fastapi import HTTPException

from app.schemas.auth_schema import (
    RegisterRequest,
    LoginRequest,
    ForgotPasswordRequest,
    ResetPasswordRequest,
)
from app.services import auth_service


def register(data: RegisterRequest):
    result = auth_service.register_user(
        data.name.strip(),
        str(data.email).lower(),
        data.password,
    )

    if "error" in result:
        raise HTTPException(
            status_code=409,
            detail=result["error"],
        )

    return result


def login(data: LoginRequest):
    result = auth_service.login_user(
        str(data.email).lower(),
        data.password,
    )

    if "error" in result:
        raise HTTPException(
            status_code=401,
            detail=result["error"],
        )

    return result


def forgot_password(data: ForgotPasswordRequest):
    try:
        return auth_service.request_password_reset(
            str(data.email).lower()
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail=(
                "Could not send OTP. "
                "Check database and SMTP settings."
            ),
        )


def reset_password(data: ResetPasswordRequest):
    result = auth_service.reset_password(
        str(data.email).lower(),
        data.otp,
        data.new_password,
    )

    if "error" in result:
        raise HTTPException(
            status_code=400,
            detail=result["error"],
        )

    return result
