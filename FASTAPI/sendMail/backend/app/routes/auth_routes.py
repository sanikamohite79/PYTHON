
from fastapi import APIRouter

from app.schemas.auth_schema import (
    RegisterRequest,
    LoginRequest,
    ForgotPasswordRequest,
    ResetPasswordRequest,
)
from app.controllers import auth_controller

router = APIRouter()


@router.post("/register")
def register(data: RegisterRequest):
    return auth_controller.register(data)


@router.post("/login")
def login(data: LoginRequest):
    return auth_controller.login(data)


@router.post("/forgot-password")
def forgot_password(data: ForgotPasswordRequest):
    return auth_controller.forgot_password(data)


@router.post("/reset-password")
def reset_password(data: ResetPasswordRequest):
    return auth_controller.reset_password(data)
