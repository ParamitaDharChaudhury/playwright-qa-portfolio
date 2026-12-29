from playwright.sync_api import expect


def test_multiple_todo_items(page):

    # Step 1: Open TodoMVC
    page.goto("https://demo.playwright.dev/todomvc/")

    # Step 2: Find the textbox
    todo_input = page.get_by_placeholder(
        "What needs to be done?"
    )

    # Step 3: Define three tasks
    tasks = [
        "Learn Python",
        "Learn Playwright",
        "Practice Pytest"
    ]

    # Step 4: Add all three tasks
    for task in tasks:
        todo_input.fill(task)
        todo_input.press("Enter")

    # Step 5: Verify all three tasks are visible
    for task in tasks:
        expect(page.get_by_text(task)).to_be_visible()

    # Step 6: Verify exactly three tasks exist
    todo_items = page.locator(".todo-list li")
    expect(todo_items).to_have_count(3)
