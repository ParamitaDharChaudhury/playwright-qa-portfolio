from playwright.sync_api import expect


def test_complete_multiple_todos(page):
    page.goto("https://demo.playwright.dev/todomvc/")

    tasks = ["Learn Python", "Learn Playwright"]

    todo_input = page.get_by_placeholder(
        "What needs to be done?"
    )

    # Add both tasks
    for task in tasks:
        todo_input.fill(task)
        todo_input.press("Enter")

    # Complete both tasks
    for task in tasks:
        todo_item = page.locator(
            ".todo-list li"
        ).filter(has_text=task)

        todo_checkbox = todo_item.locator("input.toggle")
        todo_checkbox.check()

        expect(todo_checkbox).to_be_checked()

    # Verify both tasks still exist
    expect(page.locator(".todo-list li")).to_have_count(2)