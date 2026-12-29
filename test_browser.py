from playwright.sync_api import expect


def test_browser_forward(page):
    page.goto("https://example.com")

    page.goto("https://example.org")

    # Go back
    page.go_back()

    expect(page).to_have_url("https://example.com/")

    # Go forward
    page.go_forward()

    expect(page).to_have_url("https://example.org/")
    expect(page).to_have_title("Example Domain")