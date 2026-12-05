
from playwright.sync_api import Page, expect


def test_student_login(page: Page):
    # Open the login page
    page.goto("http://127.0.0.1:8000/login")

    # Enter student credentials
    page.get_by_label("Username").fill("student101")
    page.get_by_label("Password").fill("test-password")

    # Click Login
    page.get_by_role("button", name="Login").click()

    # Verify successful navigation
    expect(page).to_have_url( "http://127.0.0.1:8000/dashboard")

    # Verify dashboard heading
    expect(page.get_by_role( "heading", name="Student Dashboard")).to_be_visible()
