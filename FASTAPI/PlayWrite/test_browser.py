
from playwright.sync_api import sync_playwright


def test_home_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        try:
            page = browser.new_page()

            # Create a simple HTML page without internet access
            page.set_content("""
                <!DOCTYPE html>
                <html>
                <head>
                    <title>Example Domain</title>
                </head>
                <body>
                    <h1>Example Domain</h1>
                    <p>This is a browser automation test.</p>
                </body>
                </html>
            """)

            # Verify the page title
            assert page.title() == "Example Domain"

            # Verify the heading
            heading = page.locator("h1")
            assert heading.is_visible()
            assert heading.inner_text() == "Example Domain"

            # Verify the paragraph
            paragraph = page.locator("p")
            assert paragraph.inner_text() == (
                "This is a browser automation test."
            )

        finally:
            browser.close()
