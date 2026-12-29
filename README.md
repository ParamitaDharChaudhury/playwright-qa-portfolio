# Playwright QA Automation Portfolio

A practical QA automation portfolio built with **Python, Pytest, and Playwright**. This project demonstrates automated testing fundamentals, browser navigation, parameterized tests, fixtures, locator strategies, and end-to-end TodoMVC testing.

## Technologies Used

- Python 3.14.6
- Playwright 1.64.1
- Pytest 9.2.0
- pytest-playwright 0.10.0
- Visual Studio Code
- Git and GitHub

## Project Structure

playwright-qa-portfolio/
|
|-- .gitignore
|-- README.md
|-- test_browser.py
|-- test_first.py
|-- test_fixture.py
|-- test_login.py
|-- test_multiple_todos.py
|-- test_todo.py

## Test Coverage

### 1. Pytest Fundamentals
- Basic addition tests.
- Parameterized test cases.
- Multiple input and expected-result combinations.

### 2. Parameterized Login Logic Testing
- Valid login credentials.
- Invalid username and password.
- Incorrect password.
- Empty username.

### 3. Pytest Fixtures
- Creating reusable test data.
- Injecting fixtures into test functions.
- Verifying calculated results.

### 4. Browser Navigation
- Opening web pages.
- Browser back navigation.
- Browser forward navigation.
- URL and page-title assertions.

### 5. TodoMVC End-to-End Testing
- Adding multiple tasks.
- Verifying task visibility.
- Completing tasks.
- Checking checkbox states.
- Verifying the number of tasks.

## Installation and Setup

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd playwright-qa-portfolio
```

Create a virtual environment:

```bash
python -m venv .venv
```

Install the dependencies:

```bash
python -m pip install pytest playwright pytest-playwright
```

Install Chromium:

```bash
python -m playwright install chromium
```

## Running the Tests

Run the complete test suite:

```bash
python -m pytest -v
```

Run an individual test file:

```bash
python -m pytest test_login.py -v
```

## Latest Test Results

**13 tests passed, 0 failed.**

The latest local test execution also reported one deprecation warning originating from the pytest-playwright plugin.

## Learning Objectives

This project demonstrates practical skills in:

- Python test automation.
- Pytest test organization and parameterization.
- Fixture-based testing.
- Playwright browser automation.
- User-facing locators and assertions.
- End-to-end testing.
- Git version control.

## Author

**Paramita Dhar Chaudhury**

QA Automation Learner | Python | Pytest | Playwright

This repository is part of my ongoing journey in software quality assurance and test automation.