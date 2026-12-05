
from fastapi.testclient import TestClient
#from unittest.mock import MagicMock
import pytest

from main import app

client = TestClient(app)

@pytest.fixture(autouse=True)
def restore_email_service():
    from services.email_service import EmailService
    from repository.email_repository import EmailRepository

    original_service = app.state.email_service
    yield
    app.state.email_service = original_service


def test_home_api():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == { "message": "Email API is running"}


def test_send_email_success():
    # # Mock the email service so no real email is sent
    # mock_service = MagicMock()

    # app.state.email_service = mock_service

    # mock_service.send_email.return_value = {
    #     "message": "Email sent successfully"
    # }

    payload = {
        "receiver_email": "roshanpatil7806@gmail.com",
        "subject": "Hii Roshan",
        "body": "This is a test email."
    }

    response = client.post("/api/email/send", json=payload)

    print("Status:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 200


def test_send_email_invalid_data():
    # Missing required fields
    payload = { "receiver_email": "roshanpatil7806@gmail.com" }

    response = client.post("/api/email/send",json=payload )

    assert response.status_code == 422


def test_send_email_invalid_email():
    payload = {
        "receiver_email": "invalid-email",
        "subject": "Testing",
        "body": "Test message"
    }

    response = client.post( "/api/email/send",json=payload )

    assert response.status_code == 422
