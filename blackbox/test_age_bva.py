import pytest
from age_rules import is_valid_age

@pytest.mark.parametrize(
    "age, expected",
    [(17, False), (18, True), (19, True),
     (59, True), (60, True), (61, False)],
)
def test_age_boundaries(age, expected):
    assert is_valid_age(age) is expected