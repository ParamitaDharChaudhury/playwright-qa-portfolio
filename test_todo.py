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

def test_empty_todo_is_not_added(page):
    # Step 1: Open TodoMVC
    page.goto("https://demo.playwright.dev/todomvc/")
    # Step 2: Find the task input
    todo_input = page.get_by_placeholder(
        "What needs to be done?"
    )
    # Step 3: Press Enter without entering a task
    todo_input.press("Enter")
    
def test_delete_todo_item(page):
    # Step 1: Open TodoMVC
    page.goto("https://demo.playwright.dev/todomvc/")
    # Step 2: Add a task
    task = "Practice Todo Deletion"

    todo_input = page.get_by_placeholder(
        "What needs to be done?"
    )
    todo_input.fill(task)
    todo_input.press("Enter")
    # Step 3: Locate the task
    todo_item = page.locator(
        ".todo-list li"
    ).filter(has_text=task)
    # Step 4: Hover over the task
    todo_item.hover()
    # Step 5: Click the Delete button
    todo_item.locator("button.destroy").click()
    # Step 6: Verify the task was deleted
    expect(page.locator(".todo-list li")).to_have_count(0)
    
def test_complete_todo_item(page):
    # Open TodoMVC
    page.goto("https://demo.playwright.dev/todomvc/")
    # Add a task
    task = "Learn Playwright"

    todo_input = page.get_by_placeholder(
        "What needs to be done?"
    )

    todo_input.fill(task)
    todo_input.press("Enter")

    # Locate the task
    todo_item = page.locator(
        ".todo-list li"
    ).filter(has_text=task)

    # Verify task is visible
    expect(todo_item).to_be_visible()

    # Complete the task
    checkbox = todo_item.locator("input.toggle")
    checkbox.check()

    # Verify checkbox is checked
    expect(checkbox).to_be_checked()

    # Verify task remains in the list
    expect(page.locator(".todo-list li")).to_have_count(1)

    # Step 4: Verify that no task was added
    todo_items = page.locator(".todo-list li")
    expect(todo_items).to_have_count(1)

def test_todo_filters(page):

    # Step 1: Open TodoMVC
    page.goto("https://demo.playwright.dev/todomvc/")

    # Step 2: Add two tasks
    tasks = ["Learn Python", "Learn Playwright"]

    todo_input = page.get_by_placeholder(
        "What needs to be done?"
    )

    for task in tasks:
        todo_input.fill(task)
        todo_input.press("Enter")

    # Step 3: Complete the Playwright task
    completed_item = page.locator(
        ".todo-list li"
    ).filter(has_text="Learn Playwright")

    completed_item.locator("input.toggle").check()

    # Step 4: Test the Active filter
    page.get_by_role("link", name="Active").click()

    active_items = page.locator(".todo-list li:visible")

    expect(active_items).to_have_count(1)
    expect(active_items).to_contain_text("Learn Python")

    # Step 5: Test the Completed filter
    page.get_by_role("link", name="Completed").click()

    completed_items = page.locator(".todo-list li:visible")

    expect(completed_items).to_have_count(1)
    expect(completed_items).to_contain_text("Learn Playwright")

    # Step 6: Test the All filter
    page.get_by_role("link", name="All").click()

    all_items = page.locator(".todo-list li:visible")

    expect(all_items).to_have_count(2)


def test_remaining_todo_count(page):

    # Step 1: Open TodoMVC
    page.goto("https://demo.playwright.dev/todomvc/")

    # Step 2: Add three tasks
    tasks = [
        "Learn Python",
        "Learn Playwright",
        "Practice Testing"
    ]

    todo_input = page.get_by_placeholder(
        "What needs to be done?"
    )

    for task in tasks:
        todo_input.fill(task)
        todo_input.press("Enter")

    # Step 3: Complete one task
    completed_item = page.locator(
        ".todo-list li"
    ).filter(has_text="Learn Playwright")

    completed_item.locator("input.toggle").check()

    # Step 4: Verify remaining task count
    remaining_count = page.locator(".todo-count")

    expect(remaining_count).to_contain_text("2 items left")


def test_clear_completed_todos(page):

    # Step 1: Open TodoMVC
    page.goto("https://demo.playwright.dev/todomvc/")

    # Step 2: Add two tasks
    tasks = ["Learn Python", "Learn Playwright"]

    todo_input = page.get_by_placeholder(
        "What needs to be done?"
    )

    for task in tasks:
        todo_input.fill(task)
        todo_input.press("Enter")

    # Step 3: Complete Learn Playwright
    completed_item = page.locator(
        ".todo-list li"
    ).filter(has_text="Learn Playwright")

    completed_item.locator("input.toggle").check()

    # Step 4: Click Clear completed
    page.get_by_role(
        "button", name="Clear completed"
    ).click()

    # Step 5: Verify completed task is removed
    expect(
        page.locator(".todo-list li").filter(
            has_text="Learn Playwright"
        )
    ).to_have_count(0)

    # Step 6: Verify active task remains
    expect(
        page.locator(".todo-list li").filter(
            has_text="Learn Python"
        )
    ).to_be_visible()

    # Step 7: Verify one task remains
    expect(page.locator(".todo-list li")).to_have_count(1)
