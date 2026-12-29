import pytest


def login(username, password):

    if username == "admin" and password == "admin123":
        return "Login Successful"

    return "Invalid Credentials"


@pytest.mark.parametrize("username, password, expected", [
    ("admin", "admin123", "Login Successful"),
    ("user1", "pass123", "Invalid Credentials"),
    ("admin", "wrong123", "Invalid Credentials"),
    ("", "admin123", "Invalid Credentials")
])
def test_login(username, password, expected):

    result = login(username, password)

    assert result == expected