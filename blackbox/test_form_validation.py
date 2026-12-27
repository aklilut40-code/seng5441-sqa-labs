import pytest
from form_validation import validate_form

GOOD = "alice@mail.com"

@pytest.mark.parametrize(
    "name, age, email, expected",
    [
        ("Alice", 25, GOOD, "Valid"),
        ("Alice", 18, GOOD, "Valid"),
        ("Alice", 60, GOOD, "Valid"),
        ("Alice", 17, GOOD, "Invalid age"),
        ("Alice", 61, GOOD, "Invalid age"),
        ("A1ice", 25, GOOD, "Invalid name"),
        ("", 25, GOOD, "Invalid name"),
        ("Mary Jane", 25, GOOD, "Invalid name"),
        ("Alice", 25, "alice.mail.com", "Invalid email"),
        ("Alice", 25, "alice@mailcom", "Invalid email"),
        # several invalid fields: first error wins
        ("A1ice", 17, "bad", "Invalid name"),
        ("A1ice", 17, GOOD, "Invalid name"),
        ("A1ice", 25, "bad", "Invalid name"),
        ("Alice", 17, "bad", "Invalid age"),
    ],
)
def test_form(name, age, email, expected):
    assert validate_form(name, age, email) == expected