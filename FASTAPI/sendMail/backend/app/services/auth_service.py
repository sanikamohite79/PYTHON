
from datetime import datetime, timedelta

from app.database import get_connection
from app.security import (
    hash_password,
    verify_password,
    generate_otp,
    create_access_token,
)
from app.services.email_service import send_otp_email


def register_user(name: str, email: str, password: str):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT id FROM users WHERE email = %s",
            (email,),
        )

        if cursor.fetchone():
            return {
                "error": "An account with this email already exists."
            }

        cursor.execute(
            """
            INSERT INTO users (name, email, password_hash)
            VALUES (%s, %s, %s)
            """,
            (name, email, hash_password(password)),
        )

        connection.commit()

        return {
            "message": "Registration successful. You can now sign in."
        }

    finally:
        connection.close()


def login_user(email: str, password: str):
    connection = get_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT id, name, email, password_hash
            FROM users
            WHERE email = %s
            """,
            (email,),
        )

        user = cursor.fetchone()

        if not user or not verify_password(
            password,
            user["password_hash"],
        ):
            return {"error": "Invalid email or password."}

        token = create_access_token(
            user["id"],
            user["email"],
        )

        return {
            "message": "Login successful.",
            "access_token": token,
            "token_type": "bearer",
            "user": {
                "id": user["id"],
                "name": user["name"],
                "email": user["email"],
            },
        }

    finally:
        connection.close()


def request_password_reset(email: str):
    connection = get_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "SELECT id FROM users WHERE email = %s",
            (email,),
        )

        user = cursor.fetchone()

        # Do not disclose whether an email is registered.
        if not user:
            return {
                "message": (
                    "If this email is registered, "
                    "an OTP has been sent."
                )
            }

        otp = generate_otp()
        otp_hash = hash_password(otp)
        expires_at = datetime.now() + timedelta(minutes=10)

        # Invalidate earlier unused OTPs for this user.
        cursor.execute(
            """
            UPDATE password_reset_otps
            SET used = 1
            WHERE user_id = %s AND used = 0
            """,
            (user["id"],),
        )

        cursor.execute(
            """
            INSERT INTO password_reset_otps
                (user_id, otp_hash, expires_at, used)
            VALUES (%s, %s, %s, 0)
            """,
            (user["id"], otp_hash, expires_at),
        )

        connection.commit()

        try:
            send_otp_email(email, otp)

        except Exception:
            # Mark the newly created OTP as unusable if
            # the email could not be sent.
            cursor.execute(
                """
                UPDATE password_reset_otps
                SET used = 1
                WHERE user_id = %s
                  AND otp_hash = %s
                  AND used = 0
                """,
                (user["id"], otp_hash),
            )
            connection.commit()
            raise

        return {
            "message": (
                "If this email is registered, "
                "an OTP has been sent."
            )
        }

    finally:
        connection.close()


def reset_password(
    email: str,
    otp: str,
    new_password: str,
):
    connection = get_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "SELECT id FROM users WHERE email = %s",
            (email,),
        )

        user = cursor.fetchone()

        if not user:
            return {"error": "Invalid or expired OTP."}

        cursor.execute(
            """
            SELECT id, otp_hash
            FROM password_reset_otps
            WHERE user_id = %s
              AND used = 0
              AND expires_at > NOW()
            ORDER BY id DESC
            LIMIT 1
            """,
            (user["id"],),
        )

        otp_record = cursor.fetchone()

        if not otp_record or not verify_password(
            otp,
            otp_record["otp_hash"],
        ):
            return {"error": "Invalid or expired OTP."}

        new_hash = hash_password(new_password)

        cursor.execute(
            """
            UPDATE users
            SET password_hash = %s
            WHERE id = %s
            """,
            (new_hash, user["id"]),
        )

        # Consume all outstanding OTPs for this user.
        cursor.execute(
            """
            UPDATE password_reset_otps
            SET used = 1
            WHERE user_id = %s AND used = 0
            """,
            (user["id"],),
        )

        connection.commit()

        return {
            "message": (
                "Password changed successfully. "
                "Please sign in with your new password."
            )
        }

    finally:
        connection.close()
