from playwright.sync_api import Page, expect


BASE_URL = "http://localhost:8000"


def test_valid_credentials(page: Page):
    page.goto(f"{BASE_URL}/login")

    page.get_by_label("Username").fill("valid_student")
    page.get_by_label("Password").fill("valid_test_password")
    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url(f"{BASE_URL}/dashboard")
    expect(
        page.get_by_role("heading", name="Dashboard")
    ).to_be_visible()


def test_invalid_password(page: Page):
    page.goto(f"{BASE_URL}/login")

    page.get_by_label("Username").fill("valid_student")
    page.get_by_label("Password").fill("wrong_password")
    page.get_by_role("button", name="Login").click()

    expect(page.get_by_role("alert")).to_contain_text(
        "Invalid credentials"
    )
    expect(page).to_have_url(f"{BASE_URL}/login")


def test_empty_input_fields(page: Page):
    page.goto(f"{BASE_URL}/login")

    page.get_by_role("button", name="Login").click()

    expect(page.get_by_label("Username")).to_be_visible()
    expect(page.get_by_label("Password")).to_be_visible()

    # Required HTML fields prevent an empty form submission.
    expect(page).to_have_url(f"{BASE_URL}/login")


def test_protected_page_after_logout(page: Page):
    page.goto(f"{BASE_URL}/login")

    page.get_by_label("Username").fill("valid_student")
    page.get_by_label("Password").fill("valid_test_password")
    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url(f"{BASE_URL}/dashboard")

    page.get_by_role("button", name="Logout").click()
    expect(page).to_have_url(f"{BASE_URL}/login")

    # Try to access the dashboard after logout.
    page.goto(f"{BASE_URL}/dashboard")

    expect(page).to_have_url(f"{BASE_URL}/login")