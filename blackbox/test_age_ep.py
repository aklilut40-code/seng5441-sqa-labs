import pytest
from age_rules import is_valid_age

@pytest.mark.parametrize(
    "age, expected",
    [(35, True), (17, False), (61, False)],
)
def test_age_equivalence_partitions(age, expected):
    assert is_valid_age(age) is expected